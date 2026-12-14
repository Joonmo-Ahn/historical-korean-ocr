# PaddleOCR-VL 1.5 (w2240) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 5,954 (ignored records: 11); predicted characters: 99,658
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.0270 [0.0214, 0.0368] | 0.1471 | 0.0405 [0.0312, 0.1528] |
| bag_recall | 0.4526 [0.4376, 0.4663] | 0.4526 | 0.4636 [0.4518, 0.4750] |
| bag_f1 | 0.0510 [0.0408, 0.0680] | 0.1558 | 0.0736 [0.0581, 0.1712] |
| cer_seq | 16.4421 [12.0114, 20.9672] | 16.0237 | 14.3175 [11.3048, 17.6528] |
| char_coverage | 0.9394 [0.9183, 0.9580] | 0.9377 | 0.9440 [0.9302, 0.9567] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.0270 | 0.4526 | 0.0510 [0.0408, 0.0680] | 0.7963 |
| unihan | 9,144 | 63 | 0.0277 | 0.4632 | 0.0522 [0.0418, 0.0696] | 0.8174 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.7963 [0.7626, 0.8286] | – | 0.8916 |
| Hangul syllables (precomposed) | 2,269 | 0.1419 [0.1139, 0.1695] | – | 0.9877 |
| Archaic Hangul (conjoining jamo) | 705 | 0.0000 [0.0000, 0.0000] | – | 0.9858 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.0408 | 0.4272 | 19.7176 |
| 002 | 3 | 0.0294 | 0.4478 | 29.1511 |
| 003 | 3 | 0.0742 | 0.4488 | 10.7750 |
| 004 | 1 | 0.0751 | 0.4669 | 11.0895 |
| 005 | 3 | 0.1162 | 0.5120 | 7.3992 |
| 006 | 3 | 0.1059 | 0.4787 | 7.7726 |
