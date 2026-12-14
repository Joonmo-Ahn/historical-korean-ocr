# PaddleOCR-VL 1.5 (w1120) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 5,954 (ignored records: 11); predicted characters: 67,233
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.0406 [0.0303, 0.0590] | 0.2097 | 0.1400 [0.1303, 0.2086] |
| bag_recall | 0.4582 [0.4446, 0.4700] | 0.4575 | 0.4694 [0.4595, 0.4789] |
| bag_f1 | 0.0745 [0.0569, 0.1044] | 0.2156 | 0.1677 [0.1555, 0.2221] |
| cer_seq | 10.9819 [7.4137, 14.8404] | 10.7152 | 9.0658 [7.4681, 10.7232] |
| char_coverage | 0.9451 [0.9248, 0.9628] | 0.9447 | 0.9473 [0.9308, 0.9629] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.0406 | 0.4582 | 0.0745 [0.0569, 0.1044] | 0.7966 |
| unihan | 9,144 | 59 | 0.0415 | 0.4681 | 0.0762 [0.0582, 0.1068] | 0.8164 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.7966 [0.7632, 0.8256] | – | 0.9020 |
| Hangul syllables (precomposed) | 2,269 | 0.1560 [0.1338, 0.1791] | – | 0.9890 |
| Archaic Hangul (conjoining jamo) | 705 | 0.0000 [0.0000, 0.0000] | – | 0.9858 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.0556 | 0.4308 | 14.2320 |
| 002 | 3 | 0.0543 | 0.4589 | 15.5789 |
| 003 | 3 | 0.0581 | 0.4513 | 14.2225 |
| 004 | 1 | 0.1302 | 0.4708 | 5.8677 |
| 005 | 3 | 0.1981 | 0.5311 | 3.9354 |
| 006 | 3 | 0.5100 | 0.4734 | 0.5585 |
