# Qwen3-VL-8B-Instruct p2 (w4352) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 62,236
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.0889 [0.0638, 0.1283] | 0.3195 | 0.1530 [0.1346, 0.2548] |
| bag_recall | 0.4750 [0.4222, 0.5223] | 0.4743 | 0.4612 [0.4130, 0.5106] |
| bag_f1 | 0.1498 [0.1110, 0.2056] | 0.3343 | 0.1913 [0.1650, 0.2851] |
| cer_seq | 4.9765 [3.5920, 6.4617] | 4.9470 | 6.4067 [5.0411, 7.6613] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.0889 | 0.4750 | 0.1498 [0.1110, 0.2056] | 0.8067 |
| unihan | 9,144 | 46 | 0.0897 | 0.4789 | 0.1510 [0.1120, 0.2070] | 0.8221 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.8067 [0.7193, 0.8844] | – | – |
| Hangul syllables (precomposed) | 6,794 | 0.4607 [0.4073, 0.5098] | – | – |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2520 | 0.5174 | 2.7093 |
| 002 | 3 | 0.1366 | 0.5568 | 6.6889 |
| 003 | 3 | 0.0629 | 0.3766 | 10.6609 |
| 004 | 1 | 0.0856 | 0.5127 | 10.4990 |
| 005 | 3 | 0.5479 | 0.5390 | 0.6521 |
| 006 | 3 | 0.0627 | 0.2646 | 7.2300 |
