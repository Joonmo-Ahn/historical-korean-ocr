#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Inference pipeline of the article (Algorithm 2), run on image files.

The script follows, statement by statement, the function of the service that processes one page
(`img_to_bbox(path, mode="column")`). Detection, removal of duplicate boxes, merge and reading order are not
rewritten here: the functions of the service are imported from `functions/` and `assign_order_utils.py`.

  1. old Hangul detector on the page as scanned              -> max_prob_bbox_fn(h_limit=0.1)
  2. Kuk-Hanmun detector on the page as scanned              -> max_prob_bbox_fn(h_limit=0.1)
  3. if step 2 returned at least one box: Kuk-Hanmun detector on the page binarized with Otsu's threshold; the pass
     with more boxes is kept (the page as scanned if the numbers are equal)
  4. remove_bbox_duplicate: a Kuk-Hanmun box is removed if its center lies within half the diagonal of an old Hangul
     box (the scores are not compared)
  5. the old Hangul boxes are read by the DenseNet-121 classifier, the remaining Kuk-Hanmun boxes by the ResNet-50
     classifier, one character at a time. The crop is always taken from the page as scanned (color, BGR), at the
     coordinates truncated with int(), without margin, and resized to 128 x 128.
  6. assign_order(mode="column") gives the reading order.

What differs from the service (nothing that changes the output)
  - No web interface, no authentication, no download: the pages are read from files.
  - The class list of the Kuk-Hanmun classifier is the one stored in the checkpoint (12,839 classes).
  - Besides the output of the pipeline (`final`), the boxes of each detector before the merge and the reading of both
    classifiers on them are stored (`candidates`); `code/merge_audit.py` of the evaluation package reads them.
    This extra reading is skipped with --no-analysis.

Both classifiers receive the crop with the normalization of the service (mean and standard deviation of ImageNet).
The Kuk-Hanmun classifier was trained with mean 0.5 and standard deviation 0.5; the service does not use these values,
and this script does not either unless --kuk-norm train is given (Section 3.4 of the article).

Environment of the runs of the article: torch 1.11.0, mmdet 2.28.2, mmcv 1.6.1, albumentations, opencv.

  python run_pipeline.py --images <folder or list.txt> --out <folder> --weights <folder with the four checkpoints>

Output
  <out>/<page>.json     image, key, width, height, mode, counts, errors, final, candidates
  <out>/<page>.raw.npz  raw output of the detectors (all boxes with score >= 0.05, N x 5)
  <out>/_run_meta.json  checkpoints, settings and versions of the run
