#!/usr/bin/env python3
"""Synthesis ablation, control arm: the Kuk-Hanmun detector trained WITHOUT the insertion of Hangul crops.

The deployed detector was trained on 20,000 synthetic pages. Each of them is a regular-script page that was binarized,
from which half of the characters were removed and into whose vacated boxes printed-Hangul crops were written
(Algorithm 1 of the supplement). This script trains the same detector with the same configuration on the pages behind
those same 20,000 training images, binarized in the same way, with all Chinese characters left in place and no Hangul
inserted. Framework, base configuration, initial weights, optimizer, schedule, seeds, input sizes and batch size are
copied statement by statement from the training script stored next to the deployed checkpoints (`hrnet.py`).

Reference arm = `epoch_<N>.pth` of the deployed run (same configuration, trained on the synthetic pages).

Modes
  check : no GPU work. (1) prints the differences between this configuration and the one stored in the deployed
          checkpoint; (2) verifies on sample pages that the binarization used here reproduces the pixels of the deployed
          training images inside the boxes of the Chinese characters that were kept.
  smoke : trains a few iterations on a few pages, writes no checkpoint. Only to see that the code path runs.
  train : the control run. Refuses to start if the work directory already holds a checkpoint. Nothing is deleted.

Run inside the service image (mmdet 2.28.2, mmcv 1.6.1, torch 1.11), e.g.
  bash code/ablation_train/run_train.sh 1 det_noinsert ablation_train/train_detector_noinsert.py --mode train --epochs 1
"""
import argparse
import json
import os
import re
import sys
import time

import cv2
import numpy as np

V = os.environ.get("OCR_DATA_ROOT", "data")   # root of the training material (not part of this repository)
DEF = dict(
    base_config=f"{V}/train/haser_hangle_vertical/configs_one_class/cascade_rcnn_hrnetv2p_w32_24e/cascade_rcnn_hrnetv2p_w32_20e_coco.py",
    load_from=f"{V}/train/default_checkpoints/cascade_rcnn_hrnetv2p_w32.pth",
    synth_root=f"{V}/data/haser_hangle_combine/total_haser_hangle_printed",
    train_list="train/train_images_binary_ori20000.txt",
    synth_train_images="train/images_binary_ori",
    page_images=f"{V}/data/hanza_haser/hanza_sum/images_20000",
    page_labels=f"{V}/data/hanza_haser/hanza_sum/labels_20000",
    deployed_run=f"{V}/train/haser_hangle_vertical/logs/one_class_hrnet_haser_hanglePrinted_lr0.00125_policy8_11_rpn1000_one_class1_train_images_binary_ori20000_0715_1",
)
SUFFIX = re.compile(r"__(haser_1|hangle_2)__\d+$")     # name of a synthetic image = <page>__<half>__<running number>


def page_of(image_id):
    return SUFFIX.sub("", image_id)


def image_size(path):
    from PIL import Image
    with Image.open(path) as im:      # reads the header only
        return im.size                # (width, height)


def binarize_like_synthesis(img_bgr, tau=192, jpeg_quality=95):
    """What Algorithm 1 does to the page itself: grayscale, threshold at tau, storage as a JPEG file.

    The synthesis script read color pages as RGB and applied OpenCV's BGR-to-gray weights, so red and blue are swapped
    with respect to the usual conversion; this is reproduced. For gray pages (all pages checked so far) it changes nothing.
    """
    gray = img_bgr if img_bgr.ndim == 2 else cv2.cvtColor(img_bgr, cv2.COLOR_RGB2GRAY)
    binary = np.where(gray > tau, 255, 0).astype(np.uint8)
    ok, buf = cv2.imencode(".jpg", binary, [cv2.IMWRITE_JPEG_QUALITY, jpeg_quality])
    assert ok
    return cv2.imdecode(buf, cv2.IMREAD_COLOR)


def page_boxes(label_path):
    """All characters of a regular-script page: [x1, y1, x2, y2] per character."""
    j = json.load(open(label_path, encoding="utf-8"))
    out = []
    for column in j["Text_Coord"]:
        for box, _char in column:
            x, y, w, h = box[0], box[1], box[2], box[3]
            out.append([round(x), round(y), round(x + w), round(y + h)])
    return out


