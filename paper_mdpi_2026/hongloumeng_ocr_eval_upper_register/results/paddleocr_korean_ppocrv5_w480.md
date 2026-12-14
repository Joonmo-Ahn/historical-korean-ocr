# PaddleOCR korean (w480) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 5,954 (ignored records: 11); predicted characters: 2,254
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.3500 [0.3262, 0.3734] | 0.3523 | 0.3184 [0.2972, 0.3382] |
| bag_recall | 0.1325 [0.1177, 0.1472] | 0.1323 | 0.1288 [0.1173, 0.1395] |
| bag_f1 | 0.1923 [0.1738, 0.2100] | 0.1895 | 0.1825 [0.1678, 0.1956] |
| cer_seq | 0.9536 [0.9497, 0.9575] | 0.9536 | 0.9551 [0.9524, 0.9579] |
| char_coverage | 0.8996 [0.8633, 0.9341] | 0.8978 | 0.9279 [0.9006, 0.9539] |
| vocab_coverage | 0.3811 [0.3733, 0.3883] | 0.3817 | 0.3689 [0.3616, 0.3757] |
| bag_recall_invocab | 0.3477 [0.3091, 0.3872] | 0.3492 | 0.3481 [0.3201, 0.3750] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.3500 | 0.1325 | 0.1923 [0.1738, 0.2100] | 0.0000 |
| unihan | 9,144 | 0 | 0.3500 | 0.1325 | 0.1923 [0.1738, 0.2100] | 0.0000 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9020 |
| Hangul syllables (precomposed) | 2,269 | 0.3477 [0.3091, 0.3872] | 1.0000 | 0.8916 |
| Archaic Hangul (conjoining jamo) | 705 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9149 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.1856 | 0.1225 | 0.9538 |
| 002 | 3 | 0.1867 | 0.1344 | 0.9556 |
| 003 | 3 | 0.1509 | 0.1011 | 0.9633 |
| 004 | 1 | 0.0879 | 0.0623 | 0.9689 |
| 005 | 3 | 0.1945 | 0.1381 | 0.9531 |
| 006 | 3 | 0.2896 | 0.2141 | 0.9362 |
