#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
merge_audit.py
==============
Audit of the dual-detector merge rule of the deployed pipeline against the ground truth.

The deployed rule (Section 3.4): every box of the old Hangul detector is kept; a box of the Kuk-Hanmun detector is
discarded when its center lies within the half-diagonal of any old Hangul box; each surviving box is read by the
recognizer of its own branch only. The rule can fail in two ways, and this script counts both per reference character:

  misrouting        the character is Chinese, both detectors found it, and the old Hangul box won, so that the
                    character was read by the old Hangul recognizer, whose inventory has no Chinese characters;
  false suppression the Kuk-Hanmun box of the character was discarded because of a NEIGHBORING old Hangul box
                    (no old Hangul box overlaps the character itself), so that the character disappears.

Every reference character falls into exactly one situation (boxes of each detector are matched to the reference
boxes separately, one-to-one, IoU >= threshold):
  A  Kuk-Hanmun box only (kept)                      -> read by the Kuk-Hanmun recognizer
  B  old Hangul box only                             -> read by the old Hangul recognizer
  C  both boxes, Kuk-Hanmun box discarded by merge   -> read by the old Hangul recognizer
  D  both boxes kept                                 -> read twice (one output is a duplicate)
  E  Kuk-Hanmun box only, discarded by the merge     -> lost (false suppression)
  F  no box from either detector                     -> lost (detection miss; not a merge effect)

It also reports an oracle (best achievable with the existing boxes and the two recognizers) and alternative merge
policies. The alternatives are ANALYSIS ONLY: they are scored on the same pages on which they were examined, so they
must be confirmed on held-out pages before any of them is adopted or reported as a result.

