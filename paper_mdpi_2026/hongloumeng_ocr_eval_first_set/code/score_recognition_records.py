#!/usr/bin/env python3
"""Accuracy of the two recognizers on the reference boxes, counted from the stored per-character records.

  python3 code/score_recognition_records.py --records <file.jsonl> --out-md <file.md> --out-json <file.json>

The records were written with the two recognizers of the article, which are not part of this package; this script
only counts them, so that the figures of the article on color, grayscale and binarized input can be recomputed.

One record per reference character and input condition:
  page    last four digits of the page name
  mode    how the crop of the reference box was prepared: "color" (the scan as it is), "gray" (converted to gray
          levels), "binary" (page binarized with Otsu's threshold)
  order   reading index of the character on the page
  gt      reference character (NFC)
  script  "hanja" (Chinese character), "hangul" (precomposed Hangul syllable), "old_hangul" (archaic Hangul)
  kuk, kuk_p   output of the Kuk-Hanmun recognizer and its probability
  old, old_p   output of the old Hangul recognizer and its probability

Columns of the result: accuracy of each recognizer; "routed" sends Chinese characters to the Kuk-Hanmun recognizer
and Hangul and archaic Hangul to the old Hangul recognizer, which is what the article reports; "either" counts a
character when one of the two recognizers is right.
"""
import argparse
import collections
import json

SCRIPTS = (("hanja", "Chinese characters"), ("hangul", "Hangul syllables"), ("old_hangul", "Archaic Hangul"))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--records", required=True)
    ap.add_argument("--out-md", required=True)
    ap.add_argument("--out-json", required=True)
    a = ap.parse_args()

    stats, modes = {}, []
    with open(a.records, encoding="utf-8") as f:
        for line in f:
            r = json.loads(line)
            if r["mode"] not in stats:
                stats[r["mode"]] = collections.Counter()
                modes.append(r["mode"])
            c, s, t = stats[r["mode"]], r["script"], r["gt"]
            routed = r["kuk"] if s == "hanja" else r["old"]
            c["n:" + s] += 1
            c["kuk:" + s] += int(r["kuk"] == t)
            c["old:" + s] += int(r["old"] == t)
            c["routed:" + s] += int(routed == t)
            c["either:" + s] += int(r["kuk"] == t or r["old"] == t)

    L = ["# Recognition on the reference boxes", "",
         "Accuracy = share of the reference characters whose recognizer output equals the reference character.", "",
         "| Input | Script | Characters | Kuk-Hanmun recognizer | Old Hangul recognizer | Routed by script | Either |",
         "|---|---|---|---|---|---|---|"]
    for m in modes:
        c, tot = stats[m], collections.Counter()
        for s, label in SCRIPTS:
            n = c["n:" + s]
            if not n:
                continue
            for k in ("n", "kuk", "old", "routed", "either"):
                tot[k] += c[k + ":" + s]
            L.append(f"| {m} | {label} | {n:,} | {c['kuk:' + s] / n:.4f} | {c['old:' + s] / n:.4f} | "
                     f"{c['routed:' + s] / n:.4f} | {c['either:' + s] / n:.4f} |")
        if tot["n"]:
            L.append(f"| {m} | all | {tot['n']:,} | {tot['kuk'] / tot['n']:.4f} | {tot['old'] / tot['n']:.4f} | "
                     f"{tot['routed'] / tot['n']:.4f} | {tot['either'] / tot['n']:.4f} |")
    with open(a.out_md, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    with open(a.out_json, "w", encoding="utf-8") as f:
        json.dump({"stats": {m: dict(stats[m]) for m in modes}}, f, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
