#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
run_vlm_transcribe.py
=====================
Ask a general-purpose vision-language model, served through an OpenAI-compatible endpoint, to transcribe page images.
The output is scored by `evaluate_hongloumeng.py text` (order-free bag-of-characters and sequence error rate).

One request per page: the page rendered to a fixed width (Lanczos, JPEG quality 94) and one fixed prompt.
Decoding is greedy (temperature 0). Nothing else is sent; the endpoint is a local server without network access
unless the caller points --endpoint elsewhere (then the page image leaves this machine: needs the authors' decision).

Output per page  <key>.json :
  {"image", "key", "width", "height", "render_width", "scale", "config", "text", "finish_reason",
   "usage", "timing_ms": {"render", "predict"}}
and  _run_meta.json  with the prompt, the model name and the request parameters.
"""
import argparse
import base64
import io
import json
import os
import time
import unicodedata
import urllib.request

from PIL import Image

Image.MAX_IMAGE_PIXELS = None

PROMPTS = {
    # The prompt states only what a user of the service would know without looking at the reference.
    "p1": ("This image is one page of a Korean manuscript written vertically, in columns that run from right to left. "
           "The page contains Chinese characters and Hangul, including archaic Hangul letters. "
           "Transcribe every character exactly as written, column by column from right to left and from top to bottom "
           "inside a column. Output only the transcription, one column per line. Do not translate, do not modernize "
           "the spelling, and do not add explanations."),
    # Second prompt: also tells the model that the page has two registers, because with p1 a model may stop after
    # the upper register. This is information a user has after one look at any page of the manuscript.
    "p2": ("This image is one page of a Korean manuscript written vertically, in columns that run from right to left. "
           "The page has two registers. In the upper register, columns of Chinese characters alternate with columns of "
           "Hangul. In the lower register all columns are Hangul, including archaic Hangul letters. "
           "Transcribe every character of both registers exactly as written: first all columns of the upper register "
           "from right to left, then all columns of the lower register from right to left, each column from top to "
           "bottom. Output only the transcription, one column per line. Do not translate, do not modernize the "
           "spelling, do not skip any column, and do not add explanations."),
    # Third prompt: the prompt fixed in the revision plan of the authors before any run (used word for word).
    "p3": ("Transcribe all text visible in this historical Korean-Chinese manuscript page in vertical reading order "
           "(right-to-left columns, top-to-bottom within each column), including the upper-register Chinese text, "
           "red interlinear glosses, and lower-register Hangul vernacular translation. Preserve archaic Hangul "
           "(old Hangul) forms in Unicode without modernizing or translating. Output raw transcribed text only."),
}


def page_key(name):
    stem = os.path.splitext(os.path.basename(name))[0]
    return "_".join(unicodedata.normalize("NFC", stem).split())


def list_images(spec):
    if os.path.isdir(spec):
        return sorted(os.path.join(spec, f) for f in os.listdir(spec) if f.lower().endswith((".jpg", ".jpeg", ".png")))
    return [ln.strip() for ln in open(spec, encoding="utf-8") if ln.strip() and not ln.startswith("#")]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--images", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--model", required=True)
    ap.add_argument("--endpoint", default="http://127.0.0.1:8080/v1")
    ap.add_argument("--api-key-env", default="", help="name of the environment variable that holds the key (never the key itself)")
    ap.add_argument("--width", type=int, default=1680, help="render width in pixels; 0 = original size")
    ap.add_argument("--prompt", default="p1", choices=sorted(PROMPTS))
    ap.add_argument("--max-tokens", type=int, default=4096)
    ap.add_argument("--repetition-penalty", type=float, default=0.0, help="0 = do not send the parameter")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--skip-existing", action="store_true")
    ap.add_argument("--timeout", type=int, default=900)
    ap.add_argument("--path-replace", nargs=2, default=None)
    args = ap.parse_args()

    os.makedirs(args.out, exist_ok=True)
    paths = list_images(args.images)
    if args.path_replace:
        paths = [p.replace(args.path_replace[0], args.path_replace[1], 1) for p in paths]
    if args.limit:
        paths = paths[:args.limit]
    headers = {"Content-Type": "application/json"}
    if args.api_key_env:
        headers["Authorization"] = "Bearer " + os.environ[args.api_key_env]
    meta = dict(script=os.path.basename(__file__), started=time.strftime("%Y-%m-%d %H:%M:%S %z"), model=args.model,
                endpoint_is_local=args.endpoint.startswith("http://127.0.0.1"), width=args.width, prompt_id=args.prompt,
                prompt=PROMPTS[args.prompt], max_tokens=args.max_tokens, temperature=0,
                repetition_penalty=args.repetition_penalty or None, n_images=len(paths))
    json.dump(meta, open(os.path.join(args.out, "_run_meta.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    for i, p in enumerate(paths):
        key = page_key(p)
        dst = os.path.join(args.out, key + ".json")
        if args.skip_existing and os.path.exists(dst):
            continue
        t0 = time.time()
        im = Image.open(p).convert("RGB")
        W, H = im.size
        if args.width and args.width != W:
            s = args.width / W
            im = im.resize((args.width, max(1, int(round(H * s)))), Image.LANCZOS)
        else:
            s = 1.0
        buf = io.BytesIO()
        im.save(buf, format="JPEG", quality=94)
        b64 = base64.b64encode(buf.getvalue()).decode("ascii")
        t1 = time.time()
        body = dict(model=args.model, temperature=0, max_tokens=args.max_tokens,
                    messages=[dict(role="user", content=[
                        dict(type="image_url", image_url=dict(url="data:image/jpeg;base64," + b64)),
                        dict(type="text", text=PROMPTS[args.prompt])])])
        if args.repetition_penalty:
            body["repetition_penalty"] = args.repetition_penalty
        req = urllib.request.Request(args.endpoint.rstrip("/") + "/chat/completions", data=json.dumps(body).encode("utf-8"), headers=headers)
        err, text, finish, usage = None, "", None, None
        try:
            with urllib.request.urlopen(req, timeout=args.timeout) as r:
                o = json.loads(r.read().decode("utf-8"))
            ch = o["choices"][0]
            text, finish, usage = ch["message"].get("content") or "", ch.get("finish_reason"), o.get("usage")
        except Exception as e:  # keep going: a failed page is recorded, not hidden
            err = repr(e)[:500]
        t2 = time.time()
        rec = dict(image=os.path.basename(p), key=key, width=W, height=H, render_width=im.size[0], scale=s,
                   config=args.model, text=text, finish_reason=finish, usage=usage, error=err,
                   timing_ms=dict(render=round((t1 - t0) * 1000, 1), predict=round((t2 - t1) * 1000, 1)))
        json.dump(rec, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"[{i + 1}/{len(paths)}] {key}  chars={len(''.join(text.split()))}  finish={finish}  {t2 - t1:.1f}s  err={err}", flush=True)


if __name__ == "__main__":
    main()
