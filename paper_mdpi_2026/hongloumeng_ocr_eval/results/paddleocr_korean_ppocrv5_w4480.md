# PaddleOCR korean (w4480) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 3,632
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.4496 [0.4251, 0.4734] | 0.4396 | 0.4533 [0.4313, 0.4710] |
| bag_recall | 0.1402 [0.1230, 0.1569] | 0.1390 | 0.1479 [0.1297, 0.1643] |
| bag_f1 | 0.2137 [0.1913, 0.2348] | 0.2089 | 0.2224 [0.1991, 0.2414] |
| cer_seq | 0.9448 [0.9401, 0.9493] | 0.9450 | 0.9435 [0.9391, 0.9479] |
| char_coverage | 0.9970 [0.9948, 0.9989] | 0.9969 | 0.9952 [0.9920, 0.9977] |
| vocab_coverage | 0.5831 [0.5766, 0.5899] | 0.5834 | 0.5783 [0.5712, 0.5860] |
| bag_recall_invocab | 0.2404 [0.2113, 0.2694] | 0.2389 | 0.2560 [0.2252, 0.2850] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.4496 | 0.1402 | 0.2137 [0.1913, 0.2348] | 0.0000 |
| unihan | 9,144 | 0 | 0.4496 | 0.1402 | 0.2137 [0.1913, 0.2348] | 0.0000 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9946 |
| Hangul syllables (precomposed) | 6,794 | 0.2404 [0.2113, 0.2694] | 1.0000 | 0.9978 |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9979 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.1817 | 0.1170 | 0.9465 |
| 002 | 3 | 0.2624 | 0.1808 | 0.9423 |
| 003 | 3 | 0.2640 | 0.1770 | 0.9341 |
| 004 | 1 | 0.2072 | 0.1409 | 0.9374 |
| 005 | 3 | 0.2482 | 0.1638 | 0.9467 |
| 006 | 3 | 0.1711 | 0.1079 | 0.9539 |
