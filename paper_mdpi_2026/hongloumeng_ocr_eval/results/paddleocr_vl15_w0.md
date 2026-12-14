# PaddleOCR-VL 1.5 (w0) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 55,970
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.0290 [0.0211, 0.0442] | 0.1713 | 0.0971 [0.0874, 0.1928] |
| bag_recall | 0.1395 [0.1220, 0.1577] | 0.1397 | 0.1587 [0.1471, 0.1705] |
| bag_f1 | 0.0481 [0.0364, 0.0678] | 0.1018 | 0.0998 [0.0875, 0.1430] |
| cer_seq | 4.9599 [3.4052, 6.6277] | 4.9697 | 4.2628 [2.9743, 5.5341] |
| char_coverage | 0.8228 [0.7754, 0.8700] | 0.8228 | 0.8428 [0.8086, 0.8755] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.0290 | 0.1395 | 0.0481 [0.0364, 0.0678] | 0.4893 |
| unihan | 9,144 | 37 | 0.0297 | 0.1426 | 0.0492 [0.0373, 0.0693] | 0.5017 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.4893 [0.4236, 0.5551] | – | 0.6517 |
| Hangul syllables (precomposed) | 6,794 | 0.0246 [0.0167, 0.0320] | – | 0.8873 |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | – | 0.8609 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.0412 | 0.1316 | 5.5622 |
| 002 | 3 | 0.0304 | 0.1177 | 6.7081 |
| 003 | 3 | 0.0147 | 0.0336 | 3.8592 |
| 004 | 1 | 0.3345 | 0.2818 | 0.8200 |
| 005 | 3 | 0.1313 | 0.2276 | 2.6736 |
| 006 | 3 | 0.0470 | 0.1601 | 5.9539 |
