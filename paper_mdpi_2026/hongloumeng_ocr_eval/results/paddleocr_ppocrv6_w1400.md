# PaddleOCR ppocrv6 (w1400) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 6,319
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.4365 [0.4225, 0.4508] | 0.4384 | 0.4410 [0.4324, 0.4514] |
| bag_recall | 0.2367 [0.2299, 0.2429] | 0.2364 | 0.2407 [0.2368, 0.2442] |
| bag_f1 | 0.3070 [0.2985, 0.3147] | 0.3068 | 0.3114 [0.3069, 0.3156] |
| cer_seq | 0.9627 [0.9595, 0.9656] | 0.9626 | 0.9612 [0.9591, 0.9631] |
| char_coverage | 0.9957 [0.9924, 0.9974] | 0.9957 | 0.9912 [0.9899, 0.9919] |
| vocab_coverage | 0.2547 [0.2515, 0.2578] | 0.2543 | 0.2560 [0.2531, 0.2589] |
| bag_recall_invocab | 0.9296 [0.9055, 0.9495] | 0.9291 | 0.9399 [0.9291, 0.9497] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.4365 | 0.2367 | 0.3070 [0.2985, 0.3147] | 0.9255 |
| unihan | 9,144 | 62 | 0.4463 | 0.2420 | 0.3139 [0.3061, 0.3207] | 0.9463 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.9255 [0.9015, 0.9454] | 0.9956 | 0.9966 |
| Hangul syllables (precomposed) | 6,794 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9951 |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9963 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2921 | 0.2248 | 0.9648 |
| 002 | 3 | 0.3293 | 0.2529 | 0.9676 |
| 003 | 3 | 0.3143 | 0.2442 | 0.9574 |
| 004 | 1 | 0.2996 | 0.2348 | 0.9569 |
| 005 | 3 | 0.3124 | 0.2432 | 0.9610 |
| 006 | 3 | 0.3204 | 0.2442 | 0.9593 |
