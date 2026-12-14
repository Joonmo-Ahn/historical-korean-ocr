#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the variant-character tables used by `evaluate_hongloumeng.py --variants`.

A table is a TSV with one unordered pair of characters per line:  a <TAB> b <TAB> relation(s)
Two characters are in the table only when the source lists one DIRECTLY as a variant of the other;
no transitive closure is taken, so that e.g. 乾 and 幹 (both linked to 干) do not become equal.

  unihan : Unicode Han Database, Unihan_Variants.txt
           fields kSemanticVariant, kZVariant, kSimplifiedVariant, kTraditionalVariant,
           kJapaneseOldVariant, kJapaneseNewVariant
           (kSpecializedSemanticVariant and kSpoofingVariant are NOT used: the first holds only in
           particular senses, the second lists look-alikes that are different characters).
  moe    : Dictionary of Chinese Character Variants (教育部《異體字字典》, Ministry of Education, Taiwan),
           standard form -> variant form, as distributed in the cjkvi-variants data set (twedu-variants.txt).
           This list is liberal: it records attested historical usage, including a few pairs that are
           distinct characters in modern standard usage.

usage:
  build_variant_table.py unihan <Unihan_Variants.txt> <out.tsv>
  build_variant_table.py moe    <twedu-variants.txt>  <out.tsv>
"""
import collections
import re
import sys
import unicodedata

UNIHAN_FIELDS = ("kSemanticVariant", "kZVariant", "kSimplifiedVariant", "kTraditionalVariant",
                 "kJapaneseOldVariant", "kJapaneseNewVariant")


def nfc(ch):
    return unicodedata.normalize("NFC", ch)


def from_unihan(path):
    pairs = collections.defaultdict(set)
    for ln in open(path, encoding="utf-8"):
        if ln.startswith("#") or not ln.strip():
            continue
        cp, field, val = ln.rstrip("\n").split("\t")
        if field not in UNIHAN_FIELDS:
            continue
        a = nfc(chr(int(cp[2:], 16)))
        for tok in val.split():
            m = re.match(r"U\+([0-9A-F]{4,6})", tok)
            if not m:
                continue
            b = nfc(chr(int(m.group(1), 16)))
            if a != b and len(a) == 1 and len(b) == 1:
                pairs[tuple(sorted((a, b)))].add(field)
    return pairs


def from_cjkvi(path, relation="twedu/variant"):
    pairs = collections.defaultdict(set)
    for ln in open(path, encoding="utf-8"):
        p = ln.strip().split(",")
        if len(p) < 3 or p[1] != relation:
            continue
        a, b = nfc(p[0]), nfc(p[2])
        if a != b and len(a) == 1 and len(b) == 1:
            pairs[tuple(sorted((a, b)))].add(relation)
    return pairs


def main():
    kind, src, out = sys.argv[1:4]
    pairs = from_unihan(src) if kind == "unihan" else from_cjkvi(src)
    with open(out, "w", encoding="utf-8") as f:
        f.write(f"# variant pairs ({kind}); source file: {src.split('/')[-1]}; direct relations only\n")
        for (a, b), rel in sorted(pairs.items()):
            f.write(f"{a}\t{b}\t{','.join(sorted(rel))}\n")
    print(f"{kind}: {len(pairs):,} pairs -> {out}")


if __name__ == "__main__":
    main()
