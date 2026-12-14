# PaddleOCR korean (w0) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 5,954 (ignored records: 11); predicted characters: 3,469
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.3747 [0.3560, 0.3919] | 0.3620 | 0.3867 [0.3668, 0.4054] |
| bag_recall | 0.2183 [0.1950, 0.2388] | 0.2155 | 0.2402 [0.2205, 0.2573] |
| bag_f1 | 0.2759 [0.2528, 0.2953] | 0.2671 | 0.2951 [0.2752, 0.3109] |
| cer_seq | 0.9380 [0.9327, 0.9437] | 0.9384 | 0.9313 [0.9265, 0.9364] |
| char_coverage | 0.9970 [0.9942, 0.9984] | 0.9969 | 0.9969 [0.9957, 0.9975] |
| vocab_coverage | 0.3811 [0.3733, 0.3883] | 0.3817 | 0.3689 [0.3616, 0.3757] |
| bag_recall_invocab | 0.5729 [0.5140, 0.6255] | 0.5724 | 0.6558 [0.6098, 0.6952] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.3747 | 0.2183 | 0.2759 [0.2528, 0.2953] | 0.0000 |
| unihan | 9,144 | 0 | 0.3747 | 0.2183 | 0.2759 [0.2528, 0.2953] | 0.0000 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9960 |
| Hangul syllables (precomposed) | 2,269 | 0.5729 [0.5140, 0.6255] | 1.0000 | 0.9978 |
| Archaic Hangul (conjoining jamo) | 705 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9986 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2180 | 0.1623 | 0.9428 |
| 002 | 3 | 0.3085 | 0.2644 | 0.9456 |
| 003 | 3 | 0.3079 | 0.2453 | 0.9279 |
| 004 | 1 | 0.3007 | 0.2451 | 0.8949 |
| 005 | 3 | 0.3478 | 0.2991 | 0.9366 |
| 006 | 3 | 0.2877 | 0.2247 | 0.9402 |
