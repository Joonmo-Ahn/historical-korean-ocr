#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
run_paddleocr_baseline.py
=========================
Apply a general-purpose public OCR engine (PaddleOCR 3.x) to page images and store, for every page, the detected
text regions with their transcription in ORIGINAL image coordinates. The output is scored by
`evaluate_hongloumeng.py text`.

Two configurations are provided, the same as in the submitted manuscript (Section 4.4):
  ppocrv6 : PP-OCRv6_medium_det + PP-OCRv6_medium_rec          (output inventory: Chinese characters, no Hangul)
  korean  : PP-OCRv5_server_det + korean_PP-OCRv5_mobile_rec   (output inventory: Hangul, no Chinese characters)

Pages are rendered to a fixed width (default 2240 px, Lanczos, JPEG quality 94) before being passed to the engine and
the detector's side-length limit is set above that size, so that the engine does not downscale again. `--width 0`
passes the scan at its original size.

Output per page  <key>.json :
  {"image", "key", "width", "height", "render_width", "scale", "config",
   "regions": [{"text", "score", "box": [x1, y1, x2, y2], "poly": [[x, y] * 4]}, ...],   # engine order
   "timing_ms": {"render", "predict"}}
plus _run_meta.json (versions, model names, arguments) and _vocab.txt (output inventory of the recognizer).
"""
import argparse
import json
import os
import sys
import tempfile
import time
import unicodedata

import numpy as np
from PIL import Image

Image.MAX_IMAGE_PIXELS = None

CONFIGS = {
    "ppocrv6": dict(det="PP-OCRv6_medium_det", rec="PP-OCRv6_medium_rec",
                    kwargs=dict(text_detection_model_name="PP-OCRv6_medium_det",
                                text_recognition_model_name="PP-OCRv6_medium_rec")),
    "korean": dict(det="PP-OCRv5_server_det", rec="korean_PP-OCRv5_mobile_rec", kwargs=dict(lang="korean")),
}


def page_key(name):
    stem = os.path.splitext(os.path.basename(name))[0]
    return "_".join(unicodedata.normalize("NFC", stem).split())


def list_images(spec):
    if os.path.isdir(spec):
        return sorted(os.path.join(spec, f) for f in os.listdir(spec) if f.lower().endswith((".jpg", ".jpeg", ".png")))
    return [ln.strip() for ln in open(spec, encoding="utf-8") if ln.strip() and not ln.startswith("#")]


def dump_vocab(rec_name, out_path):
    """Write the recognizer's output inventory (one character per line). Returns the number of entries or None."""
    cache = os.environ.get("PADDLE_PDX_CACHE_HOME", os.path.join(os.path.expanduser("~"), ".paddlex"))
    yml = os.path.join(cache, "official_models", rec_name, "inference.yml")
    if not os.path.exists(yml):
        return None
    import yaml
    cfg = yaml.safe_load(open(yml, encoding="utf-8"))
    chars = (cfg.get("PostProcess") or {}).get("character_dict")
    if not chars:
        return None
    with open(out_path, "w", encoding="utf-8") as f:
        for ch in chars:
            f.write(str(ch) + "\n")
    return len(chars)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--images", required=True, help="folder of page images or a text file with one path per line")
    ap.add_argument("--out", required=True)
    ap.add_argument("--config", choices=sorted(CONFIGS), default="ppocrv6")
    ap.add_argument("--width", type=int, default=2240, help="render width in pixels (0 = original size)")
    ap.add_argument("--det-limit", type=int, default=2560, help="text_det_limit_side_len (limit type: max)")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--skip-existing", action="store_true")
    ap.add_argument("--path-replace", nargs=2, metavar=("OLD", "NEW"), default=None,
                    help="replace a path prefix of the listed images (the list may have been written for another mount point)")
    args = ap.parse_args()

    os.makedirs(args.out, exist_ok=True)
    import paddle
    import paddleocr
    import paddlex
    from paddleocr import PaddleOCR

    cfg = CONFIGS[args.config]
    t0 = time.time()
    ocr = PaddleOCR(use_doc_orientation_classify=False, use_doc_unwarping=False, use_textline_orientation=True,
                    text_det_limit_side_len=args.det_limit, text_det_limit_type="max", enable_mkldnn=False,
                    **cfg["kwargs"])
    n_vocab = dump_vocab(cfg["rec"], os.path.join(args.out, "_vocab.txt"))
    try:
        gpu = paddle.device.cuda.get_device_name(0) if paddle.device.is_compiled_with_cuda() else "cpu"
    except Exception:
        gpu = "unknown"
    meta = dict(script=os.path.basename(__file__), started=time.strftime("%Y-%m-%d %H:%M:%S %z"), args=vars(args),
                config=dict(name=args.config, det=cfg["det"], rec=cfg["rec"], vocab_size=n_vocab),
                versions=dict(paddleocr=paddleocr.__version__, paddle=paddle.__version__, paddlex=paddlex.__version__,
                              python=sys.version.split()[0]), device=str(paddle.device.get_device()), gpu=gpu)
    json.dump(meta, open(os.path.join(args.out, "_run_meta.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"[load] {time.time() - t0:.1f}s  config={args.config}  det={cfg['det']}  rec={cfg['rec']}  vocab={n_vocab}  device={meta['device']}", flush=True)

    files = list_images(args.images)
    if args.path_replace:
        files = [f.replace(args.path_replace[0], args.path_replace[1], 1) for f in files]
    if args.limit:
        files = files[:args.limit]
    tmpdir = tempfile.mkdtemp(prefix="paddle_render_")
    for i, path in enumerate(files):
        key = page_key(path)
        dst = os.path.join(args.out, key + ".json")
        if args.skip_existing and os.path.exists(dst):
            continue
        s = time.perf_counter()
        im = Image.open(path).convert("RGB")
        W, H = im.size
        if args.width and args.width != W:
            scale = args.width / W
            im = im.resize((args.width, round(H * scale)), Image.LANCZOS)
        else:
            scale = 1.0
        tmp = os.path.join(tmpdir, "page.jpg")
        im.save(tmp, quality=94)
        t_render = time.perf_counter() - s
        s = time.perf_counter()
        r = ocr.predict(tmp)[0]
        t_pred = time.perf_counter() - s
        texts = list(r.get("rec_texts", []))
        scores = [float(v) for v in r.get("rec_scores", [])]
        polys = r.get("rec_polys", None)
        if polys is None or len(polys) != len(texts):
            polys = r.get("dt_polys", [])
        regions = []
        for poly, text, score in zip(polys, texts, scores):
            p = (np.asarray(poly, dtype=np.float64).reshape(-1, 2) / scale)
            regions.append(dict(text=text, score=round(score, 4),
                                box=[float(p[:, 0].min()), float(p[:, 1].min()), float(p[:, 0].max()), float(p[:, 1].max())],
                                poly=[[round(float(x), 1), round(float(y), 1)] for x, y in p]))
        page = dict(image=os.path.basename(path), key=key, width=W, height=H, render_width=im.size[0], scale=scale,
                    config=args.config, n_dt_polys=int(len(r.get("dt_polys", []))), regions=regions,
                    timing_ms=dict(render=round(t_render * 1000, 1), predict=round(t_pred * 1000, 1)))
        json.dump(page, open(dst, "w", encoding="utf-8"), ensure_ascii=False)
        nchar = sum(len(t) for t in texts)
        print(f"[{i + 1}/{len(files)}] {key}  regions={len(regions)}  chars={nchar}  predict={t_pred:.1f}s", flush=True)
    print("[done]", time.strftime("%Y-%m-%d %H:%M:%S"), flush=True)


if __name__ == "__main__":
    main()