"""
import argparse
import contextlib
import io
import json
import os
import sys
import time
import unicodedata

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
WEIGHTS = dict(   # file names of the deposit of the weights (see README.md)
    det_old="old_hangul_detector_hrnetv2p_w32_epoch15.pth",
    det_kuk="kuk_hanmun_detector_hrnetv2p_w32_epoch36.pth",
    rec_old="old_hangul_recognizer_densenet121_epoch8.pth",
    rec_kuk="kuk_hanmun_recognizer_resnet50_epoch36.pth",
)


def parse_args():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--images", required=True, help="folder of images, or a text file with one image path per line")
    ap.add_argument("--out", required=True, help="output folder")
    ap.add_argument("--weights", default=os.environ.get("OCR_WEIGHTS", "weights"),
                    help="folder with the four checkpoints (default: environment variable OCR_WEIGHTS, else 'weights')")
    ap.add_argument("--det-config", default=os.path.join(HERE, "..", "train_detector", "configs", "cascade_rcnn_hrnetv2p_w32_24e",
                                                         "cascade_rcnn_hrnetv2p_w32_20e_coco.py"))
    for k in WEIGHTS:
        ap.add_argument("--" + k.replace("_", "-"), default="", help=f"path of one checkpoint (default: <weights>/{WEIGHTS[k]})")
    ap.add_argument("--device", default="cuda:0")
    ap.add_argument("--mode", default="column", choices=["column", "row"])
    ap.add_argument("--limit", type=int, default=0, help="only the first N images (0 = all)")
    ap.add_argument("--skip-existing", action="store_true")
    ap.add_argument("--no-analysis", action="store_true", help="do not read the candidate boxes with both classifiers")
    ap.add_argument("--rec-batch", type=int, default=256, help="batch size of the reading of the candidate boxes")
    ap.add_argument("--kuk-norm", choices=("service", "train"), default="service",
                    help="normalization of the input of the Kuk-Hanmun classifier: service = as deployed (ImageNet mean and "
                         "standard deviation), train = the values of its training (0.5, 0.5). The default is the deployed behavior")
    args = ap.parse_args()
    for k, name in WEIGHTS.items():
        if not getattr(args, k):
            setattr(args, k, os.path.join(args.weights, name))
    return args


def list_images(spec):
    if os.path.isdir(spec):
        names = sorted(n for n in os.listdir(spec) if n.lower().endswith((".jpg", ".jpeg", ".png", ".tif", ".tiff")))
        return [os.path.join(spec, n) for n in names]
    with open(spec, encoding="utf-8") as f:
        return [ln.strip() for ln in f if ln.strip() and not ln.startswith("#")]


def page_key(path):
    """File name without extension, in NFC, blanks replaced by underscores (the names of the annotation files)."""
    stem = os.path.splitext(os.path.basename(path))[0]
    stem = unicodedata.normalize("NFC", stem)
    return "_".join(stem.split())


class Cfg:
    """The values of the configuration of the service that inference uses (character_project/configs_train.py)."""
    nChannels = 3
    mean = None          # None = default of albumentations.Normalize (mean and standard deviation of ImageNet)
    std = None
    resize = [128, 128]
    device = "cuda:0"


def quiet_call(fn, *a, **k):
    """The functions of the service print progress lines; they are discarded."""
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
        return fn(*a, **k)


def main():
    args = parse_args()
    os.makedirs(args.out, exist_ok=True)
    sys.path.insert(0, HERE)

    import mmcv
    import torch
    import torchvision
    import mmdet
    from functions.bbox_detect import detect_only_bbox, max_prob_bbox_fn, remove_bbox_duplicate
    from functions.image_utils import img2binary
    from functions.dataset import ImageTransform
    from functions.bbox import decode_old_hangul
    from assign_order_utils import assign_order, normalize_bbox_list
    from mmcv.runner import load_checkpoint
    from mmdet.models import build_detector

    def bbox_model_pipe(config_path, checkpoint_path, device):            # = bbox_model_pipe / bbox_predict of the service
        config__ = mmcv.Config.fromfile(config_path)
        config__.model.pretrained = None
        model = build_detector(config__.model)
        checkpoint__ = load_checkpoint(model, checkpoint_path, map_location=device)
        model.CLASSES = checkpoint__["meta"]["CLASSES"]
        model.cfg = config__
        model.to(device)
        model.eval()
        return model

    class CNN_Model(torch.nn.Module):                                      # = CNN_Model of the service (models/cnn.py)
        def __init__(self, backbone, nClasses):
            super().__init__()
            self.backbone = backbone
            self.backbone.classifier = torch.nn.Linear(backbone.classifier.in_features, nClasses)

        def forward(self, x):
            return self.backbone(x)

    class ResnetCNN_kukhanmun(torch.nn.Module):                            # the keys of the checkpoint are 'resnet.*'
        def __init__(self, n):
            super().__init__()
            self.resnet = torchvision.models.resnet50()
            self.resnet.fc = torch.nn.Linear(2048, n)

        def forward(self, x):
            return self.resnet(x)

    cfg = Cfg()
    cfg.device = args.device
    use_cuda = args.device.startswith("cuda")

    # ---------------- models ----------------
    t0 = time.time()
    model_1st = quiet_call(bbox_model_pipe, args.det_config, args.det_old, args.device)   # old Hangul detector
    model_2nd = quiet_call(bbox_model_pipe, args.det_config, args.det_kuk, args.device)   # Kuk-Hanmun detector

    ck_old = torch.load(args.rec_old, map_location="cpu")
    class_old = ck_old["class"]                                   # {'U+D53C': 0, ...}
    idx2cls_old = {i: k for k, i in class_old.items()}
    model_old = CNN_Model(torchvision.models.densenet121(), len(class_old))
    model_old.load_state_dict(ck_old["model_state_dict"])
    model_old.eval().to(args.device)

    ck_kuk = torch.load(args.rec_kuk, map_location="cpu")
    class_kuk = ck_kuk["class"]                                   # {0: '蜿', ...}, 12,839 classes
    model_kuk = ResnetCNN_kukhanmun(len(class_kuk))
    model_kuk.load_state_dict(ck_kuk["model_state_dict"])
    model_kuk.eval().to(args.device)
    rec_epochs = dict(old=int(ck_old.get("epoch", -1)), kuk=int(ck_kuk.get("epoch", -1)))
    del ck_old, ck_kuk
    load_s = time.time() - t0

    transform = ImageTransform(cfg)                                # for the reading of the candidate boxes in batches
    test_scales = model_2nd.cfg.data.test.pipeline[1].get("img_scale")
    meta = dict(
        script="run_pipeline.py",
        started=time.strftime("%Y-%m-%d %H:%M:%S %z"),
        args={k: getattr(args, k) for k in vars(args)},
        versions=dict(torch=torch.__version__, torchvision=torchvision.__version__, mmdet=mmdet.__version__,
                      mmcv=mmcv.__version__, python=sys.version.split()[0]),
        gpu=torch.cuda.get_device_name(0) if use_cuda else "cpu",
        det_test_scales=[list(s) for s in test_scales] if test_scales else None,
        det_test_cfg=json.loads(json.dumps(dict(model_2nd.cfg.model.test_cfg.rcnn), default=str)),
        classes=dict(kuk=len(class_kuk), old=len(class_old)),
        rec_epochs=rec_epochs,
        model_load_seconds=round(load_s, 1),
    )
    with open(os.path.join(args.out, "_run_meta.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=1, default=str)
    print(f"[load] {load_s:.1f}s  gpu={meta['gpu']}  scales={meta['det_test_scales']}  rcnn={meta['det_test_cfg']}", flush=True)

    # ---------------- reading of one character, in the order of the statements of the service ----------------
    def recog_old_one(crop):
        tr = ImageTransform(cfg)                                   # the service builds the transformation for every character
        with torch.no_grad():
            x = tr(crop, "test").to(cfg.device).unsqueeze(0)
            out = model_old(x)
            return decode_old_hangul(idx2cls_old[torch.argmax(out, dim=1).item()])

    cfg_kuk = Cfg()
    cfg_kuk.device = cfg.device
    cfg_kuk.resize = cfg.resize
    if args.kuk_norm == "train":
        cfg_kuk.mean, cfg_kuk.std = (0.5, 0.5, 0.5), (0.5, 0.5, 0.5)   # config_resnet50.py: cfg.mean = (0.5, ), cfg.std = (0.5, )

    def recog_kuk_one(crop):
        tr = ImageTransform(cfg_kuk)
        with torch.no_grad():
            x = tr(crop, "test").to(cfg.device).unsqueeze(0)
            out = model_kuk(x)
            return class_kuk[torch.argmax(out, dim=1).item()]

    def recog_batch(img, boxes):
        """For the analysis: all candidate boxes read by both classifiers, (character, probability)."""
        xs, ok = [], []
        for b in boxes:
            x1, y1, x2, y2 = [int(v) for v in b[:4]]
            crop = img[y1:y2, x1:x2] if (x2 > x1 and y2 > y1 and x1 >= 0 and y1 >= 0) else None
            if crop is None or crop.size == 0:
                ok.append(False)
                continue
            xs.append(transform(crop, "test"))
            ok.append(True)
        outs_k, outs_o = [], []
        with torch.no_grad():
            for s in range(0, len(xs), args.rec_batch):
                x = torch.stack(xs[s:s + args.rec_batch]).to(cfg.device)
                pk = torch.softmax(model_kuk(x), dim=1).max(dim=1)
                po = torch.softmax(model_old(x), dim=1).max(dim=1)
                outs_k += list(zip(pk.indices.tolist(), pk.values.tolist()))
                outs_o += list(zip(po.indices.tolist(), po.values.tolist()))
        res, j = [], 0
        for flag in ok:
            if not flag:
                res.append(None)
                continue
            (ik, vk), (io_, vo) = outs_k[j], outs_o[j]
            j += 1
            res.append({"kuk": [class_kuk[ik], round(vk, 4)], "old": [decode_old_hangul(idx2cls_old[io_]), round(vo, 4)]})
        return res

    def pack(boxes):
        return [[round(float(v), 2) for v in b[3][:4]] + [round(float(b[3][4]), 4)] for b in boxes]

    paths = list_images(args.images)
    if args.limit:
        paths = paths[:args.limit]
    print(f"[run] {len(paths)} images -> {args.out}", flush=True)

    for n, path in enumerate(paths, 1):
        key = page_key(path)
        out_json = os.path.join(args.out, key + ".json")
        if args.skip_existing and os.path.exists(out_json):
            continue
        err = []
        t_page = time.perf_counter()
        img = file_path = mmcv.imread(path)                        # BGR
        if img is None:
            print(f"[skip] cannot read {path}", flush=True)
            continue
        H, W = img.shape[:2]

        # 1. old Hangul detector
        result_1st, img_doc1 = quiet_call(detect_only_bbox, img_path=file_path, model=model_1st)
        max_prob_bboxes_1st = quiet_call(max_prob_bbox_fn, result_1st, h_limit=0.1, print_mode=False)
        # 2. Kuk-Hanmun detector, page as scanned
        result_2nd, img_doc = quiet_call(detect_only_bbox, img_path=file_path, model=model_2nd)
        max_prob_bboxes_2nd = quiet_call(max_prob_bbox_fn, result_2nd, h_limit=0.1, print_mode=False)
        bbox_original = max_prob_bboxes_2nd
        bbox_binary = []
        result_2nd_bin = None
        selected = "orig"
        # 3. binarized page once more; the pass with more boxes is kept
        if len(max_prob_bboxes_2nd) != 0:
            img_ = quiet_call(img2binary, file_path)
            result_2nd_bin, _ = quiet_call(detect_only_bbox, img_path=img_, model=model_2nd)
            bbox_binary = quiet_call(max_prob_bbox_fn, result_2nd_bin, h_limit=0.1, print_mode=False)
            if len(bbox_original) >= len(bbox_binary):
                max_prob_bboxes_2nd = bbox_original
            else:
                max_prob_bboxes_2nd = bbox_binary
                selected = "bin"
        # 4. merge (old Hangul first, distance of the centers)
        result_bboxes, result_bbox_old_hangul, result_bbox_2nd = quiet_call(
            remove_bbox_duplicate, max_prob_bboxes_1st, max_prob_bboxes_2nd)
        kept_ids = set(id(b) for b in result_bbox_2nd)
        kuk_kept = [id(b) in kept_ids for b in max_prob_bboxes_2nd]
        # 5. recognition, one character at a time
        old_hangul_result, src = [], []
        for i, b in enumerate(result_bbox_old_hangul):
            bbox = b[3]
            (x1, y1, x2, y2) = list(map(int, bbox[:4]))
            prob = bbox[4]
            try:
                ch = recog_old_one(img[y1:y2, x1:x2])
            except Exception as e:                                  # in the service the whole request fails in this case
                err.append(f"old crop {x1},{y1},{x2},{y2}: {type(e).__name__}")
                continue
            old_hangul_result.append([ch, ch, ch, [x1, y1, x2, y2, prob]])
            src.append(["old", i])
        kukhanmun_result = []
        sel_index = [i for i, k in enumerate(kuk_kept) if k]
        for i, b in zip(sel_index, result_bbox_2nd):
            bbox = b[3]
            (x1, y1, x2, y2) = list(map(int, bbox[:4]))
            prob = bbox[4]
            try:
                ch = recog_kuk_one(img_doc1[y1:y2, x1:x2])
            except Exception as e:
                err.append(f"kuk crop {x1},{y1},{x2},{y2}: {type(e).__name__}")
                continue
            kukhanmun_result.append([ch, ch, ch, [x1, y1, x2, y2, prob]])
            src.append(["kuk_" + selected, i])
        # 6. reading order
        result = old_hangul_result + kukhanmun_result
        n_old = len(old_hangul_result)
        normalized = normalize_bbox_list(result)
        ordered = assign_order(normalized, mode=args.mode)
        seconds = time.perf_counter() - t_page

        final = []
        for idx, item in ordered.items():
            x1, y1, x2, y2 = [float(v) for v in item["bbox_xyxy"]]
            final.append(dict(text=str(item["char"]), box=[x1, y1, x2, y2], det_score=round(float(item["prob"]), 4),
                              branch="old" if idx < n_old else "kuk", src=src[idx],
                              global_order=int(item["global_order"]),
                              line_order=int(item["line_order"]), order_in_line=int(item["order_in_line"])))
        final.sort(key=lambda d: d["global_order"])

        rec = {}
        if not args.no_analysis:
            rec = dict(old=recog_batch(img, [b[3] for b in max_prob_bboxes_1st]),
                       kuk_orig=recog_batch(img, [b[3] for b in bbox_original]),
                       kuk_bin=recog_batch(img, [b[3] for b in bbox_binary]))
        page = dict(
            image=os.path.basename(path), key=key, width=W, height=H, mode=args.mode,
            counts=dict(raw_old=int(len(result_1st[0])), raw_kuk_orig=int(len(result_2nd[0])),
                        raw_kuk_bin=int(len(result_2nd_bin[0])) if result_2nd_bin is not None else 0,
                        old=len(max_prob_bboxes_1st), kuk_orig=len(bbox_original), kuk_bin=len(bbox_binary),
                        kuk_selected=selected, kuk_after_merge=len(result_bbox_2nd), final=len(final)),
            errors=err,
            final=final,
            candidates=dict(old=pack(max_prob_bboxes_1st), kuk_orig=pack(bbox_original), kuk_bin=pack(bbox_binary),
                            kuk_selected=selected, kuk_selected_kept=kuk_kept, rec=rec),
        )
        with open(out_json, "w", encoding="utf-8") as f:
            json.dump(page, f, ensure_ascii=False)
        np.savez_compressed(os.path.join(args.out, key + ".raw.npz"),
                            old=np.asarray(result_1st[0], dtype=np.float32),
                            kuk_orig=np.asarray(result_2nd[0], dtype=np.float32),
                            kuk_bin=np.asarray(result_2nd_bin[0], dtype=np.float32) if result_2nd_bin is not None else np.zeros((0, 5), np.float32))
        c = page["counts"]
        print(f"[{n}/{len(paths)}] {key}  final={c['final']} (old {c['old']}, kuk {c['kuk_after_merge']}/{max(c['kuk_orig'], c['kuk_bin'])}, {selected})"
              f"  {seconds:.1f}s  err={len(err)}", flush=True)

    print("[done]", time.strftime("%Y-%m-%d %H:%M:%S"), flush=True)


if __name__ == "__main__":
    main()
