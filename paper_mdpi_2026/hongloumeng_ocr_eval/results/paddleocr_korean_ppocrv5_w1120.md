# PaddleOCR korean (w1120) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 4,243
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.5397 [0.5166, 0.5618] | 0.5368 | 0.5489 [0.5276, 0.5692] |
| bag_recall | 0.1965 [0.1870, 0.2058] | 0.1954 | 0.2006 [0.1928, 0.2086] |
| bag_f1 | 0.2882 [0.2753, 0.3002] | 0.2859 | 0.2935 [0.2823, 0.3048] |
| cer_seq | 0.9360 [0.9324, 0.9396] | 0.9362 | 0.9350 [0.9318, 0.9384] |
| char_coverage | 0.9953 [0.9924, 0.9974] | 0.9953 | 0.9910 [0.9899, 0.9918] |
| vocab_coverage | 0.5831 [0.5766, 0.5899] | 0.5834 | 0.5783 [0.5712, 0.5860] |
| bag_recall_invocab | 0.3371 [0.3201, 0.3540] | 0.3357 | 0.3471 [0.3327, 0.3623] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.5397 | 0.1965 | 0.2882 [0.2753, 0.3002] | 0.0000 |
| unihan | 9,144 | 0 | 0.5397 | 0.1965 | 0.2882 [0.2753, 0.3002] | 0.0000 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9919 |
| Hangul syllables (precomposed) | 6,794 | 0.3371 [0.3201, 0.3540] | 1.0000 | 0.9966 |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9957 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2673 | 0.1807 | 0.9396 |
| 002 | 3 | 0.3508 | 0.2492 | 0.9237 |
| 003 | 3 | 0.2895 | 0.1983 | 0.9302 |
| 004 | 1 | 0.2811 | 0.1879 | 0.9374 |
| 005 | 3 | 0.2897 | 0.1957 | 0.9389 |
| 006 | 3 | 0.2829 | 0.1920 | 0.9403 |
