# PaddleOCR korean (w720) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 5,954 (ignored records: 11); predicted characters: 3,029
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.5246 [0.5092, 0.5387] | 0.5258 | 0.5140 [0.4986, 0.5279] |
| bag_recall | 0.2669 [0.2590, 0.2742] | 0.2666 | 0.2653 [0.2578, 0.2722] |
| bag_f1 | 0.3538 [0.3443, 0.3626] | 0.3534 | 0.3498 [0.3401, 0.3586] |
| cer_seq | 0.9305 [0.9279, 0.9330] | 0.9305 | 0.9303 [0.9280, 0.9329] |
| char_coverage | 0.9903 [0.9806, 0.9983] | 0.9893 | 0.9942 [0.9902, 0.9974] |
| vocab_coverage | 0.3811 [0.3733, 0.3883] | 0.3817 | 0.3689 [0.3616, 0.3757] |
| bag_recall_invocab | 0.7003 [0.6846, 0.7158] | 0.7011 | 0.7203 [0.7077, 0.7337] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.5246 | 0.2669 | 0.3538 [0.3443, 0.3626] | 0.0000 |
| unihan | 9,144 | 0 | 0.5246 | 0.2669 | 0.3538 [0.3443, 0.3626] | 0.0000 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9872 |
| Hangul syllables (precomposed) | 2,269 | 0.7003 [0.6846, 0.7158] | 1.0000 | 0.9925 |
| Archaic Hangul (conjoining jamo) | 705 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9957 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.3499 | 0.2621 | 0.9310 |
| 002 | 3 | 0.3590 | 0.2722 | 0.9256 |
| 003 | 3 | 0.3551 | 0.2642 | 0.9279 |
| 004 | 1 | 0.3058 | 0.2374 | 0.9300 |
| 005 | 3 | 0.3555 | 0.2712 | 0.9392 |
| 006 | 3 | 0.3738 | 0.2846 | 0.9282 |
