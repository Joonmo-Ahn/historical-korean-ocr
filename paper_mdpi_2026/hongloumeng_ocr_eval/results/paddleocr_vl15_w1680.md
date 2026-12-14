# PaddleOCR-VL 1.5 (w1680) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 49,125
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.0342 [0.0229, 0.0574] | 0.2105 | 0.0528 [0.0388, 0.1867] |
| bag_recall | 0.1443 [0.1257, 0.1639] | 0.1449 | 0.1656 [0.1518, 0.1805] |
| bag_f1 | 0.0553 [0.0394, 0.0825] | 0.1060 | 0.0740 [0.0605, 0.1199] |
| cer_seq | 4.4592 [2.8129, 6.3750] | 4.4235 | 4.2405 [2.8815, 5.7326] |
| char_coverage | 0.8444 [0.7961, 0.8893] | 0.8467 | 0.8513 [0.8173, 0.8837] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.0342 | 0.1443 | 0.0553 [0.0394, 0.0825] | 0.5272 |
| unihan | 9,144 | 44 | 0.0351 | 0.1481 | 0.0568 [0.0405, 0.0846] | 0.5419 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.5272 [0.4580, 0.5963] | – | 0.6933 |
| Hangul syllables (precomposed) | 6,794 | 0.0162 [0.0083, 0.0250] | – | 0.9023 |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | – | 0.8748 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.0385 | 0.1180 | 5.3762 |
| 002 | 3 | 0.0802 | 0.1850 | 3.8234 |
| 003 | 3 | 0.0197 | 0.0368 | 3.3185 |
| 004 | 1 | 0.0736 | 0.2505 | 5.6008 |
| 005 | 3 | 0.0616 | 0.2061 | 5.7659 |
| 006 | 3 | 0.1702 | 0.1974 | 1.5583 |
