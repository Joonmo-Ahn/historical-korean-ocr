# PaddleOCR korean (w2240) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 3,930
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.4934 [0.4703, 0.5157] | 0.4892 | 0.4978 [0.4789, 0.5172] |
| bag_recall | 0.1664 [0.1556, 0.1762] | 0.1653 | 0.1751 [0.1652, 0.1838] |
| bag_f1 | 0.2489 [0.2341, 0.2621] | 0.2464 | 0.2589 [0.2458, 0.2702] |
| cer_seq | 0.9423 [0.9391, 0.9456] | 0.9426 | 0.9405 [0.9370, 0.9440] |
| char_coverage | 0.9989 [0.9989, 0.9989] | 0.9989 | 0.9977 [0.9977, 0.9977] |
| vocab_coverage | 0.5831 [0.5766, 0.5899] | 0.5834 | 0.5783 [0.5712, 0.5860] |
| bag_recall_invocab | 0.2854 [0.2674, 0.3018] | 0.2839 | 0.3031 [0.2873, 0.3175] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.4934 | 0.1664 | 0.2489 [0.2341, 0.2621] | 0.0000 |
| unihan | 9,144 | 0 | 0.4934 | 0.1664 | 0.2489 [0.2341, 0.2621] | 0.0000 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9966 |
| Hangul syllables (precomposed) | 6,794 | 0.2854 [0.2674, 0.3018] | 1.0000 | 0.9997 |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9995 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2223 | 0.1455 | 0.9443 |
| 002 | 3 | 0.2852 | 0.1970 | 0.9423 |
| 003 | 3 | 0.2634 | 0.1783 | 0.9354 |
| 004 | 1 | 0.2617 | 0.1800 | 0.9315 |
| 005 | 3 | 0.2764 | 0.1879 | 0.9408 |
| 006 | 3 | 0.2441 | 0.1621 | 0.9484 |
