#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
evaluate_hongloumeng.py
=======================
Evaluation protocol for the Honglou Meng (紅樓夢) test subset
(manuscript publications-4565625, revision of December 2026).

The script compares OCR output with a manually corrected character-level ground truth
and reports every figure used in the revised manuscript. It has no dependency on the
OCR models themselves, so that the released subset can be re-scored by a third party.

Protocol (fixed before any system was scored)
---------------------------------------------
* Unit of evaluation: one extended grapheme cluster (UAX #29) after NFC normalization (UAX #15).
  A syllable block of archaic Hangul written with conjoining jamo therefore counts as ONE character,
  and a CJK compatibility ideograph is equal to its unified form. White space is removed.
* Ground truth: one record per character (transcription, box, reading index). Records whose
  transcription is empty or an illegibility mark are "don't care": they take part in the matching,
  are not counted as reference characters, and a prediction matched to one of them is removed from
  the hypothesis.
* Character-level systems (a box and a label per character):
    - one-to-one matching of predicted and reference boxes among the pairs with IoU >= 0.5:
      the Hungarian assignment that maximizes the sum of (1 + IoU) over the matched pairs. Every
      admissible pair contributes between 1.5 and 2, so the assignment has the largest number of
      pairs whenever fewer than four pairs compete for the same boxes (the case for character
      boxes) and, among such assignments, the largest total IoU. Without SciPy the pairs are
      taken greedily in decreasing order of IoU;
    - detection P/R/F1 (geometry only), end-to-end P/R/F1 (geometry and label),
      recognition accuracy on matched boxes;
    - CER_aligned = (S + D + I) / N, where S = matched pairs with different labels,
      D = unmatched reference characters, I = unmatched predictions. It needs no reading order.
* All systems, including line-level engines and text-only output (VLM):
    - bag-of-characters P/R/F1 per page (multiset intersection; position is ignored, so the
      score can only over-estimate a system and never penalizes its reading order);
    - CER_seq = Levenshtein distance between the system's own output order and the reference
      reading order, divided by N (this one does include reading-order errors).
* Break-down by script of the REFERENCE character: Chinese character (hanja), precomposed Hangul
  syllable (hangul), archaic Hangul block that needs conjoining jamo (old_hangul), other.
* Aggregation: micro (all characters pooled), macro over pages, and volume-balanced macro
  (micro inside each volume, then the mean over volumes).
* Uncertainty: stratified page-level bootstrap (pages resampled with replacement inside each
  volume, B = 10,000, percentile 95% interval). Two systems are compared on the same pages with
  a paired bootstrap of the difference and a Wilcoxon signed-rank test over pages.

Sub-commands
------------
  qa        quality report of the ground-truth files (no system involved)
  char      score a character-level system
  text      score a line-level or text-only system
  compare   paired comparison of two result files written by `char` / `text`
  selftest  unit tests of the metric code on hand-computed cases

Input formats
-------------
ground truth : labeling-tool JSON  {"info": {"width", "height"},
               "labels": [{"index", "comment", "code", "mark": {"x","y","width","height"}}, ...]}
               The transcription is read from "comment" ("code" is a hexadecimal code point for
               records edited by the annotator and the character itself otherwise; it is used
               only as a consistency check).
char system  : {"final": [{"text", "box": [x1,y1,x2,y2], "global_order", "branch"}, ...]}
               (output of run_deployed_pipeline_offline.py) or the labeling-tool JSON above.
text system  : {"text": "..."}  or  {"regions": [{"text": "...", "box": [x1,y1,x2,y2]}, ...]}
               (regions in the system's own reading order).

Python >= 3.8, numpy and scipy. Without scipy the script still runs, but the boxes are matched greedily, which
can change the box-matched scores, and the Wilcoxon test is left out. Characters are split with a built-in
rule (`graphemes_fallback`), so that the scores do not depend on whether, or in which version, the `regex`
module is installed; `selftest` compares the rule with `regex` when that module is present.
"""
import argparse
import bisect
import collections
import json
import math
import os
import re
import sys
import unicodedata

import numpy as np

try:
    from scipy.optimize import linear_sum_assignment
except Exception:                                       # pragma: no cover
    linear_sum_assignment = None
try:
    from scipy.stats import wilcoxon as _wilcoxon
except Exception:                                       # pragma: no cover
    _wilcoxon = None
try:
    import regex as _regex
except Exception:
    _regex = None

SCRIPTS = ("hanja", "hangul", "old_hangul", "other")
SCRIPT_LABEL = {"hanja": "Chinese characters", "hangul": "Hangul syllables (precomposed)",
                "old_hangul": "Archaic Hangul (conjoining jamo)", "other": "Other"}
DEFAULT_IGNORE = ("", "□", "■", "〓", "▨", "?", "？", "*")
VARIANTS = {}          # table name -> {character: set of characters listed as its variants}; filled by --variants
sys.setrecursionlimit(20000)


def load_variants(spec):
    """spec: 'name=path'. The file has one pair per line: a <TAB> b [<TAB> relation]. The relation is symmetric and
    is NOT closed transitively."""
    name, path = spec.split("=", 1)
    tab = collections.defaultdict(set)
    n = 0
    for ln in open(path, encoding="utf-8"):
        if ln.startswith("#") or not ln.strip():
            continue
        a, b = ln.rstrip("\n").split("\t")[:2]
        a, b = norm_text(a), norm_text(b)
        if a and b and a != b:
            tab[a].add(b)
            tab[b].add(a)
            n += 1
    VARIANTS[name] = dict(tab)
    return name, n


def _max_matching(left, right, related):
    """Maximum bipartite matching (augmenting paths) between two token lists. Returns [(i_left, j_right)]."""
    adj = [[j for j, b in enumerate(right) if related(a, b)] for a in left]
    match_r = [-1] * len(right)

    def augment(i, seen):
        for j in adj[i]:
            if j in seen:
                continue
            seen.add(j)
            if match_r[j] < 0 or augment(match_r[j], seen):
                match_r[j] = i
                return True
        return False

    for i in range(len(left)):
        if adj[i]:
            augment(i, set())
    return [(match_r[j], j) for j in range(len(right)) if match_r[j] >= 0]

# ----------------------------------------------------------------------------------------------
# 1. Unicode utilities
# ----------------------------------------------------------------------------------------------


def _hst(cp):
    """Hangul syllable type of a code point (UAX #29, Table 2)."""
    if 0x1100 <= cp <= 0x115F or 0xA960 <= cp <= 0xA97C:
        return "L"
    if 0x1160 <= cp <= 0x11A7 or 0xD7B0 <= cp <= 0xD7C6:
        return "V"
    if 0x11A8 <= cp <= 0x11FF or 0xD7CB <= cp <= 0xD7FB:
        return "T"
    if 0xAC00 <= cp <= 0xD7A3:
        return "LV" if (cp - 0xAC00) % 28 == 0 else "LVT"
    return None


def _is_extend(ch):
    cp = ord(ch)
    if cp == 0x200D or 0xFE00 <= cp <= 0xFE0F or 0xE0100 <= cp <= 0xE01EF:
        return True
    return unicodedata.category(ch) in ("Mn", "Me", "Mc")


def graphemes_fallback(s):
    """Extended grapheme clusters for the scripts of this corpus (Hangul rules GB6-GB8, GB9, GB9a).
    This is the rule that all scores use; `selftest` checks it against `regex` when that module is installed.
    For scripts outside the corpus (e.g. the conjuncts of Indic scripts, rule GB9c) it can split a cluster that
    a full implementation of UAX #29 keeps together."""
    out, prev = [], None
    for ch in s:
        t = _hst(ord(ch))
        join = False
        if out:
            if _is_extend(ch):
                join = True
            elif prev == "L" and t in ("L", "V", "LV", "LVT"):
                join = True
            elif prev in ("LV", "V") and t in ("V", "T"):
                join = True
            elif prev in ("LVT", "T") and t == "T":
                join = True
        if join:
            out[-1] += ch
        else:
            out.append(ch)
        prev = t
    return out


def graphemes(s):
    # Always the built-in rule: with `regex` installed, one output text of the compared systems (a string in an
    # Indic script) was split differently, so the same command gave different counts on different machines.
    return graphemes_fallback(s)


def norm_text(s):
    """NFC, then removal of white space and zero-width characters."""
    s = unicodedata.normalize("NFC", s or "")
    return "".join(ch for ch in s if not ch.isspace() and ch not in "​﻿")


def tokens_of(s):
    return graphemes(norm_text(s))


def _is_han(cp):
    return (0x4E00 <= cp <= 0x9FFF or 0x3400 <= cp <= 0x4DBF or 0x20000 <= cp <= 0x323AF
            or 0xF900 <= cp <= 0xFAFF or 0x2F800 <= cp <= 0x2FA1F or cp == 0x3007)


def script_of(tok):
    cps = [ord(c) for c in tok if not _is_extend(c)]
    if not cps:
        return "other"
    if all(_is_han(c) for c in cps):
        return "hanja"
    if any(_hst(c) in ("L", "V", "T") for c in cps):
        return "old_hangul"
    if len(cps) == 1 and 0xAC00 <= cps[0] <= 0xD7A3:
        return "hangul"
    return "other"


def decode_code(code):
    """'8cc8' -> '賈';  'U+1112U+119E' or '1112 119e' -> the jamo sequence;  anything else -> None."""
    s = (code or "").strip()
    if not s:
        return None
    parts = [p for p in re.split(r"U\+|[\s,_+-]+", s) if p]
    if parts and all(re.fullmatch(r"[0-9A-Fa-f]{4,6}", p) for p in parts):
        try:
            return "".join(chr(int(p, 16)) for p in parts)
        except (ValueError, OverflowError):
            return None
    return None


# ----------------------------------------------------------------------------------------------
# 2. Loading
# ----------------------------------------------------------------------------------------------

def page_key(name):
    stem = os.path.splitext(os.path.basename(name))[0]
    for suf in (".raw",):
        if stem.endswith(suf):
            stem = stem[:-len(suf)]
    return "_".join(unicodedata.normalize("NFC", stem).split())


def volume_of(key):
    m = re.search(r"_(\d{3})_", key)
    return m.group(1) if m else "000"


def find_json(root):
    out = {}
    for d, _sub, files in os.walk(root):
        for f in files:
            if f.endswith(".json") and not f.startswith("_"):
                out[page_key(f)] = os.path.join(d, f)
    return out


def _xywh_to_xyxy(m):
    x, y, w, h = float(m["x"]), float(m["y"]), float(m["width"]), float(m["height"])
    return [x, y, x + w, y + h]


def load_gt(path, ignore=DEFAULT_IGNORE):
    """Returns (records, info, qa). A record: dict(text, box, order, script, ignore)."""
    obj = json.load(open(path, encoding="utf-8"))
    recs, qa = [], collections.Counter()
    for k, lab in enumerate(obj.get("labels", [])):
        raw_comment = lab.get("comment", "") or ""
        raw_code = lab.get("code", "") or ""
        text = norm_text(raw_comment)
        # Provenance of the label, read from the `code` field of the labeling tool (a proxy, used only in `qa`):
        #   no code            -> the box was drawn by the annotator
        #   hex of the comment -> the label was typed by the annotator (the tool stores the code points, e.g. '8cc8')
        #   literal == comment -> the record is as the first-pass OCR left it
        #   anything else      -> the comment was changed and `code` still holds the earlier value
        hexcat = lambda s: "".join(format(ord(c), "x") for c in s)
        if not raw_code.strip():
            if text:
                qa["code_missing"] += 1
        elif norm_text(raw_code) == text:
            qa["code_literal_same"] += 1
        elif raw_code.strip().lower() in (hexcat(raw_comment), hexcat(raw_comment.strip()), hexcat(text)):
            qa["code_is_hex"] += 1
        else:
            qa["code_differs"] += 1
            if not text:
                dec = decode_code(raw_code)
                text = norm_text(dec if dec is not None else raw_code)
                qa["text_from_code"] += 1
        m = lab.get("mark") or {}
        try:
            box = _xywh_to_xyxy(m)
        except (KeyError, TypeError, ValueError):
            qa["bad_box"] += 1
            continue
        if any(abs(v - round(v)) > 1e-6 for v in (float(m["x"]), float(m["y"]), float(m["width"]), float(m["height"]))):
            qa["box_is_float"] += 1
        try:
            order = int(str(lab.get("index", k + 1)).strip())
        except ValueError:
            order = k + 1
            qa["bad_index"] += 1
        toks = graphemes(text)
        ign = (text in ignore) or len(toks) == 0
        if len(toks) > 1:
            qa["multi_grapheme"] += 1
        if raw_comment and unicodedata.normalize("NFC", raw_comment) != raw_comment:
            qa["not_nfc"] += 1
        recs.append(dict(text=text, box=box, order=order, script=script_of(text) if not ign else "other", ignore=ign,
                         id=lab.get("id", "")))
    return recs, obj.get("info", {}), qa


def load_pred_char(path):
    obj = json.load(open(path, encoding="utf-8"))
    recs = []
    if "final" in obj:
        for k, it in enumerate(obj["final"]):
            t = norm_text(it.get("text", ""))
            recs.append(dict(text=t, box=[float(v) for v in it["box"][:4]], order=int(it.get("global_order", k + 1)),
                             script=script_of(t), branch=it.get("branch", ""), score=float(it.get("det_score", 1.0))))
    else:
        labels = obj.get("labels", obj.get("result", []))
        for k, lab in enumerate(labels):
            t = norm_text(lab.get("comment", ""))
            try:
                order = int(str(lab.get("global_order", lab.get("index", k + 1))).strip())
            except ValueError:
                order = k + 1
            recs.append(dict(text=t, box=_xywh_to_xyxy(lab["mark"]), order=order, script=script_of(t), branch="",
                             score=float(lab.get("prob", 1.0))))
    return recs


def load_pred_text(path):
    """Returns (tokens in the system's order, list of region boxes or None)."""
    obj = json.load(open(path, encoding="utf-8"))
    if "regions" in obj:
        toks, boxes = [], []
        for r in obj["regions"]:
            toks += tokens_of(r.get("text", ""))
            b = r.get("box")
            if b is not None:
                boxes.append([float(v) for v in b[:4]])
        return toks, (boxes if boxes else None)
    if "text" in obj:
        return tokens_of(obj["text"]), None
    recs = sorted(load_pred_char(path), key=lambda r: r["order"])
    return [t for r in recs for t in graphemes(r["text"])], [r["box"] for r in recs]


def load_pred_regions(path):
    """Line-level output as a list of (box, tokens); None when the file has no region boxes."""
    obj = json.load(open(path, encoding="utf-8"))
    if "regions" not in obj:
        return None
    out = []
    for r in obj["regions"]:
        box = r.get("box")
        if box is None:
            return None
        out.append(([float(v) for v in box[:4]], tokens_of(r.get("text", ""))))
    return out


# ----------------------------------------------------------------------------------------------
# 3. Matching and string distance
# ----------------------------------------------------------------------------------------------

def iou_matrix(a, b):
    a = np.asarray(a, dtype=np.float64).reshape(-1, 4)
    b = np.asarray(b, dtype=np.float64).reshape(-1, 4)
    ix1 = np.maximum(a[:, None, 0], b[None, :, 0])
    iy1 = np.maximum(a[:, None, 1], b[None, :, 1])
    ix2 = np.minimum(a[:, None, 2], b[None, :, 2])
    iy2 = np.minimum(a[:, None, 3], b[None, :, 3])
    inter = np.clip(ix2 - ix1, 0, None) * np.clip(iy2 - iy1, 0, None)
    aa = np.clip(a[:, 2] - a[:, 0], 0, None) * np.clip(a[:, 3] - a[:, 1], 0, None)
    bb = np.clip(b[:, 2] - b[:, 0], 0, None) * np.clip(b[:, 3] - b[:, 1], 0, None)
    union = aa[:, None] + bb[None, :] - inter
    return np.where(union > 0, inter / np.where(union > 0, union, 1), 0.0)


def match_boxes(gt_boxes, pr_boxes, thr=0.5):
    """One-to-one matching among the pairs with IoU >= thr. Returns [(i_gt, j_pred, iou)].

    With SciPy: the assignment that maximizes the sum of (1 + IoU) over the matched pairs (see the module
    docstring). Without SciPy: greedy, in decreasing order of IoU.
    """
    if len(gt_boxes) == 0 or len(pr_boxes) == 0:
        return []
    iou = iou_matrix(gt_boxes, pr_boxes)
    valid = iou >= thr
    if linear_sum_assignment is not None:
        cost = np.where(valid, -(1.0 + iou), 0.0)
        rows, cols = linear_sum_assignment(cost)
        return [(int(i), int(j), float(iou[i, j])) for i, j in zip(rows, cols) if valid[i, j]]
    pairs, used_i, used_j = [], set(), set()
    for flat in np.argsort(-iou, axis=None):
        i, j = divmod(int(flat), iou.shape[1])
        if iou[i, j] < thr:
            break
        if i in used_i or j in used_j:
            continue
        used_i.add(i)
        used_j.add(j)
        pairs.append((i, j, float(iou[i, j])))
    return pairs


def levenshtein(a, b):
    """Edit distance between two token lists (unit costs)."""
    if len(a) == 0:
        return len(b)
    if len(b) == 0:
        return len(a)
    vocab = {}
    ia = np.array([vocab.setdefault(t, len(vocab)) for t in a])
    ib = np.array([vocab.setdefault(t, len(vocab)) for t in b])
    ar = np.arange(len(ib) + 1)
    prev = ar.copy()
    for i in range(1, len(ia) + 1):
        cur = np.empty_like(prev)
        cur[0] = i
        sub = prev[:-1] + (ib != ia[i - 1])
        dele = prev[1:] + 1
        cur[1:] = np.minimum(sub, dele)
        cur = np.minimum.accumulate(cur - ar) + ar          # insertions along the row
        prev = cur
    return int(prev[-1])


def lis_length(seq):
    tails = []
    for v in seq:
        k = bisect.bisect_left(tails, v)
        if k == len(tails):
            tails.append(v)
        else:
            tails[k] = v
    return len(tails)


# ----------------------------------------------------------------------------------------------
# 4. Per-page counts
# ----------------------------------------------------------------------------------------------

def bag_counts(gt_tokens, pr_tokens, c, vocab=None):
    g, p = collections.Counter(gt_tokens), collections.Counter(pr_tokens)
    c["bag_n_gt"] += sum(g.values())
    c["bag_n_pred"] += sum(p.values())
    for t, n in g.items():
        s = script_of(t)
        hit = min(n, p.get(t, 0))
        c["bag_tp"] += hit
        c["bag_tp:" + s] += hit
        c["bag_n_gt:" + s] += n
        if vocab is not None and t in vocab:
            c["bag_n_gt_invocab"] += n
            c["bag_tp_invocab"] += hit
            c["bag_n_gt_invocab:" + s] += n
    for t, n in p.items():
        s = script_of(t)
        c["bag_n_pred:" + s] += n
        c["bag_tp_pred:" + s] += min(n, g.get(t, 0))
    if VARIANTS:
        left = [t for t, n in g.items() for _ in range(n - min(n, p.get(t, 0)))]
        right = [t for t, n in p.items() for _ in range(n - min(n, g.get(t, 0)))]
        for name, tab in VARIANTS.items():
            for i, _j in _max_matching(left, right, lambda a, b: b in tab.get(a, ())):
                c["bag_tpv@" + name] += 1
                c["bag_tpv@%s:%s" % (name, script_of(left[i]))] += 1


def eval_char_page(gt, pred, thr=0.5):
    """gt / pred: lists of records (see load_gt / load_pred_char). Returns a Counter of sufficient statistics."""
    c = collections.Counter()
    pairs = match_boxes([g["box"] for g in gt], [p["box"] for p in pred], thr)
    m_gt = {i: j for i, j, _ in pairs}
    m_pr = {j: i for i, j, _ in pairs}
    ignored_pred = set(j for i, j in m_gt.items() if gt[i]["ignore"])
    order_pairs = []
    for i, g in enumerate(gt):
        if g["ignore"]:
            c["gt_ignored"] += 1
            continue
        s = g["script"]
        c["n_gt"] += 1
        c["n_gt:" + s] += 1
        if i in m_gt:
            p = pred[m_gt[i]]
            c["tp_det"] += 1
            c["det:" + s] += 1
            ok = p["text"] == g["text"]
            if ok:
                c["tp_e2e"] += 1
                c["e2e:" + s] += 1
            else:
                c["sub"] += 1
                c["sub:" + s] += 1
                for name, tab in VARIANTS.items():
                    if p["text"] in tab.get(g["text"], ()):
                        c["subv@" + name] += 1
                        c["subv@%s:%s" % (name, s)] += 1
            c["conf:%s>%s" % (s, p["script"])] += 1
            if p.get("branch"):
                c["route:%s>%s" % (s, p["branch"])] += 1
                if ok:
                    c["route_ok:%s>%s" % (s, p["branch"])] += 1
            order_pairs.append((g["order"], p["order"]))
        else:
            c["del"] += 1
            c["del:" + s] += 1
    kept_pred = []
    for j, p in enumerate(pred):
        if j in ignored_pred:
            c["pred_ignored"] += 1
            continue
        kept_pred.append(p)
        c["n_pred"] += 1
        c["n_pred:" + p["script"]] += 1
        if j in m_pr:
            if p["text"] == gt[m_pr[j]]["text"]:
                c["e2e_pred:" + p["script"]] += 1
        else:
            c["ins"] += 1
            c["ins:" + p["script"]] += 1
    gt_seq = [g["text"] for g in sorted((g for g in gt if not g["ignore"]), key=lambda r: r["order"])]
    pr_seq = [p["text"] for p in sorted(kept_pred, key=lambda r: r["order"])]
    bag_counts(gt_seq, pr_seq, c)
    c["seq_edit"] = levenshtein(gt_seq, pr_seq)
    c["seq_n_gt"] = len(gt_seq)
    order_pairs.sort()
    c["order_lis"] = lis_length([po for _go, po in order_pairs])
    c["order_n"] = len(order_pairs)
    return c


def line_bag_counts(live, regions, c):
    """Bag-of-characters restricted to lines: a reference character can only be matched by an output character of
    the region whose box contains its center (the smallest such region when several do). Reference characters outside
    every region are misses; output characters without a counterpart in their own region are false positives."""
    boxes = np.asarray([r[0] for r in regions], dtype=np.float64).reshape(-1, 4)
    area = (boxes[:, 2] - boxes[:, 0]) * (boxes[:, 3] - boxes[:, 1]) if len(boxes) else np.zeros(0)
    per_region = [[] for _ in regions]
    for g in live:
        c["lbag_n_gt"] += 1
        c["lbag_n_gt:" + g["script"]] += 1
        if not len(boxes):
            continue
        cx, cy = (g["box"][0] + g["box"][2]) / 2.0, (g["box"][1] + g["box"][3]) / 2.0
        inside = np.where((boxes[:, 0] <= cx) & (cx <= boxes[:, 2]) & (boxes[:, 1] <= cy) & (cy <= boxes[:, 3]))[0]
        if len(inside):
            per_region[int(inside[np.argmin(area[inside])])].append(g["text"])
    for (_box, toks), gts in zip(regions, per_region):
        gc, pc = collections.Counter(gts), collections.Counter(toks)
        for t, n in gc.items():
            hit = min(n, pc.get(t, 0))
            c["lbag_tp"] += hit
            c["lbag_tp:" + script_of(t)] += hit
        for t, n in pc.items():
            c["lbag_n_pred"] += n
            c["lbag_n_pred:" + script_of(t)] += n
            c["lbag_tp_pred:" + script_of(t)] += min(n, gc.get(t, 0))


def eval_text_page(gt, pr_tokens, region_boxes=None, vocab=None, regions=None):
    c = collections.Counter()
    live = sorted((g for g in gt if not g["ignore"]), key=lambda r: r["order"])
    gt_seq = [g["text"] for g in live]
    c["gt_ignored"] = sum(1 for g in gt if g["ignore"])
    c["n_gt"] = len(gt_seq)
    c["n_pred"] = len(pr_tokens)
    for g in live:
        c["n_gt:" + g["script"]] += 1
    bag_counts(gt_seq, pr_tokens, c, vocab)
    c["seq_edit"] = levenshtein(gt_seq, pr_tokens)
    c["seq_n_gt"] = len(gt_seq)
    if region_boxes:
        rb = np.asarray(region_boxes, dtype=np.float64).reshape(-1, 4)
        for g in live:
            cx, cy = (g["box"][0] + g["box"][2]) / 2.0, (g["box"][1] + g["box"][3]) / 2.0
            inside = bool(np.any((rb[:, 0] <= cx) & (cx <= rb[:, 2]) & (rb[:, 1] <= cy) & (cy <= rb[:, 3])))
            c["cover_n"] += 1
            c["cover_hit"] += int(inside)
            c["cover_n:" + g["script"]] += 1
            c["cover_hit:" + g["script"]] += int(inside)
    if regions is not None:
        line_bag_counts(live, regions, c)
    return c


# ----------------------------------------------------------------------------------------------
# 5. Metrics from counts (works on scalars and on numpy arrays of bootstrap replicates)
# ----------------------------------------------------------------------------------------------

def _div(a, b):
    a = np.asarray(a, dtype=np.float64)
    b = np.asarray(b, dtype=np.float64)
    return np.where(b > 0, a / np.where(b > 0, b, 1), np.nan)


def _f1(p, r):
    return np.where((p + r) > 0, 2 * p * r / np.where((p + r) > 0, p + r, 1), np.where(np.isnan(p) | np.isnan(r), np.nan, 0.0))


def metrics(c):
    """c: mapping key -> number or array. Missing keys count as 0."""
    g = lambda k: c.get(k, 0)
    m = {}
    is_char = _has(c, "tp_det") or _has(c, "n_pred:hanja") or _has(c, "ins") or _has(c, "del")
    if is_char:
        m["det_precision"] = _div(g("tp_det"), g("n_pred"))
        m["det_recall"] = _div(g("tp_det"), g("n_gt"))
        m["det_f1"] = _f1(m["det_precision"], m["det_recall"])
        m["e2e_precision"] = _div(g("tp_e2e"), g("n_pred"))
        m["e2e_recall"] = _div(g("tp_e2e"), g("n_gt"))
        m["e2e_f1"] = _f1(m["e2e_precision"], m["e2e_recall"])
        m["rec_acc_matched"] = _div(g("tp_e2e"), g("tp_det"))
        m["cer_aligned"] = _div(np.asarray(g("sub")) + g("del") + g("ins"), g("n_gt"))
        m["order_agreement"] = _div(g("order_lis"), g("order_n"))
        for s in SCRIPTS:
            m["det_recall:" + s] = _div(g("det:" + s), g("n_gt:" + s))
            m["e2e_recall:" + s] = _div(g("e2e:" + s), g("n_gt:" + s))
            m["rec_acc_matched:" + s] = _div(g("e2e:" + s), g("det:" + s))
            m["e2e_precision:" + s] = _div(g("e2e_pred:" + s), g("n_pred:" + s))
    m["bag_precision"] = _div(g("bag_tp"), g("bag_n_pred"))
    m["bag_recall"] = _div(g("bag_tp"), g("bag_n_gt"))
    m["bag_f1"] = _f1(m["bag_precision"], m["bag_recall"])
    m["cer_seq"] = _div(g("seq_edit"), g("seq_n_gt"))
    for s in SCRIPTS:
        m["bag_recall:" + s] = _div(g("bag_tp:" + s), g("bag_n_gt:" + s))
        m["bag_precision:" + s] = _div(g("bag_tp_pred:" + s), g("bag_n_pred:" + s))
    for name in VARIANTS:
        if is_char:
            tpv = np.asarray(g("tp_e2e")) + g("subv@" + name)
            pv, rv = _div(tpv, g("n_pred")), _div(tpv, g("n_gt"))
            m["e2e_precision@" + name], m["e2e_recall@" + name], m["e2e_f1@" + name] = pv, rv, _f1(pv, rv)
            m["cer_aligned@" + name] = _div(np.asarray(g("sub")) - g("subv@" + name) + g("del") + g("ins"), g("n_gt"))
            for s in SCRIPTS:
                m["e2e_recall@%s:%s" % (name, s)] = _div(np.asarray(g("e2e:" + s)) + g("subv@%s:%s" % (name, s)), g("n_gt:" + s))
        bt = np.asarray(g("bag_tp")) + g("bag_tpv@" + name)
        bp, br = _div(bt, g("bag_n_pred")), _div(bt, g("bag_n_gt"))
        m["bag_precision@" + name], m["bag_recall@" + name], m["bag_f1@" + name] = bp, br, _f1(bp, br)
        for s in SCRIPTS:
            m["bag_recall@%s:%s" % (name, s)] = _div(np.asarray(g("bag_tp:" + s)) + g("bag_tpv@%s:%s" % (name, s)), g("bag_n_gt:" + s))
    if _has(c, "bag_n_gt_invocab"):
        m["vocab_coverage"] = _div(g("bag_n_gt_invocab"), g("bag_n_gt"))
        m["bag_recall_invocab"] = _div(g("bag_tp_invocab"), g("bag_n_gt_invocab"))
        for s in SCRIPTS:
            m["vocab_coverage:" + s] = _div(g("bag_n_gt_invocab:" + s), g("bag_n_gt:" + s))
    if _has(c, "cover_n"):
        m["char_coverage"] = _div(g("cover_hit"), g("cover_n"))
    if _has(c, "lbag_n_gt"):
        m["lbag_precision"] = _div(g("lbag_tp"), g("lbag_n_pred"))
        m["lbag_recall"] = _div(g("lbag_tp"), g("lbag_n_gt"))
        m["lbag_f1"] = _f1(m["lbag_precision"], m["lbag_recall"])
        for s in SCRIPTS:
            m["lbag_recall:" + s] = _div(g("lbag_tp:" + s), g("lbag_n_gt:" + s))
            m["lbag_precision:" + s] = _div(g("lbag_tp_pred:" + s), g("lbag_n_pred:" + s))
    return m


def _has(c, k):
    return k in c


def _scalar(m):
    return {k: (None if (v is None or np.isnan(float(v))) else float(v)) for k, v in m.items()}


def sum_counts(pages):
    tot = collections.Counter()
    for c in pages:
        tot.update(c)
    return tot


def aggregate(page_counts, keys):
    """page_counts: {page key: Counter}. Returns micro, macro-page, per-volume and volume-balanced macro."""
    vols = sorted(set(volume_of(k) for k in keys))
    micro = _scalar(metrics(sum_counts(page_counts[k] for k in keys)))
    per_page = {k: _scalar(metrics(page_counts[k])) for k in keys}
    per_vol = {v: _scalar(metrics(sum_counts(page_counts[k] for k in keys if volume_of(k) == v))) for v in vols}

    def mean_of(rows, name):
        vals = [r[name] for r in rows if r.get(name) is not None]
        return float(np.mean(vals)) if vals else None

    names = list(micro.keys())
    macro_page = {n: mean_of(list(per_page.values()), n) for n in names}
    macro_vol = {n: mean_of(list(per_vol.values()), n) for n in names}
    return dict(micro=micro, macro_page=macro_page, macro_volume=macro_vol, per_volume=per_vol, per_page=per_page)


def _matrix(page_counts, keys, fields):
    return np.array([[page_counts[k].get(f, 0) for f in fields] for k in keys], dtype=np.float64)


def bootstrap(page_counts, keys, B=10000, seed=20261214, other=None):
    """Stratified (by volume) page-level bootstrap. Returns {metric: {micro: [lo, hi], macro_volume: [lo, hi]}}.
    With `other` (a second system on the same pages) the intervals are for (this - other)."""
    rng = np.random.default_rng(seed)
    fields = sorted(set(f for k in keys for f in page_counts[k]) | (set(f for k in keys for f in other[k]) if other else set()))
    M = _matrix(page_counts, keys, fields)
    M2 = _matrix(other, keys, fields) if other else None
    vols = [volume_of(k) for k in keys]
    strata = sorted(set(vols))
    tot = np.zeros((B, len(fields)))
    tot2 = np.zeros((B, len(fields)))
    per_stratum, per_stratum2 = [], []
    for s in strata:
        idx = np.array([i for i, v in enumerate(vols) if v == s])
        R = rng.integers(0, len(idx), size=(B, len(idx)))
        sums = M[idx][R].sum(axis=1)
        tot += sums
        per_stratum.append(metrics({f: sums[:, j] for j, f in enumerate(fields)}))
        if other:
            sums2 = M2[idx][R].sum(axis=1)
            tot2 += sums2
            per_stratum2.append(metrics({f: sums2[:, j] for j, f in enumerate(fields)}))
    mic = metrics({f: tot[:, j] for j, f in enumerate(fields)})
    mic2 = metrics({f: tot2[:, j] for j, f in enumerate(fields)}) if other else None

    def strata_mean(per, name):
        stack = np.stack([np.broadcast_to(np.asarray(ps[name], dtype=np.float64), (B,)) for ps in per])
        cnt = np.sum(~np.isnan(stack), axis=0)
        return np.where(cnt > 0, np.nansum(stack, axis=0) / np.where(cnt > 0, cnt, 1), np.nan)

    out = {}
    for name in mic:
        a = np.asarray(mic[name], dtype=np.float64)
        if np.all(np.isnan(a)):
            continue
        mv = strata_mean(per_stratum, name)
        if other:
            if name not in mic2:
                continue
            a = a - np.asarray(mic2[name], dtype=np.float64)
            mv = mv - strata_mean(per_stratum2, name)
        if np.all(np.isnan(a)):
            continue
        out[name] = dict(micro=[float(np.nanpercentile(a, 2.5)), float(np.nanpercentile(a, 97.5))],
                         macro_volume=[float(np.nanpercentile(mv, 2.5)), float(np.nanpercentile(mv, 97.5))])
        if other:
            out[name]["p_boot_two_sided"] = float(min(1.0, 2 * min(np.mean(a <= 0), np.mean(a >= 0))))
    return out


# ----------------------------------------------------------------------------------------------
# 6. Reports
# ----------------------------------------------------------------------------------------------

def fmt(v, nd=4):
    return "–" if v is None else f"{v:.{nd}f}"


def fmt_ci(ci, name, which="micro", nd=4):
    if not ci or name not in ci:
        return ""
    lo, hi = ci[name][which]
    return f" [{lo:.{nd}f}, {hi:.{nd}f}]"


def report_md(res):
    a, ci, tot = res["aggregate"], res.get("ci", {}), res["totals"]
    L = [f"# {res['name']} — {res['kind']}-level evaluation", ""]
    L.append(f"- pages: {res['n_pages']} (per volume: " + ", ".join(f"{v}: {n}" for v, n in sorted(res["pages_per_volume"].items())) + ")")
    L.append(f"- reference characters: {tot.get('n_gt', 0):,} (ignored records: {tot.get('gt_ignored', 0):,}); "
             f"predicted characters: {tot.get('n_pred', tot.get('bag_n_pred', 0)):,}")
    if res["kind"] == "char":
        L.append(f"- matching: one-to-one, IoU >= {res['iou']}")
    L.append(f"- 95% intervals: stratified page-level bootstrap, B = {res.get('boot', 0):,}")
    L += ["", "## Overall", "", "| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |", "|---|---|---|---|"]
    order = ["det_precision", "det_recall", "det_f1", "e2e_precision", "e2e_recall", "e2e_f1", "rec_acc_matched",
             "cer_aligned", "bag_precision", "bag_recall", "bag_f1", "cer_seq", "order_agreement", "char_coverage",
             "vocab_coverage", "bag_recall_invocab"]
    for n in order:
        if a["micro"].get(n) is None and n not in a["micro"]:
            continue
        if n not in a["micro"]:
            continue
        L.append(f"| {n} | {fmt(a['micro'][n])}{fmt_ci(ci, n)} | {fmt(a['macro_page'][n])} | {fmt(a['macro_volume'][n])}{fmt_ci(ci, n, 'macro_volume')} |")
    if res.get("variants"):
        L += ["", "## Variant-tolerant scores (micro)", "",
              "A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other "
              "(no transitive closure). The strict row counts exact matches after NFC only.", ""]
        if res["kind"] == "char":
            L += ["| Variant table | Pairs in table | Mismatches accepted | E2E precision | E2E recall | E2E F1 [95% CI] | CER aligned [95% CI] | Chinese-character e2e recall |", "|---|---|---|---|---|---|---|---|"]
            L.append(f"| strict | – | 0 | {fmt(a['micro']['e2e_precision'])} | {fmt(a['micro']['e2e_recall'])} | {fmt(a['micro']['e2e_f1'])}{fmt_ci(ci, 'e2e_f1')} | "
                     f"{fmt(a['micro']['cer_aligned'])}{fmt_ci(ci, 'cer_aligned')} | {fmt(a['micro']['e2e_recall:hanja'])} |")
            for name, info in res["variants"].items():
                L.append(f"| {name} | {info['pairs']:,} | {tot.get('subv@' + name, 0):,} | {fmt(a['micro']['e2e_precision@' + name])} | {fmt(a['micro']['e2e_recall@' + name])} | "
                         f"{fmt(a['micro']['e2e_f1@' + name])}{fmt_ci(ci, 'e2e_f1@' + name)} | {fmt(a['micro']['cer_aligned@' + name])}{fmt_ci(ci, 'cer_aligned@' + name)} | "
                         f"{fmt(a['micro']['e2e_recall@%s:hanja' % name])} |")
        else:
            L += ["| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |", "|---|---|---|---|---|---|---|"]
            L.append(f"| strict | – | 0 | {fmt(a['micro']['bag_precision'])} | {fmt(a['micro']['bag_recall'])} | {fmt(a['micro']['bag_f1'])}{fmt_ci(ci, 'bag_f1')} | {fmt(a['micro']['bag_recall:hanja'])} |")
            for name, info in res["variants"].items():
                L.append(f"| {name} | {info['pairs']:,} | {tot.get('bag_tpv@' + name, 0):,} | {fmt(a['micro']['bag_precision@' + name])} | {fmt(a['micro']['bag_recall@' + name])} | "
                         f"{fmt(a['micro']['bag_f1@' + name])}{fmt_ci(ci, 'bag_f1@' + name)} | {fmt(a['micro']['bag_recall@%s:hanja' % name])} |")
    L += ["", "## By script of the reference character (micro)", ""]
    if res["kind"] == "char":
        L += ["| Script | N ref | Detection recall | End-to-end recall [95% CI] | Recognition acc. on matched | Bag recall |", "|---|---|---|---|---|---|"]
        for s in SCRIPTS:
            n = tot.get("n_gt:" + s, 0)
            if n == 0:
                continue
            L.append(f"| {SCRIPT_LABEL[s]} | {n:,} | {fmt(a['micro']['det_recall:' + s])} | {fmt(a['micro']['e2e_recall:' + s])}{fmt_ci(ci, 'e2e_recall:' + s)} | "
                     f"{fmt(a['micro']['rec_acc_matched:' + s])} | {fmt(a['micro']['bag_recall:' + s])} |")
        L += ["", "## By script of the predicted character (micro)", "", "| Script | N pred | End-to-end precision | Unmatched predictions (insertions) |", "|---|---|---|---|"]
        for s in SCRIPTS:
            n = tot.get("n_pred:" + s, 0)
            if n == 0:
                continue
            L.append(f"| {SCRIPT_LABEL[s]} | {n:,} | {fmt(a['micro']['e2e_precision:' + s])} | {tot.get('ins:' + s, 0):,} |")
        L += ["", "## Error budget (micro)", "", "| | Count | Share of reference |", "|---|---|---|"]
        for k, lab in (("tp_e2e", "Correct (box and label)"), ("sub", "Substitution (box matched, label wrong)"),
                       ("del", "Deletion (reference character not detected)"), ("ins", "Insertion (prediction without reference)")):
            L.append(f"| {lab} | {tot.get(k, 0):,} | {fmt(tot.get(k, 0) / max(1, tot.get('n_gt', 0)))} |")
        routes = sorted(k for k in tot if k.startswith("route:"))
        if routes:
            L += ["", "## Routing of matched characters (reference script > recognizer branch)", "", "| Reference script > branch | Matched | Correct | Accuracy |", "|---|---|---|---|"]
            for k in routes:
                ok = tot.get("route_ok:" + k[len("route:"):], 0)
                L.append(f"| {k[len('route:'):]} | {tot[k]:,} | {ok:,} | {fmt(ok / tot[k])} |")
    else:
        L += ["| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |", "|---|---|---|---|---|"]
        for s in SCRIPTS:
            n = tot.get("n_gt:" + s, 0)
            if n == 0:
                continue
            cov = (tot.get("cover_hit:" + s, 0) / tot["cover_n:" + s]) if tot.get("cover_n:" + s) else None
            L.append(f"| {SCRIPT_LABEL[s]} | {n:,} | {fmt(a['micro']['bag_recall:' + s])}{fmt_ci(ci, 'bag_recall:' + s)} | "
                     f"{fmt(a['micro'].get('vocab_coverage:' + s))} | {fmt(cov)} |")
    L += ["", "## Per volume (micro inside the volume)", ""]
    heads = ["e2e_f1", "cer_aligned", "bag_f1", "cer_seq"] if res["kind"] == "char" else ["bag_f1", "bag_recall", "cer_seq"]
    L += ["| Volume | Pages | " + " | ".join(heads) + " |", "|---|---|" + "---|" * len(heads)]
    for v, row in sorted(a["per_volume"].items()):
        L.append(f"| {v} | {res['pages_per_volume'][v]} | " + " | ".join(fmt(row.get(h)) for h in heads) + " |")
    return "\n".join(L) + "\n"


def run_eval(kind, args):
    gt_files = find_json(args.gt)
    pr_files = find_json(args.pred)
    keys = sorted(set(gt_files) & set(pr_files))
    if args.pages:
        want = set(page_key(ln.strip()) for ln in open(args.pages, encoding="utf-8") if ln.strip())
        keys = [k for k in keys if k in want]
    missing = sorted(set(gt_files) - set(pr_files))
    if not keys:
        sys.exit("no page is present in both the ground truth and the prediction folder")
    vocab = None
    if kind == "text" and args.vocab:
        vocab = set(norm_text(ln.rstrip("\n")) for ln in open(args.vocab, encoding="utf-8"))
        vocab.discard("")
    ignore = tuple(args.ignore.split(",")) if args.ignore is not None else DEFAULT_IGNORE
    variants_info = {}
    for spec in (args.variants or []):
        name, n = load_variants(spec)
        variants_info[name] = dict(path=spec.split("=", 1)[1], pairs=n)
    page_counts = {}
    for k in keys:
        gt, _info, _qa = load_gt(gt_files[k], ignore)
        if kind == "char":
            page_counts[k] = eval_char_page(gt, load_pred_char(pr_files[k]), args.iou)
        else:
            toks, boxes = load_pred_text(pr_files[k])
            page_counts[k] = eval_text_page(gt, toks, boxes, vocab, regions=load_pred_regions(pr_files[k]))
    tot = sum_counts(page_counts.values())
    res = dict(name=args.name or os.path.basename(os.path.normpath(args.pred)), kind=kind, iou=getattr(args, "iou", None),
               gt_dir=args.gt, pred_dir=args.pred, n_pages=len(keys),
               pages_per_volume=dict(collections.Counter(volume_of(k) for k in keys)),
               gt_pages_without_prediction=missing, totals=dict(tot), boot=args.boot, variants=variants_info,
               aggregate=aggregate(page_counts, keys), page_counts={k: dict(v) for k, v in page_counts.items()})
    if args.boot:
        res["ci"] = bootstrap(page_counts, keys, B=args.boot, seed=args.seed)
    md = report_md(res)
    if args.out_json:
        json.dump(res, open(args.out_json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if args.out_md:
        open(args.out_md, "w", encoding="utf-8").write(md)
    print(md)
    if missing:
        print(f"note: {len(missing)} ground-truth page(s) have no prediction and were not scored: {missing[:5]}", file=sys.stderr)


def _page_values(page_counts, keys, name):
    """Value of one measure on every page; NaN only where the measure is undefined on the page.
    A value of exactly 0 is a value: a page on which a system reads no character of a script stays in the test."""
    out = []
    for k in keys:
        v = _scalar(metrics(page_counts[k])).get(name)
        out.append(np.nan if v is None else v)
    return np.array(out, dtype=np.float64)


def run_compare(args):
    A = json.load(open(args.a, encoding="utf-8"))
    Bq = json.load(open(args.b, encoding="utf-8"))
    keys = sorted(set(A["page_counts"]) & set(Bq["page_counts"]))
    for name in set(A.get("variants", {})) & set(Bq.get("variants", {})):
        VARIANTS.setdefault(name, {})
    pa = {k: collections.Counter(A["page_counts"][k]) for k in keys}
    pb = {k: collections.Counter(Bq["page_counts"][k]) for k in keys}
    names = args.metrics.split(",")
    ci = bootstrap(pa, keys, B=args.boot, seed=args.seed, other=pb)
    ma, mb = _scalar(metrics(sum_counts(pa.values()))), _scalar(metrics(sum_counts(pb.values())))
    L = [f"# Paired comparison: {A['name']} (A) vs {Bq['name']} (B)", "", f"- pages scored by both: {len(keys)}",
         f"- paired stratified bootstrap of the micro difference, B = {args.boot:,}; Wilcoxon signed-rank over pages", "",
         "| Metric | A | B | A − B [95% CI] | bootstrap p | Wilcoxon p | pages A>B / A<B |", "|---|---|---|---|---|---|---|"]
    out = {}
    for n in names:
        if n not in ma or n not in mb or ma[n] is None or mb[n] is None:
            continue
        va, vb = _page_values(pa, keys, n), _page_values(pb, keys, n)
        ok = ~(np.isnan(va) | np.isnan(vb))
        d = va[ok] - vb[ok]
        wp = None
        if _wilcoxon is not None and np.any(d != 0):
            try:
                wp = float(_wilcoxon(va[ok], vb[ok]).pvalue)
            except ValueError:
                wp = None
        lo, hi = ci.get(n, {}).get("micro", [None, None])
        pb_ = ci.get(n, {}).get("p_boot_two_sided")
        out[n] = dict(a=ma[n], b=mb[n], diff=ma[n] - mb[n], ci=[lo, hi], p_boot=pb_, p_wilcoxon=wp,
                      pages_a_better=int(np.sum(d > 0)), pages_b_better=int(np.sum(d < 0)))
        L.append(f"| {n} | {fmt(ma[n])} | {fmt(mb[n])} | {ma[n] - mb[n]:+.4f} [{fmt(lo)}, {fmt(hi)}] | {fmt(pb_)} | {fmt(wp)} | {int(np.sum(d > 0))} / {int(np.sum(d < 0))} |")
    md = "\n".join(L) + "\n"
    if args.out_json:
        json.dump(dict(a=A["name"], b=Bq["name"], n_pages=len(keys), metrics=out), open(args.out_json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if args.out_md:
        open(args.out_md, "w", encoding="utf-8").write(md)
    print(md)


def run_qa(args):
    files = find_json(args.gt)
    ignore = tuple(args.ignore.split(",")) if args.ignore is not None else DEFAULT_IGNORE
    L = ["# Ground-truth quality report", "", f"- folder: {args.gt}", f"- pages: {len(files)}", "",
         "Label provenance is read from the `code` field of the labeling tool: *box added* = no code (box drawn by the annotator); "
         "*label typed* = code is the hexadecimal form of the comment; *label changed* = code still holds an earlier value; "
         "*box adjusted* = non-integer coordinates. These are proxies of human edits, not an audit trail.", "",
         "| Page | Vol. | Records | Ignored | Chinese | Hangul | Archaic Hangul | Other | Box added | Label typed | Label changed | Box adjusted | >1 grapheme | Index is 1..N | Overlapping pairs (IoU>0.8) | Box <10 px | Out of image |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    tot = collections.Counter()
    rows = []
    for k in sorted(files):
        recs, info, qa = load_gt(files[k], ignore)
        sc = collections.Counter(r["script"] for r in recs if not r["ignore"])
        n = len(recs)
        idx_ok = sorted(r["order"] for r in recs) == list(range(1, n + 1))
        boxes = np.array([r["box"] for r in recs], dtype=np.float64).reshape(-1, 4)
        dup = 0
        if n > 1:
            iou = iou_matrix(boxes, boxes)
            dup = int((np.triu(iou, 1) > 0.8).sum())
        small = int(np.sum((boxes[:, 2] - boxes[:, 0] < 10) | (boxes[:, 3] - boxes[:, 1] < 10))) if n else 0
        W, H = info.get("width"), info.get("height")
        oob = int(np.sum((boxes[:, 0] < -1) | (boxes[:, 1] < -1) | (boxes[:, 2] > W + 1) | (boxes[:, 3] > H + 1))) if (n and W and H) else 0
        ign = sum(1 for r in recs if r["ignore"])
        row = dict(page=k, volume=volume_of(k), records=n, ignored=ign, **{s: sc.get(s, 0) for s in SCRIPTS},
                   box_added=qa["code_missing"], label_typed=qa["code_is_hex"], label_changed=qa["code_differs"],
                   box_adjusted=qa["box_is_float"], multi_grapheme=qa["multi_grapheme"], index_ok=idx_ok,
                   overlapping=dup, small=small, out_of_image=oob)
        rows.append(row)
        tot.update({kk: vv for kk, vv in row.items() if isinstance(vv, (int, np.integer)) and not isinstance(vv, bool)})
        L.append(f"| {k} | {row['volume']} | {n} | {ign} | {row['hanja']} | {row['hangul']} | {row['old_hangul']} | {row['other']} | "
                 f"{row['box_added']} | {row['label_typed']} | {row['label_changed']} | {row['box_adjusted']} | {row['multi_grapheme']} | "
                 f"{'yes' if idx_ok else 'NO'} | {dup} | {small} | {oob} |")
    L.append(f"| **total** | | {tot['records']} | {tot['ignored']} | {tot['hanja']} | {tot['hangul']} | {tot['old_hangul']} | {tot['other']} | "
             f"{tot['box_added']} | {tot['label_typed']} | {tot['label_changed']} | {tot['box_adjusted']} | {tot['multi_grapheme']} | | "
             f"{tot['overlapping']} | {tot['small']} | {tot['out_of_image']} |")
    md = "\n".join(L) + "\n"
    if args.out_json:
        json.dump(dict(pages=rows, totals=dict(tot)), open(args.out_json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if args.out_md:
        open(args.out_md, "w", encoding="utf-8").write(md)
    print(md)


# ----------------------------------------------------------------------------------------------
# 7. Self-test
# ----------------------------------------------------------------------------------------------

def selftest():
    ok = True

    def check(name, got, want):
        nonlocal ok
        good = (abs(got - want) < 1e-9) if isinstance(want, float) else (got == want)
        ok &= bool(good)
        print(("ok   " if good else "FAIL ") + name, "" if good else f"got {got!r}, want {want!r}")

    # --- Unicode ---
    ha = "ᄒᆞᆫ"                            # archaic block: ᄒ + ㆍ + ᆫ
    check("graphemes: archaic block is one unit", graphemes_fallback(ha), [ha])
    check("graphemes: NFC composes modern jamo", tokens_of("각"), ["각"])
    check("graphemes: precomposed + archaic final", graphemes_fallback(norm_text("가ᇫ")), ["가ᇫ"])
    check("graphemes: mixed string", graphemes_fallback("賈" + ha + "가〮나"), ["賈", ha, "가〮", "나"])
    unified = chr(int(unicodedata.decomposition("櫓"), 16))      # canonical mapping of U+F931
    check("NFC: compatibility ideograph equals unified", (norm_text("櫓") == unified, unified != "櫓"), (True, True))
    check("script: hanja", script_of("賈"), "hanja")
    check("script: extension B", script_of("\U00024225"), "hanja")
    check("script: hangul", script_of("쟈"), "hangul")
    check("script: archaic", script_of(ha), "old_hangul")
    check("script: precomposed+archaic final", script_of("가ᇫ"), "old_hangul")
    check("script: digit", script_of("3"), "other")
    check("decode_code hex", decode_code("8cc8"), "賈")
    check("decode_code sequence", decode_code("U+1112U+119EU+11AB"), ha)
    check("decode_code literal", decode_code("雨"), None)
    if _regex is not None:
        samples = ["賈雨村" + ha + "쟈ᄀᆞᆯ가〮", "가ᇫ가", "ㅣ3!", "ꥠᅡퟋ"]
        check("graphemes: fallback agrees with regex \\X", all(graphemes_fallback(norm_text(s)) == _regex.findall(r"\X", norm_text(s)) for s in samples), True)
    else:
        print("note regex module not installed: fallback segmentation was not cross-checked")
    # --- distance ---
    check("levenshtein kitten/sitting", levenshtein(list("kitten"), list("sitting")), 3)
    check("levenshtein empty", levenshtein([], list("abc")), 3)
    check("levenshtein equal", levenshtein(list("abc"), list("abc")), 0)
    check("levenshtein transposed blocks", levenshtein(list("abcdef"), list("defabc")), 6)
    check("lis", lis_length([1, 3, 2, 4, 6, 5]), 4)
    # --- matching ---
    G = [[0, 0, 10, 10], [20, 0, 30, 10], [40, 0, 50, 10]]
    P = [[1, 0, 11, 10], [20, 0, 30, 10], [100, 100, 110, 110], [40, 0, 44, 10]]
    pairs = sorted((i, j) for i, j, _ in match_boxes(G, P, 0.5))
    check("match: IoU threshold", pairs, [(0, 0), (1, 1)])
    # one prediction overlapping two references can be matched only once
    pairs = match_boxes([[0, 0, 10, 10], [4, 0, 14, 10]], [[2, 0, 12, 10]], 0.5)
    check("match: one-to-one", len(pairs), 1)
    # --- page counts: 3 reference characters, 4 predictions ---
    gt = [dict(text="賈", box=G[0], order=1, script="hanja", ignore=False),
          dict(text="쟈", box=G[1], order=2, script="hangul", ignore=False),
          dict(text=ha, box=G[2], order=3, script="old_hangul", ignore=False)]
    pr = [dict(text="賈", box=P[0], order=1, script="hanja", branch="kuk"),
          dict(text="자", box=P[1], order=2, script="hangul", branch="old"),
          dict(text="三", box=P[2], order=3, script="hanja", branch="kuk"),
          dict(text=ha, box=P[3], order=4, script="old_hangul", branch="old")]
    c = eval_char_page(gt, pr, 0.5)
    m = _scalar(metrics(c))
    check("page: tp_det", c["tp_det"], 2)
    check("page: tp_e2e", c["tp_e2e"], 1)
    check("page: sub/del/ins", (c["sub"], c["del"], c["ins"]), (1, 1, 2))
    check("page: det precision", m["det_precision"], 2 / 4)
    check("page: det recall", m["det_recall"], 2 / 3)
    check("page: e2e f1", m["e2e_f1"], 2 * (1 / 4) * (1 / 3) / (1 / 4 + 1 / 3))
    check("page: cer_aligned", m["cer_aligned"], 4 / 3)
    check("page: bag tp (position-free)", c["bag_tp"], 2)
    check("page: bag recall", m["bag_recall"], 2 / 3)
    check("page: seq edit", c["seq_edit"], 2)
    check("page: recall hanja", m["e2e_recall:hanja"], 1.0)
    check("page: recall hangul", m["e2e_recall:hangul"], 0.0)
    check("page: routing key", c["route:hangul>old"], 1)
    # ignored reference record: the prediction on it is not an insertion
    gt2 = gt + [dict(text="", box=[100, 100, 110, 110], order=4, script="other", ignore=True)]
    c2 = eval_char_page(gt2, pr, 0.5)
    check("ignore: prediction on a don't-care record is dropped", (c2["ins"], c2["n_pred"], c2["pred_ignored"]), (1, 3, 1))
    # text-level
    c3 = eval_text_page(gt, tokens_of("賈자" + ha), [[0, 0, 35, 10]], vocab={"賈", "쟈"})
    m3 = _scalar(metrics(c3))
    check("text: bag recall", m3["bag_recall"], 2 / 3)
    check("text: seq cer", m3["cer_seq"], 1 / 3)
    check("text: vocabulary coverage", m3["vocab_coverage"], 2 / 3)
    check("text: in-vocabulary recall", m3["bag_recall_invocab"], 1 / 2)
    check("text: character coverage", m3["char_coverage"], 2 / 3)
    # aggregation and bootstrap on two volumes
    pc = {"K_001_x_0001": c, "K_001_x_0002": c, "K_002_x_0001": c2}
    ag = aggregate(pc, sorted(pc))
    check("aggregate: micro e2e recall", ag["micro"]["e2e_recall"], 3 / 9)
    ci = bootstrap(pc, sorted(pc), B=200, seed=1)
    check("bootstrap: interval contains the point estimate", ci["e2e_recall"]["micro"][0] <= 3 / 9 <= ci["e2e_recall"]["micro"][1], True)
    cid = bootstrap(pc, sorted(pc), B=200, seed=1, other=pc)
    check("bootstrap: a system against itself differs by 0", cid["e2e_recall"]["micro"], [0.0, 0.0])
    # variant-tolerant scoring: 來/来 listed as variants; 賈/買 are not
    VARIANTS["t"] = {"來": {"来"}, "来": {"來"}}
    gv = [dict(text="來", box=G[0], order=1, script="hanja", ignore=False), dict(text="賈", box=G[1], order=2, script="hanja", ignore=False)]
    pv = [dict(text="来", box=G[0], order=1, script="hanja", branch="kuk"), dict(text="買", box=G[1], order=2, script="hanja", branch="kuk")]
    cv = eval_char_page(gv, pv, 0.5)
    mv = _scalar(metrics(cv))
    check("variants: strict recall", mv["e2e_recall"], 0.0)
    check("variants: tolerant recall", mv["e2e_recall@t"], 0.5)
    check("variants: tolerant aligned CER", mv["cer_aligned@t"], 0.5)
    check("variants: tolerant bag recall", mv["bag_recall@t"], 0.5)
    check("variants: matching is one-to-one", len(_max_matching(["來", "來"], ["来"], lambda a, b: b in VARIANTS["t"].get(a, ()))), 1)
    VARIANTS.clear()
    # paired comparison: a page value of 0 is kept, an undefined page value is missing
    check("compare: a page value of 0 is kept", float(_page_values({"p": cv}, ["p"], "e2e_recall")[0]), 0.0)
    check("compare: an undefined page value is missing",
          bool(np.isnan(_page_values({"p": collections.Counter()}, ["p"], "e2e_recall")[0])), True)
    print("SELFTEST", "PASSED" if ok else "FAILED")
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    def common(p, pred=True):
        p.add_argument("--gt", required=True, help="folder with ground-truth JSON files (searched recursively)")
        if pred:
            p.add_argument("--pred", required=True, help="folder with the system output, one JSON per page")
            p.add_argument("--name", default=None, help="system name used in the report")
            p.add_argument("--pages", default=None, help="optional text file restricting the evaluation to the listed pages")
            p.add_argument("--boot", type=int, default=10000, help="bootstrap replicates (0 = no intervals)")
            p.add_argument("--variants", action="append", default=[], metavar="NAME=TSV",
                           help="variant-pair table (see build_variant_table.py); may be given several times")
            p.add_argument("--seed", type=int, default=20261214)
        p.add_argument("--ignore", default=None, help="comma-separated transcriptions treated as don't-care (default: empty and illegibility marks)")
        p.add_argument("--out-json", default=None)
        p.add_argument("--out-md", default=None)

    p = sub.add_parser("qa", help="quality report of the ground truth")
    common(p, pred=False)
    p = sub.add_parser("char", help="score a character-level system")
    common(p)
    p.add_argument("--iou", type=float, default=0.5)
    p = sub.add_parser("text", help="score a line-level or text-only system")
    common(p)
    p.add_argument("--vocab", default=None, help="output inventory of the system, one character per line")
    p = sub.add_parser("compare", help="paired comparison of two result files")
    p.add_argument("--a", required=True)
    p.add_argument("--b", required=True)
    p.add_argument("--metrics", default="bag_f1,bag_recall,cer_seq,e2e_f1,cer_aligned")
    p.add_argument("--boot", type=int, default=10000)
    p.add_argument("--seed", type=int, default=20261214)
    p.add_argument("--out-json", default=None)
    p.add_argument("--out-md", default=None)
    sub.add_parser("selftest", help="unit tests of the metric code")
    args = ap.parse_args()
    if args.cmd == "selftest":
        sys.exit(selftest())
    if args.cmd == "qa":
        run_qa(args)
    elif args.cmd == "compare":
        run_compare(args)
    else:
        run_eval(args.cmd, args)


if __name__ == "__main__":
    main()
