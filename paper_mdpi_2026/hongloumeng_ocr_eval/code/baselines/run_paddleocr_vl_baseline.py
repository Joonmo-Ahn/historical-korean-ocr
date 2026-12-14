#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
run_paddleocr_vl_baseline.py
============================
Apply a vision-language-model OCR system (PaddleOCR-VL, a 0.9 B-parameter VLM with a layout detector in front) to page
images and store the parsed blocks in ORIGINAL image coordinates. The output is scored by
`evaluate_hongloumeng.py text`.

The pipeline version is pinned (default v1.5: PP-DocLayoutV3 + PaddleOCR-VL-1.5-0.9B). Pages are rendered to a fixed
width (default 2240 px, Lanczos, JPEG quality 94), as for the PaddleOCR baseline.

Output per page  <key>.json :
  {"image", "key", "width", "height", "render_width", "scale", "config",
   "regions": [{"text", "label", "box": [x1, y1, x2, y2]}, ...],      # pipeline (reading) order
   "timing_ms": {"render", "predict"}}
"""
import argparse
import json
import os
import sys
import tempfile
import time
import unicodedata

from PIL import Image

Image.MAX_IMAGE_PIXELS = None
TEXT_KEYS = ("block_content", "content", "text")


def page_key(name):
    stem = os.path.splitext(os.path.basename(name))[0]
    return "_".join(unicodedata.normalize("NFC", stem).split())


def list_images(spec):
    if os.path.isdir(spec):
        return sorted(os.path.join(spec, f) for f in os.listdir(spec) if f.lower().endswith((".jpg", ".jpeg", ".png")))
    return [ln.strip() for ln in open(spec, encoding="utf-8") if ln.strip() and not ln.startswith("#")]


def blocks_of(res):
    """Returns the parsed blocks of one page result as a list of dicts (label, text, bbox)."""
    data = res.json if hasattr(res, "json") else res
    if callable(data):
        data = data()
    if isinstance(data, dict) and "res" in data:
        data = data["res"]
    out = []
    for b in (data.get("parsing_res_list") or []):
        if not isinstance(b, dict):
            b = getattr(b, "__dict__", {})
        text = next((b[k] for k in TEXT_KEYS if isinstance(b.get(k), str)), "")
        bbox = b.get("block_bbox") or b.get("bbox") or None
        out.append(dict(label=str(b.get("block_label", b.get("label", ""))), text=text, bbox=bbox))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--images", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--pipeline-version", default="v1.5")
    ap.add_argument("--width", type=int, default=2240, help="render width in pixels (0 = original size)")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--skip-existing", action="store_true")
    ap.add_argument("--path-replace", nargs=2, metavar=("OLD", "NEW"), default=None)
    ap.add_argument("--dump-raw", action="store_true", help="also store the raw result of the first page (for inspection)")
    ap.add_argument("--backend", default="native", help="native | vllm-server (an OpenAI-compatible server that serves the VLM)")
    ap.add_argument("--server-url", default=None, help="for --backend vllm-server, e.g. http://127.0.0.1:8080/v1")
    ap.add_argument("--no-layout", action="store_true", help="skip layout detection and give the whole page to the VLM")
    args = ap.parse_args()

    os.makedirs(args.out, exist_ok=True)
    if os.environ.get("EXTRA_SITE"):                  # packages missing from the image, installed in a separate folder
        sys.path.append(os.environ["EXTRA_SITE"])
    import paddle
    import paddleocr
    import paddlex
    from paddleocr import PaddleOCRVL

    t0 = time.time()
    kw = dict(pipeline_version=args.pipeline_version, use_doc_orientation_classify=False, use_doc_unwarping=False)
    if args.backend != "native":
        kw.update(vl_rec_backend=args.backend, vl_rec_server_url=args.server_url)
    if args.no_layout:
        kw.update(use_layout_detection=False)
    pipe = PaddleOCRVL(**kw)
    meta = dict(script=os.path.basename(__file__), started=time.strftime("%Y-%m-%d %H:%M:%S %z"), args=vars(args),
                versions=dict(paddleocr=paddleocr.__version__, paddle=paddle.__version__, paddlex=paddlex.__version__,
                              python=sys.version.split()[0]), device=str(paddle.device.get_device()))
    json.dump(meta, open(os.path.join(args.out, "_run_meta.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"[load] {time.time() - t0:.1f}s  PaddleOCR-VL {args.pipeline_version}  device={meta['device']}", flush=True)

    files = list_images(args.images)
    if args.path_replace:
        files = [f.replace(args.path_replace[0], args.path_replace[1], 1) for f in files]
    if args.limit:
        files = files[:args.limit]
    tmpdir = tempfile.mkdtemp(prefix="vl_render_")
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
        results = list(pipe.predict(tmp))
        t_pred = time.perf_counter() - s
        regions = []
        for r in results:
            if args.dump_raw and i == 0:
                try:
                    raw = r.json if not callable(getattr(r, "json", None)) else r.json()
                    json.dump(raw, open(os.path.join(args.out, "_raw_first_page.json"), "w", encoding="utf-8"),
                              ensure_ascii=False, default=str)
                except Exception as e:                       # inspection only
                    print("[raw] not stored:", type(e).__name__, e, flush=True)
            for b in blocks_of(r):
                box = [float(v) / scale for v in b["bbox"][:4]] if b["bbox"] is not None else None
                regions.append(dict(text=b["text"], label=b["label"], box=box))
        page = dict(image=os.path.basename(path), key=key, width=W, height=H, render_width=im.size[0], scale=scale,
                    config="PaddleOCR-VL-" + args.pipeline_version + ("-nolayout" if args.no_layout else ""), regions=regions,
                    timing_ms=dict(render=round(t_render * 1000, 1), predict=round(t_pred * 1000, 1)))
        json.dump(page, open(dst, "w", encoding="utf-8"), ensure_ascii=False)
        print(f"[{i + 1}/{len(files)}] {key}  blocks={len(regions)}  chars={sum(len(x['text']) for x in regions)}  predict={t_pred:.1f}s", flush=True)
    print("[done]", time.strftime("%Y-%m-%d %H:%M:%S"), flush=True)


if __name__ == "__main__":
    main()
