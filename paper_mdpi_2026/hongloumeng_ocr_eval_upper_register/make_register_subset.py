#!/usr/bin/env python3
"""Upper register of the two-register pages: derived reference, derived pipeline output and cropped images.

The pages of the manuscript have an upper register (Chinese characters with their readings, in small double lines)
and a lower register (the translation in large Hangul). Between them every annotated page has a horizontal band
without any reference box. This script finds that band per page (the widest gap between 25% and 60% of the height
spanned by the boxes) and writes, for the upper register only:
  <out>/gt/<page>.json      the reference records whose box center lies above the band (records are copied unchanged)
  <out>/pred/<page>.json    the records of the pipeline output ('final') whose box center lies above the band
  <out>/images/<page>.jpg   the image cut at the middle of the band (optional, --images)
  <out>/split.json          the cut position and the counts per page
The reference files themselves are not modified. Refuses to write into an existing folder.

  python3 code/make_register_subset.py --gt gt/drive_261214 --pred runs/deployed_all301 --list runs/lists/gt_all18.txt --out runs/upper_all18 --images
"""
import argparse, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__)); REV = os.path.dirname(HERE)


def split_y(labels):
    iv = sorted((l["mark"]["y"], l["mark"]["y"] + l["mark"]["height"]) for l in labels)
    lo, hi = iv[0][0], max(b for _, b in iv)
    best, cur = (0, None), iv[0][1]
    for a, b in iv[1:]:
        if a > cur and lo + 0.25 * (hi - lo) < cur < lo + 0.6 * (hi - lo) and a - cur > best[0]:
            best = (a - cur, (a + cur) / 2)
        cur = max(cur, b)
    return best


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gt", required=True); ap.add_argument("--pred", required=True)
    ap.add_argument("--list", required=True, help="image list of the annotated pages (one path per line)")
    ap.add_argument("--out", required=True); ap.add_argument("--images", action="store_true")
    ap.add_argument("--path-replace", nargs=2, default=None)
    a = ap.parse_args()
    P = lambda p: p if os.path.isabs(p) else os.path.join(REV, p)
    gt, pred, out = P(a.gt), P(a.pred), P(a.out)
    os.makedirs(os.path.join(out, "gt")); os.makedirs(os.path.join(out, "pred"))
    if a.images:
        os.makedirs(os.path.join(out, "images"))
    imgs = {}
    for ln in open(P(a.list), encoding="utf-8"):
        p = ln.strip()
        if p:
            if a.path_replace:
                p = p.replace(a.path_replace[0], a.path_replace[1])
            imgs[os.path.splitext(os.path.basename(p))[0].replace(" ", "_")] = p
    rows, lst = [], []
    for f in sorted(os.listdir(gt)):
        if not f.endswith(".json"):
            continue
        key = f[:-5]
        d = json.load(open(os.path.join(gt, f), encoding="utf-8"))
        gap, y = split_y(d["labels"])
        if y is None:
            sys.exit(f"no band without boxes found on {key}")
        up = [l for l in d["labels"] if l["mark"]["y"] + l["mark"]["height"] / 2 < y]
        json.dump(dict(d, labels=up), open(os.path.join(out, "gt", f), "x", encoding="utf-8"), ensure_ascii=False)
        pp = os.path.join(pred, f)
        q = json.load(open(pp, encoding="utf-8"))
        fin = [r for r in q["final"] if (r["box"][1] + r["box"][3]) / 2 < y]
        json.dump(dict(q, final=fin, candidates=[]), open(os.path.join(out, "pred", f), "x", encoding="utf-8"), ensure_ascii=False)
        row = dict(page=key, split_y=round(y, 1), band_px=round(gap, 1), ref_all=len(d["labels"]), ref_upper=len(up),
                   out_all=len(q["final"]), out_upper=len(fin))
        if a.images:
            from PIL import Image
            Image.MAX_IMAGE_PIXELS = None
            im = Image.open(imgs[key]).convert("RGB")
            dst = os.path.join(out, "images", os.path.basename(imgs[key]))
            im.crop((0, 0, im.width, int(round(y)))).save(dst, quality=95)
            lst.append(dst); row["image_height"] = im.height
        rows.append(row)
    json.dump(rows, open(os.path.join(out, "split.json"), "x", encoding="utf-8"), ensure_ascii=False, indent=1)
    if lst:
        open(os.path.join(out, "images.txt"), "x", encoding="utf-8").write("\n".join(lst) + "\n")
    print(len(rows), "pages;", sum(r["ref_upper"] for r in rows), "of", sum(r["ref_all"] for r in rows), "reference records in the upper register")


if __name__ == "__main__":
    main()
