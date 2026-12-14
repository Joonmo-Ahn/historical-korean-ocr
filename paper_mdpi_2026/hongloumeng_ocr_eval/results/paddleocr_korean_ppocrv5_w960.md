# PaddleOCR korean (w960) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 4,420
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.5638 [0.5474, 0.5793] | 0.5610 | 0.5705 [0.5532, 0.5855] |
| bag_recall | 0.2139 [0.2051, 0.2231] | 0.2126 | 0.2196 [0.2103, 0.2291] |
| bag_f1 | 0.3101 [0.2990, 0.3215] | 0.3077 | 0.3167 [0.3045, 0.3287] |
| cer_seq | 0.9322 [0.9286, 0.9356] | 0.9326 | 0.9284 [0.9248, 0.9318] |
| char_coverage | 0.9973 [0.9973, 0.9974] | 0.9974 | 0.9918 [0.9918, 0.9919] |
| vocab_coverage | 0.5831 [0.5766, 0.5899] | 0.5834 | 0.5783 [0.5712, 0.5860] |
| bag_recall_invocab | 0.3668 [0.3512, 0.3832] | 0.3652 | 0.3799 [0.3634, 0.3971] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.5638 | 0.2139 | 0.3101 [0.2990, 0.3215] | 0.0000 |
| unihan | 9,144 | 0 | 0.5638 | 0.2139 | 0.3101 [0.2990, 0.3215] | 0.0000 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9966 |
| Hangul syllables (precomposed) | 6,794 | 0.3668 [0.3512, 0.3832] | 1.0000 | 0.9975 |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9979 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2917 | 0.1992 | 0.9375 |
| 002 | 3 | 0.3588 | 0.2577 | 0.9207 |
| 003 | 3 | 0.3301 | 0.2319 | 0.9257 |
| 004 | 1 | 0.3211 | 0.2231 | 0.9139 |
| 005 | 3 | 0.3011 | 0.2042 | 0.9389 |
| 006 | 3 | 0.2976 | 0.2015 | 0.9335 |
