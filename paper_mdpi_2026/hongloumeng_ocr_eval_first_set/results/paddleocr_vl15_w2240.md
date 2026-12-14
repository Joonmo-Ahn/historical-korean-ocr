# PaddleOCR-VL 1.5 (w2240) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 29,954
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.0262 [0.0142, 0.0675] | 0.1934 | 0.0262 [0.0142, 0.0675] |
| bag_recall | 0.1595 [0.1170, 0.2006] | 0.1610 | 0.1595 [0.1170, 0.2006] |
| bag_f1 | 0.0450 [0.0261, 0.0934] | 0.1049 | 0.0450 [0.0261, 0.0934] |
| cer_seq | 6.2708 [2.4940, 11.7476] | 6.1483 | 6.2708 [2.4940, 11.7476] |
| char_coverage | 0.8867 [0.7906, 0.9679] | 0.8877 | 0.8867 [0.7906, 0.9679] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.0262 | 0.1595 | 0.0450 [0.0261, 0.0934] | 0.6218 |
| unihan | 9,144 | 12 | 0.0266 | 0.1620 | 0.0457 [0.0264, 0.0949] | 0.6315 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.6218 [0.4578, 0.7815] | – | 0.7760 |
| Hangul syllables (precomposed) | 2,908 | 0.0062 [0.0000, 0.0140] | – | 0.9213 |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | – | 0.9329 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.0450 | 0.1595 | 6.2708 |