def register():
    from mmdet.datasets.builder import DATASETS, PIPELINES
    from mmdet.datasets.custom import CustomDataset

    @PIPELINES.register_module(force=True)
    class BinarizeLikeSynthesis:
        def __init__(self, tau=192, jpeg_quality=95):
            self.tau, self.jpeg_quality = tau, jpeg_quality

        def __call__(self, results):
            results["img"] = binarize_like_synthesis(results["img"], self.tau, self.jpeg_quality)
            results["img_shape"] = results["img"].shape
            results["ori_shape"] = results["img"].shape
            return results

        def __repr__(self):
            return f"BinarizeLikeSynthesis(tau={self.tau}, jpeg_quality={self.jpeg_quality})"

    @DATASETS.register_module(force=True)
    class PageBoxesDataset(CustomDataset):
        """One class. The annotation file lists image ids, one per line.

        source='synthetic'      : image <img_prefix>/<id>.jpg, boxes in <label_prefix>/<id>.json as
                                  [[char, [x1, y1, x2, y2, ...]], ...]  (format of the deployed training data)
        source='regular_script' : every id of a synthetic image is replaced by the page it was generated from;
                                  image <img_prefix>/<page>.jpg, boxes = all characters of <label_prefix>/<page>.json
        """
        CLASSES = {0: "1"}      # as in the deployed run (a dict; the class name is the digit one)

        def __init__(self, *args, label_prefix=None, source="synthetic", limit=None, **kwargs):
            self.label_prefix, self.source, self.limit = label_prefix, source, limit
            super().__init__(*args, **kwargs)

        def load_annotations(self, ann_file):
            ids = [ln.strip() for ln in open(ann_file, encoding="utf-8") if ln.strip()]
            if self.limit:
                ids = ids[: self.limit]
            infos = []
            for image_id in ids:
                name = page_of(image_id) if self.source == "regular_script" else image_id
                width, height = image_size(os.path.join(self.img_prefix, name + ".jpg"))
                lab = os.path.join(self.label_prefix, name + ".json")
                if self.source == "regular_script":
                    boxes = page_boxes(lab)
                else:
                    boxes = [[round(v) for v in d[1][:4]] for d in json.load(open(lab, encoding="utf-8"))]
                ann = dict(bboxes=np.array(boxes, dtype=np.float32).reshape(-1, 4),
                           labels=np.zeros(len(boxes), dtype=np.int64),
                           bboxes_ignore=np.zeros((0, 4), dtype=np.float32),
                           labels_ignore=np.zeros((0,), dtype=np.int64))
                infos.append(dict(filename=name + ".jpg", width=width, height=height, ann=ann))
            return infos

    return PageBoxesDataset


def build_cfg(args, limit=None):
    """The statements of the deployed run's hrnet.py, in the same order, then the changes of the control arm."""
    from mmcv import Config
    from mmdet.apis import set_random_seed
    cfg = Config.fromfile(args.base_config)
    # ---- copied from hrnet.py (values and order) ----
    cfg.load_from = args.load_from
    cfg.model.pretrained = None
    cfg.optimizer.lr = 0.02 / 16
    cfg.optimizer.type = "SGD"
    cfg.log_config.interval = 100
    rpn = 1000
    cfg.lr_config.step = [8, 11]
    # The next line is in hrnet.py but has no effect on training: cfg.data.train.pipeline is a separate copy made when
    # the configuration file is parsed. It is kept so that the resolved configuration is the same as the deployed one.
    cfg.train_pipeline[2].img_scale = [(1333, 800), (1280, 1280), (1280, 800), (1152, 1152), (1024, 1024)]
    cfg.lr_config.warmup = None
    cfg.evaluation.metric = "mAP"
    cfg.evaluation.interval = 1
    cfg.checkpoint_config.interval = 1
    cfg.model.train_cfg.rpn_proposal.nms_pre = rpn
    cfg.model.train_cfg.rpn_proposal.max_per_img = rpn
    cfg.model.train_cfg.rpn_proposal.max_num = rpn
    cfg.seed = 42
    set_random_seed(0, deterministic=False)
    cfg.gpu_ids = range(0, 1)
    cfg.device = "cuda"
    cfg.samples_per_gpu = 2
    cfg.data.workers_per_gpu = 0
    cfg.runner.max_epochs = 36
    for head in cfg.model.roi_head.bbox_head:
        head.num_classes = 1
    cfg.log_config.hooks = [dict(type="TextLoggerHook"), dict(type="TensorboardLoggerHook")]
    # ---- the control arm ----
    cfg.dataset_type = "PageBoxesDataset"
    root = args.synth_root
    train = dict(type="PageBoxesDataset", source="regular_script", ann_file=os.path.join(root, args.train_list),
                 img_prefix=args.page_images, label_prefix=args.page_labels, limit=limit,
                 pipeline=cfg.data.train.pipeline)
    train["pipeline"] = list(train["pipeline"])
    train["pipeline"].insert(1, dict(type="BinarizeLikeSynthesis", tau=args.tau, jpeg_quality=95))
    val = dict(type="PageBoxesDataset", source="synthetic", ann_file=os.path.join(root, "valid/valid.txt"),
               img_prefix=os.path.join(root, "valid/images"), label_prefix=os.path.join(root, "valid/labels"),
               limit=(8 if limit else None), pipeline=cfg.data.val.pipeline)
    from mmcv import ConfigDict
    cfg.data.train = ConfigDict(train)
    cfg.data.val = ConfigDict(val)
    cfg.data.test = ConfigDict(dict(val, test_mode=True))
    cfg.runner.max_epochs = args.epochs
    cfg.work_dir = args.work_dir
    cfg.log_config.hooks = [dict(type="TextLoggerHook")]       # no tensorboard files; the JSON log holds the same values
    return cfg


