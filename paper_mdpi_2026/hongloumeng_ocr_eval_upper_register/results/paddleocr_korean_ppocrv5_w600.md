# PaddleOCR korean (w600) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 5,954 (ignored records: 11); predicted characters: 3,031
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.4566 [0.4321, 0.4796] | 0.4639 | 0.4277 [0.4058, 0.4476] |
| bag_recall | 0.2324 [0.2205, 0.2442] | 0.2321 | 0.2243 [0.2121, 0.2352] |
| bag_f1 | 0.3081 [0.2928, 0.3228] | 0.3084 | 0.2939 [0.2787, 0.3077] |
| cer_seq | 0.9367 [0.9333, 0.9400] | 0.9365 | 0.9385 [0.9352, 0.9416] |
| char_coverage | 0.9701 [0.9564, 0.9827] | 0.9691 | 0.9838 [0.9763, 0.9906] |
| vocab_coverage | 0.3811 [0.3733, 0.3883] | 0.3817 | 0.3689 [0.3616, 0.3757] |
| bag_recall_invocab | 0.6100 [0.5814, 0.6381] | 0.6093 | 0.6071 [0.5800, 0.6326] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.4566 | 0.2324 | 0.3081 [0.2928, 0.3228] | 0.0000 |
| unihan | 9,144 | 0 | 0.4566 | 0.2324 | 0.3081 [0.2928, 0.3228] | 0.0000 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9674 |
| Hangul syllables (precomposed) | 2,269 | 0.6100 [0.5814, 0.6381] | 1.0000 | 0.9714 |
| Archaic Hangul (conjoining jamo) | 705 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9773 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.3199 | 0.2341 | 0.9331 |
| 002 | 3 | 0.3034 | 0.2400 | 0.9378 |
| 003 | 3 | 0.2702 | 0.2048 | 0.9406 |
| 004 | 1 | 0.2121 | 0.1634 | 0.9416 |
| 005 | 3 | 0.2987 | 0.2294 | 0.9455 |
| 006 | 3 | 0.3592 | 0.2739 | 0.9322 |
