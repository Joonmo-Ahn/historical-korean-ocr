# PaddleOCR-VL 1.5 (w0) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 5,954 (ignored records: 11); predicted characters: 91,209
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.0285 [0.0224, 0.0389] | 0.1292 | 0.0585 [0.0413, 0.1416] |
| bag_recall | 0.4368 [0.4213, 0.4509] | 0.4355 | 0.4512 [0.4380, 0.4641] |
| bag_f1 | 0.0535 [0.0426, 0.0715] | 0.1401 | 0.0950 [0.0731, 0.1588] |
| cer_seq | 15.0633 [10.8964, 19.4468] | 15.1871 | 13.7971 [11.2894, 16.4271] |
| char_coverage | 0.9491 [0.9312, 0.9639] | 0.9485 | 0.9548 [0.9443, 0.9649] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.0285 | 0.4368 | 0.0535 [0.0426, 0.0715] | 0.7836 |
| unihan | 9,144 | 62 | 0.0292 | 0.4473 | 0.0548 [0.0436, 0.0733] | 0.8044 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.7836 [0.7505, 0.8147] | – | 0.9164 |
| Hangul syllables (precomposed) | 2,269 | 0.1172 [0.0967, 0.1387] | – | 0.9810 |
| Archaic Hangul (conjoining jamo) | 705 | 0.0000 [0.0000, 0.0000] | – | 0.9844 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.0367 | 0.4028 | 20.7456 |
| 002 | 3 | 0.0645 | 0.4467 | 12.5456 |
| 003 | 3 | 0.0468 | 0.4652 | 18.5461 |
| 004 | 1 | 0.0397 | 0.4591 | 21.7510 |
| 005 | 3 | 0.2728 | 0.4880 | 2.2674 |
| 006 | 3 | 0.1093 | 0.4455 | 6.9269 |
