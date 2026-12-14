# PaddleOCR-VL 1.5 (w2240) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 68,600
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.0268 [0.0189, 0.0409] | 0.1904 | 0.1111 [0.1038, 0.2072] |
| bag_recall | 0.1578 [0.1371, 0.1775] | 0.1590 | 0.1793 [0.1652, 0.1919] |
| bag_f1 | 0.0458 [0.0337, 0.0650] | 0.1060 | 0.1111 [0.1022, 0.1487] |
| cer_seq | 6.0542 [4.0339, 8.6352] | 6.0007 | 5.3595 [3.8964, 6.9872] |
| char_coverage | 0.8570 [0.8112, 0.8982] | 0.8591 | 0.8618 [0.8322, 0.8899] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.0268 | 0.1578 | 0.0458 [0.0337, 0.0650] | 0.5705 |
| unihan | 9,144 | 44 | 0.0274 | 0.1616 | 0.0469 [0.0345, 0.0668] | 0.5852 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.5705 [0.4900, 0.6473] | – | 0.7181 |
| Hangul syllables (precomposed) | 6,794 | 0.0205 [0.0147, 0.0264] | – | 0.9104 |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | – | 0.8844 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.0449 | 0.1591 | 6.2739 |
| 002 | 3 | 0.0406 | 0.1417 | 6.0805 |
| 003 | 3 | 0.0135 | 0.0310 | 4.1770 |
| 004 | 1 | 0.4106 | 0.3483 | 0.7515 |
| 005 | 3 | 0.0268 | 0.1827 | 12.5416 |
| 006 | 3 | 0.1304 | 0.2130 | 2.3324 |