Input: the per-page JSON of run_deployed_pipeline_offline.py (with `candidates`) and the ground-truth folder.
Candidate boxes are truncated to integers, as the pipeline does before cropping.
"""
import argparse
import collections
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import evaluate_hongloumeng as E

SIT = {"A": "Kuk-Hanmun box only (kept)", "B": "Old Hangul box only", "C": "Both boxes; Kuk-Hanmun box discarded by merge",
       "D": "Both boxes kept (duplicate output)", "E": "Kuk-Hanmun box only; discarded by merge (false suppression)",
       "F": "No box from either detector"}
POLICIES = collections.OrderedDict([
    ("deployed", "Deployed: Kuk-Hanmun box discarded if its center is within the half-diagonal of an old Hangul box"),
    ("centre_in_box", "Kuk-Hanmun box discarded only if its center lies inside an old Hangul box"),
    ("centre_in_box+script_vote", "As above, and a character found by both detectors is given to the Kuk-Hanmun recognizer when that recognizer reads a Chinese character"),
    ("deployed+script_vote", "Deployed rule, and a character found by both detectors is given to the Kuk-Hanmun recognizer when that recognizer reads a Chinese character"),
    ("iou_old_priority", "Kuk-Hanmun box discarded only if IoU >= 0.5 with an old Hangul box"),
    ("iou_confidence", "IoU >= 0.5 pairs: keep the branch whose recognizer is more confident"),
])


def load_page(path):
    o = json.load(open(path, encoding="utf-8"))
    c = o["candidates"]
    sel = c["kuk_selected"]
    old = np.asarray(c["old"], dtype=np.float64).reshape(-1, 5)
    kuk = np.asarray(c["kuk_" + sel], dtype=np.float64).reshape(-1, 5)
    old[:, :4] = np.trunc(old[:, :4])                 # the pipeline crops with integer coordinates
    kuk[:, :4] = np.trunc(kuk[:, :4])
    kept = np.asarray(c["kuk_selected_kept"], dtype=bool) if len(kuk) else np.zeros(0, dtype=bool)
    rec_old = c["rec"]["old"]
    rec_kuk = c["rec"]["kuk_" + sel]
    rd = lambda r, b: (E.norm_text(r[b][0]), float(r[b][1])) if r is not None else ("", 0.0)
    return dict(old=old, kuk=kuk, kept=kept,
                old_as_old=[rd(r, "old") for r in rec_old], old_as_kuk=[rd(r, "kuk") for r in rec_old],
                kuk_as_kuk=[rd(r, "kuk") for r in rec_kuk], kuk_as_old=[rd(r, "old") for r in rec_kuk],
                final=o["final"])


def centre_inside(kuk, old):
    """[n_kuk] bool: the center of the Kuk-Hanmun box lies inside at least one old Hangul box."""
    if not len(kuk) or not len(old):
        return np.zeros(len(kuk), dtype=bool)
    cx = (kuk[:, 0] + kuk[:, 2]) / 2
    cy = (kuk[:, 1] + kuk[:, 3]) / 2
    ins = (cx[:, None] >= old[None, :, 0]) & (cx[:, None] <= old[None, :, 2]) & \
          (cy[:, None] >= old[None, :, 1]) & (cy[:, None] <= old[None, :, 3])
    return ins.any(axis=1)


def same_char_pairs(kuk, old, discarded, thr):
    """{old index: Kuk-Hanmun index}: discarded Kuk-Hanmun boxes that cover the same character as an old Hangul box."""
    if not len(kuk) or not len(old):
        return {}
    iou = E.iou_matrix(kuk[:, :4], old[:, :4])
    pair = {}
    for j in np.where(discarded)[0]:
        i = int(iou[j].argmax())
        if iou[j, i] >= thr and (i not in pair or iou[j, i] > iou[pair[i], i]):
            pair[i] = int(j)
    return pair


def policy_outputs(pg, policy, iou_thr=0.5):
    """Returns the list of predictions [dict(text, box, order, script, branch)] under a merge policy."""
    old, kuk, kept = pg["old"], pg["kuk"], pg["kept"]
    out = []

    def add(text, box, branch):
        out.append(dict(text=text, box=[float(v) for v in box[:4]], order=len(out) + 1, script=E.script_of(text), branch=branch))

    if policy == "deployed":                          # exactly what the pipeline emitted (same as the main evaluation)
        for f in pg["final"]:
            add(E.norm_text(f["text"]), f["box"], f.get("branch", ""))
        return out

    if policy in ("centre_in_box", "centre_in_box+script_vote", "deployed+script_vote"):
        discarded = ~kept if policy.startswith("deployed") else centre_inside(kuk, old)
        vote = same_char_pairs(kuk, old, discarded, iou_thr) if policy.endswith("script_vote") else {}
        for i in range(len(old)):
            j = vote.get(i)
            if j is not None and E.script_of(pg["kuk_as_kuk"][j][0]) == "hanja":
                add(pg["kuk_as_kuk"][j][0], kuk[j], "kuk")
            else:
                add(pg["old_as_old"][i][0], old[i], "old")
        for j in np.where(~discarded)[0]:
            add(pg["kuk_as_kuk"][j][0], kuk[j], "kuk")
        return out

    iou = E.iou_matrix(kuk[:, :4], old[:, :4]) if len(kuk) and len(old) else np.zeros((len(kuk), len(old)))
    best_o = iou.argmax(axis=1) if len(old) else np.zeros(len(kuk), dtype=int)
    best_v = iou.max(axis=1) if len(old) else np.zeros(len(kuk))
    drop_old, keep_kuk = set(), []
    for j in range(len(kuk)):
        if best_v[j] < iou_thr:
            keep_kuk.append(j)                        # no old Hangul box on the same character
        elif policy == "iou_confidence" and pg["kuk_as_kuk"][j][1] > pg["old_as_old"][int(best_o[j])][1]:
            keep_kuk.append(j)
            drop_old.add(int(best_o[j]))
    for i in range(len(old)):
        if i not in drop_old:
            add(pg["old_as_old"][i][0], old[i], "old")
    for j in keep_kuk:
        add(pg["kuk_as_kuk"][j][0], kuk[j], "kuk")
    return out


def audit_page(gt, pg, thr=0.5, page=""):
    c = collections.Counter()
    live = [g for g in gt if not g["ignore"]]
    gb = [g["box"] for g in live]
    m_old = {i: j for i, j, _ in E.match_boxes(gb, pg["old"][:, :4], thr)} if len(pg["old"]) else {}
    m_kuk = {i: j for i, j, _ in E.match_boxes(gb, pg["kuk"][:, :4], thr)} if len(pg["kuk"]) else {}
    ex, rows = [], []
    for i, g in enumerate(live):
        s, t = g["script"], g["text"]
        o, k = m_old.get(i), m_kuk.get(i)
        if o is None and k is None:
            sit = "F"
        elif o is None:
            sit = "A" if pg["kept"][k] else "E"
        elif k is None:
            sit = "B"
        else:
            sit = "D" if pg["kept"][k] else "C"
        r = dict(page=page, order=g["order"], gt=t, script=s, sit=sit)
        if o is not None:
            r.update(oo=pg["old_as_old"][o][0], oo_p=pg["old_as_old"][o][1], ok=pg["old_as_kuk"][o][0], ok_p=pg["old_as_kuk"][o][1])
        if k is not None:
            r.update(kk=pg["kuk_as_kuk"][k][0], kk_p=pg["kuk_as_kuk"][k][1], ko=pg["kuk_as_old"][k][0], ko_p=pg["kuk_as_old"][k][1])
        rows.append(r)
        if sit == "A":
            ok = r["kk"] == t
        elif sit in ("B", "C"):
            ok = r["oo"] == t
        elif sit == "D":
            ok = r["oo"] == t or r["kk"] == t
        else:
            ok = False
        oracle = any(r.get(q) == t for q in ("oo", "ok", "kk", "ko"))
        c["n"] += 1
        c["n:" + s] += 1
        c["sit:%s:%s" % (sit, s)] += 1
        c["ok:%s:%s" % (sit, s)] += int(ok)
        c["oracle"] += int(oracle)
        c["oracle:" + s] += int(oracle)
        if sit in ("C", "D"):
            c["vote:%s:%s" % (s, E.script_of(r["kk"]) if r["kk"] else "none")] += 1
            c["vote_n:" + s] += 1
        if sit == "C":
            alt = r["kk"] == t
            c["C_alt_ok:" + s] += int(alt)                      # the discarded box would have been read correctly
            c["C_harm:" + s] += int(ok and not alt)             # the discarded reading was wrong and the kept one right
            if alt and not ok and len(ex) < 6:
                ex.append(dict(gt=t, deployed=r["oo"], discarded=r["kk"]))
        if sit == "E":
            c["E_alt_ok:" + s] += int(r["kk"] == t)
    old, kuk, kept = pg["old"], pg["kuk"], pg["kept"]
    c["boxes_old"] += len(old)
    c["boxes_kuk"] += len(kuk)
    c["boxes_kuk_discarded"] += int((~kept).sum()) if len(kuk) else 0
    if len(kuk) and len(old):
        best = E.iou_matrix(kuk[:, :4], old[:, :4]).max(axis=1)
        c["boxes_kuk_discarded_no_overlap"] += int(((~kept) & (best < thr)).sum())
        c["boxes_kuk_discarded_disjoint"] += int(((~kept) & (best <= 0)).sum())
        c["boxes_kuk_kept_overlap"] += int((kept & (best >= thr)).sum())
        c["boxes_kuk_centre_outside_but_discarded"] += int(((~kept) & ~centre_inside(kuk, old)).sum())
    return c, ex, rows


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--gt", required=True)
    ap.add_argument("--pred", required=True, help="output folder of run_deployed_pipeline_offline.py")
    ap.add_argument("--iou", type=float, default=0.5)
    ap.add_argument("--out-md", default=None)
    ap.add_argument("--out-json", default=None)
    ap.add_argument("--out-rows", default=None, help="JSON-lines file with one record per reference character")
    args = ap.parse_args()
    gt_files, pr_files = E.find_json(args.gt), E.find_json(args.pred)
    keys = sorted(set(gt_files) & set(pr_files))
    tot = collections.Counter()
    examples, all_rows = [], []
    pol_counts = {p: {} for p in POLICIES}
    for k in keys:
        gt, _i, _q = E.load_gt(gt_files[k])
        pg = load_page(pr_files[k])
        c, ex, rows = audit_page(gt, pg, args.iou, page=k[-4:])
        tot.update(c)
        all_rows += rows
        examples += [dict(page=k[-4:], **e) for e in ex]
        for p in POLICIES:
            pol_counts[p][k] = E.eval_char_page(gt, policy_outputs(pg, p, args.iou), args.iou)
    n = tot["n"]
    nh = max(1, tot["n:hanja"])
    S3 = ("hanja", "hangul", "old_hangul")
    L = ["# Merge-rule audit", "", f"- pages: {len(keys)}; reference characters: {n:,}; matching IoU >= {args.iou}",
         f"- candidate boxes: old Hangul detector {tot['boxes_old']:,}; Kuk-Hanmun detector {tot['boxes_kuk']:,}, "
         f"of which {tot['boxes_kuk_discarded']:,} were discarded by the merge rule. Of the discarded boxes, "
         f"{tot['boxes_kuk_discarded_no_overlap']:,} overlap no old Hangul box at IoU >= {args.iou} "
         f"({tot['boxes_kuk_discarded_disjoint']:,} overlap none at all), and {tot['boxes_kuk_centre_outside_but_discarded']:,} "
         f"have their center outside every old Hangul box. {tot['boxes_kuk_kept_overlap']:,} Kuk-Hanmun boxes were kept "
         f"although an old Hangul box overlaps them at IoU >= {args.iou}.", "",
         "## Situation of every reference character", "",
         "The boxes of each detector are matched to the reference boxes separately, so the two lost situations (E, F) "
         "can differ by a few characters from the deletions of the end-to-end evaluation, in which the final output is matched as a whole.", "",
         "| Situation | Chinese | correct | Hangul | correct | Archaic Hangul | correct | All | Share |", "|---|---|---|---|---|---|---|---|---|"]
    for sit, lab in SIT.items():
        row, alln = [], 0
        for s in S3:
            a, b = tot["sit:%s:%s" % (sit, s)], tot["ok:%s:%s" % (sit, s)]
            alln += a
            row += [f"{a:,}", f"{b:,}"]
        alln += tot["sit:%s:other" % sit]
        L.append(f"| {sit}. {lab} | " + " | ".join(row) + f" | {alln:,} | {alln / max(1, n):.4f} |")
    mis, sup = tot["sit:C:hanja"], tot["sit:E:hanja"]
    sup_all = sum(tot["sit:E:" + s] for s in E.SCRIPTS)
    dup_all = sum(tot["sit:D:" + s] for s in E.SCRIPTS)
    good = tot["C_harm:hangul"] + tot["C_harm:old_hangul"]
    both_h = tot["sit:C:hangul"] + tot["sit:C:old_hangul"]
    L += ["", "## Failure rates of the merge rule", "",
          "| Quantity | Count | Rate |", "|---|---|---|",
          f"| Misrouting: Chinese characters read by the old Hangul recognizer because the merge discarded their Kuk-Hanmun box (C) | {mis:,} | {mis / nh:.4f} of {tot['n:hanja']:,} Chinese characters |",
          f"| … of which the discarded box had been read correctly by the Kuk-Hanmun recognizer | {tot['C_alt_ok:hanja']:,} | {tot['C_alt_ok:hanja'] / nh:.4f} |",
          f"| False suppression: Chinese characters whose only box was discarded because of a neighboring old Hangul box (E) | {sup:,} | {sup / nh:.4f} of Chinese characters; {sup_all / max(1, n):.4f} of all characters ({sup_all:,}) |",
          f"| … of which the discarded box had been read correctly by the Kuk-Hanmun recognizer | {tot['E_alt_ok:hanja']:,} | {tot['E_alt_ok:hanja'] / nh:.4f} |",
          f"| Merge-rule failures on Chinese characters, total (C + E) | {mis + sup:,} | {(mis + sup) / nh:.4f} of Chinese characters; {(mis + sup) / max(1, n):.4f} of all characters |",
          f"| Chinese characters found by the old Hangul detector only (B; a detection effect, not a merge effect) | {tot['sit:B:hanja']:,} | {tot['sit:B:hanja'] / nh:.4f} |",
          f"| Chinese characters found by neither detector (F; a detection effect) | {tot['sit:F:hanja']:,} | {tot['sit:F:hanja'] / nh:.4f} |",
          f"| Characters output twice (D, all scripts) | {dup_all:,} | {dup_all / max(1, n):.4f} |",
          f"| Hangul and archaic-Hangul characters found by both detectors (C): the kept old Hangul reading is correct | {tot['ok:C:hangul'] + tot['ok:C:old_hangul']:,} of {both_h:,} | {(tot['ok:C:hangul'] + tot['ok:C:old_hangul']) / max(1, both_h):.4f} |",
          f"| … of which the discarded Kuk-Hanmun reading was wrong (the rule prevented an error) | {good:,} | {good / max(1, both_h):.4f} |",
          "", "## What the Kuk-Hanmun recognizer reads on characters found by both detectors (C and D)", "",
          "Rows: script of the reference character. Columns: script of the Kuk-Hanmun recognizer's top-1 reading. "
          "This shows how far that recognizer could serve as a script vote.", "",
          "| Reference script | N | reads Chinese | reads Hangul syllable | reads archaic Hangul | reads other |", "|---|---|---|---|---|---|"]
    for s in S3:
        nn = max(1, tot["vote_n:" + s])
        L.append(f"| {E.SCRIPT_LABEL[s]} | {tot['vote_n:' + s]:,} | " + " | ".join(
            f"{tot['vote:%s:%s' % (s, q)]:,} ({tot['vote:%s:%s' % (s, q)] / nn:.4f})" for q in ("hanja", "hangul", "old_hangul", "other")) + " |")
    L += ["", "## Upper bound and alternative merge policies (same pages; analysis only)", "",
          f"Oracle = a reference character counts as correct if either recognizer reads it correctly on any box that matches it: "
          f"{tot['oracle']:,} / {n:,} = {tot['oracle'] / max(1, n):.4f} "
          f"(Chinese {tot['oracle:hanja'] / nh:.4f}, Hangul {tot['oracle:hangul'] / max(1, tot['n:hangul']):.4f}, "
          f"archaic Hangul {tot['oracle:old_hangul'] / max(1, tot['n:old_hangul']):.4f}).", "",
          "| Policy | Predictions | E2E precision | E2E recall | E2E F1 | CER aligned | Chinese recall | Hangul recall | Archaic-Hangul recall | Insertions |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    res_pol = {}
    for p, d in POLICIES.items():
        t = E.sum_counts(pol_counts[p].values())
        m = E._scalar(E.metrics(t))
        res_pol[p] = dict(metrics=m, totals=dict(t), description=d)
        L.append(f"| {d} | {t.get('n_pred', 0):,} | {m['e2e_precision']:.4f} | {m['e2e_recall']:.4f} | {m['e2e_f1']:.4f} | {m['cer_aligned']:.4f} | "
                 f"{m['e2e_recall:hanja']:.4f} | {m['e2e_recall:hangul']:.4f} | {m['e2e_recall:old_hangul']:.4f} | {t.get('ins', 0):,} |")
    if examples:
        L += ["", "## Examples of misrouted Chinese characters (reference / deployed output / discarded reading)", ""]
        L.append(", ".join(f"{e['gt']} / {e['deployed']} / {e['discarded']} (p. {e['page']})" for e in examples[:24]))
    md = "\n".join(L) + "\n"
    if args.out_md:
        open(args.out_md, "w", encoding="utf-8").write(md)
    if args.out_json:
        json.dump(dict(pages=keys, totals=dict(tot), policies=res_pol, examples=examples), open(args.out_json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if args.out_rows:
        with open(args.out_rows, "w", encoding="utf-8") as f:
            for r in all_rows:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(md)


if __name__ == "__main__":
    main()
