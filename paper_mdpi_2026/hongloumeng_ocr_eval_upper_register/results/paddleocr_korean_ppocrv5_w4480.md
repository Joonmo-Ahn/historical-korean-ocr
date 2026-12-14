# PaddleOCR korean (w4480) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 5,954 (ignored records: 11); predicted characters: 2,851
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.4630 [0.4425, 0.4839] | 0.4431 | 0.4670 [0.4490, 0.4865] |
| bag_recall | 0.2217 [0.1984, 0.2420] | 0.2197 | 0.2390 [0.2245, 0.2530] |
| bag_f1 | 0.2998 [0.2752, 0.3208] | 0.2913 | 0.3152 [0.2990, 0.3301] |
| cer_seq | 0.9350 [0.9273, 0.9432] | 0.9352 | 0.9316 [0.9274, 0.9360] |
| char_coverage | 0.9965 [0.9930, 0.9983] | 0.9961 | 0.9967 [0.9952, 0.9975] |
| vocab_coverage | 0.3811 [0.3733, 0.3883] | 0.3817 | 0.3689 [0.3616, 0.3757] |
| bag_recall_invocab | 0.5818 [0.5223, 0.6317] | 0.5827 | 0.6527 [0.6184, 0.6877] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.4630 | 0.2217 | 0.2998 [0.2752, 0.3208] | 0.0000 |
| unihan | 9,144 | 0 | 0.4630 | 0.2217 | 0.2998 [0.2752, 0.3208] | 0.0000 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9950 |
| Hangul syllables (precomposed) | 2,269 | 0.5818 [0.5223, 0.6317] | 1.0000 | 0.9982 |
| Archaic Hangul (conjoining jamo) | 705 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9972 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2523 | 0.1748 | 0.9379 |
| 002 | 3 | 0.3192 | 0.2511 | 0.9389 |
| 003 | 3 | 0.3487 | 0.2718 | 0.9368 |
| 004 | 1 | 0.3125 | 0.2335 | 0.9144 |
| 005 | 3 | 0.3439 | 0.2624 | 0.9252 |
| 006 | 3 | 0.3145 | 0.2407 | 0.9362 |