def flatten(x, prefix=""):
    out = {}
    if isinstance(x, dict):
        for k, v in x.items():
            out.update(flatten(v, f"{prefix}.{k}" if prefix else str(k)))
    elif isinstance(x, (list, tuple)):
        for i, v in enumerate(x):
            out.update(flatten(v, f"{prefix}[{i}]"))
    else:
        out[prefix] = x
    return out


def mode_check(args):
    import torch
    from mmdet.models import build_detector
    register()
    cfg = build_cfg(args)
    ck = torch.load(os.path.join(args.deployed_run, "epoch_1.pth"), map_location="cpu")
    meta = ck["meta"]
    # The 2024 script did not store its configuration in the checkpoint, so the comparison uses what the checkpoint does
    # hold: the tensors of the model (architecture) and the state of the optimizer (hyper-parameters).
    print("deployed checkpoint (epoch 1): meta keys", sorted(meta.keys()), "| epoch", meta.get("epoch"), "| iter", meta.get("iter"),
          "| CLASSES", meta.get("CLASSES"), "| mmcv", meta.get("mmcv_version"))
    model = build_detector(cfg.model)
    mine = {k: tuple(v.shape) for k, v in model.state_dict().items()}
    theirs = {k: tuple(v.shape) for k, v in ck["state_dict"].items()}
    only_mine = sorted(set(mine) - set(theirs)); only_theirs = sorted(set(theirs) - set(mine))
    differ = sorted(k for k in set(mine) & set(theirs) if mine[k] != theirs[k])
    print(f"architecture: {len(mine)} tensors here, {len(theirs)} in the deployed checkpoint; only here {len(only_mine)}, "
          f"only there {len(only_theirs)}, different shape {len(differ)}", (only_mine + only_theirs + differ)[:6])
    g = ck["optimizer"]["param_groups"][0]
    opt = cfg.optimizer
    print("optimizer in the deployed checkpoint:", {k: g[k] for k in ("lr", "initial_lr", "momentum", "weight_decay", "nesterov") if k in g},
          "| here:", dict(type=opt.type, lr=opt.lr, momentum=opt.get("momentum"), weight_decay=opt.get("weight_decay")),
          "| gradient clipping here:", cfg.optimizer_config.get("grad_clip"))
    print("schedule here:", dict(cfg.lr_config), "| runner:", dict(cfg.runner), "| images per batch:", cfg.data.samples_per_gpu,
          "| iterations in epoch 1 of the deployed run:", meta.get("iter"))
    print("training pipeline here:", [(t["type"], t.get("img_scale"), t.get("flip_ratio")) for t in cfg.data.train.pipeline])
    del model, ck

    # ---- pixels: binarized page vs deployed training image, inside the boxes of the Chinese characters that were kept ----
    ids = [ln.strip() for ln in open(os.path.join(args.synth_root, args.train_list), encoding="utf-8") if ln.strip()]
    step = max(1, len(ids) // args.check_pages)
    is_han = lambda ch: len(ch) == 1 and (0x3400 <= ord(ch) <= 0x9FFF or 0xF900 <= ord(ch) <= 0xFAFF or 0x20000 <= ord(ch) <= 0x3FFFF)
    diffs, n_kept, n_in_page = [], 0, 0
    pages, twice = set(), 0
    for image_id in ids:
        p = page_of(image_id); twice += p in pages; pages.add(p)
    for image_id in ids[::step][: args.check_pages]:
        page = page_of(image_id)
        syn = cv2.imread(os.path.join(args.synth_root, args.synth_train_images, image_id + ".jpg"), cv2.IMREAD_GRAYSCALE)
        mine = binarize_like_synthesis(cv2.imread(os.path.join(args.page_images, page + ".jpg")), args.tau)[..., 0]
        lab = json.load(open(os.path.join(args.synth_root, args.synth_train_images.replace("images", "labels"), image_id + ".json"), encoding="utf-8"))
        own = {tuple(b) for b in page_boxes(os.path.join(args.page_labels, page + ".json"))}
        for ch, box in lab:
            if not is_han(ch):
                continue
            x1, y1, x2, y2 = [int(round(v)) for v in box[:4]]
            n_kept += 1; n_in_page += (x1, y1, x2, y2) in own
            if x2 > x1 and y2 > y1 and syn.shape == mine.shape:
                diffs.append(float(np.abs(syn[y1:y2, x1:x2].astype(int) - mine[y1:y2, x1:x2].astype(int)).mean()))
    d = np.array(diffs)
    print(f"\ntraining list: {len(ids)} synthetic images from {len(pages)} pages ({twice} pages appear twice)")
    print(f"pixel check on {args.check_pages} images: {n_kept} kept Chinese-character boxes, {n_in_page} of them are boxes of the page's own annotation")
    print(f"  mean absolute pixel difference inside a box (0-255): median {np.median(d):.2f}, 95th percentile {np.percentile(d, 95):.2f}, "
          f"share of boxes below 8: {np.mean(d < 8):.4f}")


def mode_train(args, smoke=False):
    from mmdet.apis import train_detector
    from mmdet.datasets import build_dataset
    from mmdet.models import build_detector
    import mmcv
    register()
    if not smoke and os.path.isdir(args.work_dir) and any(f.endswith(".pth") for f in os.listdir(args.work_dir)):
        sys.exit(f"work directory already holds a checkpoint, nothing was started: {args.work_dir}")
    cfg = build_cfg(args, limit=(2 * args.smoke_iters if smoke else None))
    if smoke:
        cfg.checkpoint_config = dict(interval=10 ** 6, save_last=False)      # no checkpoint in a smoke run
        cfg.log_config.interval = 1
    if args.iter_checkpoints and not smoke:
        # Extra checkpoints inside the epoch: if the loss stops being finite, the last finite state is kept.
        cfg.custom_hooks = list(cfg.get("custom_hooks", [])) + [dict(type="CheckpointHook", interval=args.iter_checkpoints, by_epoch=False)]
    if args.nan_guard:
        # A non-finite loss gives a non-finite gradient norm, which gradient clipping does not catch; the update of
        # that iteration is skipped so that the weights stay finite. Every skipped iteration is written to the log.
        import torch
        from torch.nn.utils import clip_grad_norm_
        from mmcv.runner import HOOKS, Hook

        @HOOKS.register_module(force=True)
        class SkipNonFiniteLossOptimizerHook(Hook):
            def __init__(self, grad_clip=None):
                self.grad_clip = grad_clip

            def after_train_iter(self, runner):
                runner.optimizer.zero_grad()
                loss = runner.outputs.get("loss")
                if loss is None or not torch.isfinite(loss):
                    runner.logger.warning(f"[non-finite loss] iteration {runner.iter + 1} of epoch {runner.epoch + 1}: update skipped")
                    return
                loss.backward()
                if self.grad_clip is not None:
                    params = [q for q in runner.model.parameters() if q.requires_grad and q.grad is not None]
                    if params:
                        clip_grad_norm_(params, **self.grad_clip)
                runner.optimizer.step()

        cfg.optimizer_config = dict(type="SkipNonFiniteLossOptimizerHook", grad_clip=cfg.optimizer_config.get("grad_clip"))
    mmcv.mkdir_or_exist(os.path.abspath(cfg.work_dir))
    t0 = time.time()
    datasets = [build_dataset(cfg.data.train)]
    n_box = sum(len(i["ann"]["bboxes"]) for i in datasets[0].data_infos)
    print(f"training images: {len(datasets[0])}, character boxes: {n_box}, list built in {time.time() - t0:.0f} s", flush=True)
    model = build_detector(cfg.model)
    model.CLASSES = datasets[0].CLASSES
    cfg.dump(os.path.join(cfg.work_dir, "resolved_config.py"))
    train_detector(model, datasets, cfg, distributed=False, validate=(not args.no_validate))
    print(f"done in {(time.time() - t0) / 3600:.2f} h; work directory {cfg.work_dir}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--mode", choices=["check", "smoke", "train"], required=True)
    ap.add_argument("--epochs", type=int, default=1, help="1 epoch = 10,000 iterations of 2 images")
    ap.add_argument("--work-dir", default="runs/ablation_train/det_noinsert")
    ap.add_argument("--tau", type=int, default=192)
    ap.add_argument("--no-validate", action="store_true", help="skip the evaluation on the 4,000 synthetic validation pages after each epoch")
    ap.add_argument("--smoke-iters", type=int, default=5)
    ap.add_argument("--nan-guard", action="store_true", help="skip the update of an iteration whose loss is not finite")
    ap.add_argument("--iter-checkpoints", type=int, default=0, help="also write iter_N.pth every N iterations (0 = only per epoch)")
    ap.add_argument("--check-pages", type=int, default=40)
    for k, v in DEF.items():
        ap.add_argument("--" + k.replace("_", "-"), default=v)
    args = ap.parse_args()
    if args.mode == "check":
        mode_check(args)
    elif args.mode == "smoke":
        args.work_dir = args.work_dir.rstrip("/") + "_smoke"
        args.epochs = 1
        mode_train(args, smoke=True)
    else:
        mode_train(args)


if __name__ == "__main__":
    main()
