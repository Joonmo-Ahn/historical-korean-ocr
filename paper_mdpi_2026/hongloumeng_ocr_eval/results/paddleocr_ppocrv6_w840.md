# PaddleOCR ppocrv6 (w840) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 6,904
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.3844 [0.3727, 0.3966] | 0.3874 | 0.3806 [0.3689, 0.3943] |
| bag_recall | 0.2278 [0.2235, 0.2321] | 0.2273 | 0.2318 [0.2275, 0.2357] |
| bag_f1 | 0.2861 [0.2807, 0.2913] | 0.2859 | 0.2879 [0.2832, 0.2929] |
| cer_seq | 0.9644 [0.9618, 0.9668] | 0.9645 | 0.9630 [0.9610, 0.9649] |
| char_coverage | 0.9990 [0.9990, 0.9990] | 0.9990 | 0.9980 [0.9980, 0.9981] |
| vocab_coverage | 0.2547 [0.2515, 0.2578] | 0.2543 | 0.2560 [0.2531, 0.2589] |
| bag_recall_invocab | 0.8945 [0.8854, 0.9038] | 0.8933 | 0.9051 [0.8963, 0.9141] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.3844 | 0.2278 | 0.2861 [0.2807, 0.2913] | 0.8906 |
| unihan | 9,144 | 100 | 0.3989 | 0.2364 | 0.2968 [0.2918, 0.3018] | 0.9242 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.8906 [0.8810, 0.9002] | 0.9956 | 0.9966 |
| Hangul syllables (precomposed) | 6,794 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9997 |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2795 | 0.2185 | 0.9664 |
| 002 | 3 | 0.3017 | 0.2432 | 0.9670 |
| 003 | 3 | 0.2829 | 0.2293 | 0.9599 |
| 004 | 1 | 0.2830 | 0.2348 | 0.9589 |
| 005 | 3 | 0.2882 | 0.2354 | 0.9649 |
| 006 | 3 | 0.2920 | 0.2293 | 0.9607 |
