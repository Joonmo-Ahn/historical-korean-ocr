#!/usr/bin/env python3
"""Detection recall of each detector taken alone, by script, on the annotated pages.

The page files written by run_deployed_pipeline_offline.py keep the boxes of each detector before the merge rule
(candidates.old, candidates.kuk_orig, candidates.kuk_bin). This script matches each list separately to the
reference boxes (one-to-one, IoU >= 0.5, same matching as evaluate_hongloumeng.py) and reports recall by script
and precision. It answers: which characters does a detector find by itself, before the other branch is involved?

Usage:
  python3 detector_alone_recall.py --gt <gt dir> --runs <run dir> [<run dir> ...] --out-md x.md --out-json x.json
"""
import argparse
import collections
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import evaluate_hongloumeng as ev   # noqa: E402

SCRIPTS = ("hanja", "hangul", "old_hangul")


def one_run(gt_files, run_dir, thr):
    pr_files = ev.find_json(run_dir)
    tot = collections.Counter()
    pages = 0
    for key, gpath in sorted(gt_files.items()):
        if key not in pr_files:
            continue
        pages += 1
        recs, _info, _qa = ev.load_gt(gpath)
        live = [r for r in recs if not r["ignore"]]
        gt_boxes = np.asarray([r["box"] for r in live], dtype=np.float64).reshape(-1, 4)
        cand = json.load(open(pr_files[key], encoding="utf-8")).get("candidates", {})
        sel = cand.get("kuk_selected", "orig")
        lists = dict(old=cand.get("old", []), kuk_orig=cand.get("kuk_orig", []), kuk_bin=cand.get("kuk_bin", []))
        lists["kuk_selected"] = lists["kuk_" + sel] if ("kuk_" + sel) in lists else lists["kuk_orig"]
        for r in live:
            tot["gt:" + r["script"]] += 1
        for name, boxes in lists.items():
            pb = np.asarray([b[:4] for b in boxes], dtype=np.float64).reshape(-1, 4)
            tot[f"{name}:n_pred"] += len(pb)
            for i, _j, _iou in ev.match_boxes(gt_boxes, pb, thr):
                tot[f"{name}:tp:" + live[i]["script"]] += 1
                tot[f"{name}:tp"] += 1
    out = dict(run=os.path.basename(os.path.normpath(run_dir)), pages=pages, gt={s: tot["gt:" + s] for s in SCRIPTS}, detectors={})
    n_gt = sum(tot["gt:" + s] for s in SCRIPTS) + tot["gt:other"]
    for name in ("old", "kuk_selected", "kuk_orig", "kuk_bin"):
        d = dict(n_pred=tot[f"{name}:n_pred"], tp=tot[f"{name}:tp"],
                 precision=tot[f"{name}:tp"] / tot[f"{name}:n_pred"] if tot[f"{name}:n_pred"] else None,
                 recall=tot[f"{name}:tp"] / n_gt if n_gt else None)
        for s in SCRIPTS:
            d["tp:" + s] = tot[f"{name}:tp:" + s]
            d["recall:" + s] = tot[f"{name}:tp:" + s] / tot["gt:" + s] if tot["gt:" + s] else None
        out["detectors"][name] = d
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--gt", required=True)
    ap.add_argument("--runs", nargs="+", required=True)
    ap.add_argument("--labels", nargs="*", default=[], help="one label per run (optional)")
    ap.add_argument("--iou", type=float, default=0.5)
    ap.add_argument("--out-md", required=True)
    ap.add_argument("--out-json", required=True)
    a = ap.parse_args()
    gt_files = ev.find_json(a.gt)
    res = []
    for k, r in enumerate(a.runs):
        o = one_run(gt_files, r, a.iou)
        o["label"] = a.labels[k] if k < len(a.labels) else o["run"]
        res.append(o)
    with open(a.out_json, "w", encoding="utf-8") as f:
        json.dump(dict(iou=a.iou, gt_dir=a.gt, runs=res), f, ensure_ascii=False, indent=1)

    def f4(v):
        return "-" if v is None else f"{v:.4f}"
    L = ["# Detection recall of each detector taken alone (before the merge rule)", "",
         f"One-to-one matching at IoU >= {a.iou}. Recall by script divides by the reference characters of that script. "
         "'Kuk-Hanmun detector' = the pass that the pipeline kept (page as scanned or binarized copy).", ""]
    if res:
        g = res[0]["gt"]
        L += [f"Reference characters: Chinese {g['hanja']:,}, Hangul {g['hangul']:,}, archaic Hangul {g['old_hangul']:,} ({res[0]['pages']} pages).", ""]
    L += ["| Run | Detector | Boxes | Precision | Recall, all | Recall, Chinese | Recall, Hangul | Recall, archaic Hangul |", "|---|---|---|---|---|---|---|---|"]
    for o in res:
        for name, lab in (("old", "Old Hangul detector alone"), ("kuk_selected", "Kuk-Hanmun detector alone"),
                          ("kuk_orig", "Kuk-Hanmun detector, page as scanned"), ("kuk_bin", "Kuk-Hanmun detector, binarized copy")):
            d = o["detectors"][name]
            L.append(f"| {o['label']} | {lab} | {d['n_pred']:,} | {f4(d['precision'])} | {f4(d['recall'])} | {f4(d['recall:hanja'])} | {f4(d['recall:hangul'])} | {f4(d['recall:old_hangul'])} |")
    with open(a.out_md, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
