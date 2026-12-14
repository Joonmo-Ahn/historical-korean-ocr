# PaddleOCR-VL 1.5 (w1680) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 5,954 (ignored records: 11); predicted characters: 69,849
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.0393 [0.0312, 0.0523] | 0.1158 | 0.0493 [0.0412, 0.1395] |
| bag_recall | 0.4605 [0.4467, 0.4720] | 0.4597 | 0.4720 [0.4638, 0.4799] |
| bag_f1 | 0.0723 [0.0585, 0.0939] | 0.1412 | 0.0882 [0.0746, 0.1686] |
| cer_seq | 11.4169 [8.5122, 14.3916] | 11.1699 | 10.7668 [7.6899, 13.9052] |
| char_coverage | 0.9358 [0.9131, 0.9560] | 0.9344 | 0.9403 [0.9260, 0.9540] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.0393 | 0.4605 | 0.0723 [0.0585, 0.0939] | 0.8091 |
| unihan | 9,144 | 58 | 0.0401 | 0.4703 | 0.0739 [0.0598, 0.0959] | 0.8285 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.8091 [0.7712, 0.8447] | – | 0.8916 |
| Hangul syllables (precomposed) | 2,269 | 0.1459 [0.1186, 0.1751] | – | 0.9793 |
| Archaic Hangul (conjoining jamo) | 705 | 0.0000 [0.0000, 0.0000] | – | 0.9830 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.0701 | 0.4296 | 11.0183 |
| 002 | 3 | 0.0508 | 0.4600 | 16.7433 |
| 003 | 3 | 0.0599 | 0.4678 | 14.2263 |
| 004 | 1 | 0.1284 | 0.4630 | 5.8794 |
| 005 | 3 | 0.0862 | 0.5272 | 10.7934 |
| 006 | 3 | 0.1336 | 0.4840 | 5.9402 |
