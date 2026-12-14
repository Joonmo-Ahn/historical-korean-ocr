# PaddleOCR korean (w0) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 3,909
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.4114 [0.3846, 0.4373] | 0.4080 | 0.4272 [0.4077, 0.4467] |
| bag_recall | 0.1380 [0.1263, 0.1499] | 0.1377 | 0.1514 [0.1393, 0.1644] |
| bag_f1 | 0.2067 [0.1909, 0.2221] | 0.2046 | 0.2231 [0.2079, 0.2384] |
| cer_seq | 0.9460 [0.9416, 0.9503] | 0.9460 | 0.9406 [0.9363, 0.9446] |
| char_coverage | 0.9957 [0.9922, 0.9984] | 0.9956 | 0.9947 [0.9919, 0.9972] |
| vocab_coverage | 0.5831 [0.5766, 0.5899] | 0.5834 | 0.5783 [0.5712, 0.5860] |
| bag_recall_invocab | 0.2367 [0.2167, 0.2566] | 0.2366 | 0.2622 [0.2423, 0.2831] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.4114 | 0.1380 | 0.2067 [0.1909, 0.2221] | 0.0000 |
| unihan | 9,144 | 0 | 0.4114 | 0.1380 | 0.2067 [0.1909, 0.2221] | 0.0000 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9946 |
| Hangul syllables (precomposed) | 6,794 | 0.2367 [0.2167, 0.2566] | 1.0000 | 0.9962 |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9957 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.1753 | 0.1152 | 0.9514 |
| 002 | 3 | 0.1852 | 0.1231 | 0.9544 |
| 003 | 3 | 0.2481 | 0.1699 | 0.9406 |
| 004 | 1 | 0.2583 | 0.1820 | 0.9159 |
| 005 | 3 | 0.2725 | 0.1873 | 0.9330 |
| 006 | 3 | 0.1994 | 0.1309 | 0.9484 |
