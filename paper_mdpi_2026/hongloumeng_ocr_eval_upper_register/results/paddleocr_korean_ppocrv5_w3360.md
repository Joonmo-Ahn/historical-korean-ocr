# PaddleOCR korean (w3360) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 5,954 (ignored records: 11); predicted characters: 2,879
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.4814 [0.4647, 0.4993] | 0.4800 | 0.4921 [0.4761, 0.5100] |
| bag_recall | 0.2328 [0.2142, 0.2487] | 0.2321 | 0.2429 [0.2327, 0.2526] |
| bag_f1 | 0.3138 [0.2953, 0.3294] | 0.3097 | 0.3242 [0.3125, 0.3350] |
| cer_seq | 0.9311 [0.9261, 0.9361] | 0.9311 | 0.9275 [0.9241, 0.9313] |
| char_coverage | 0.9966 [0.9932, 0.9984] | 0.9963 | 0.9967 [0.9953, 0.9975] |
| vocab_coverage | 0.3811 [0.3733, 0.3883] | 0.3817 | 0.3689 [0.3616, 0.3757] |
| bag_recall_invocab | 0.6108 [0.5668, 0.6488] | 0.6125 | 0.6611 [0.6360, 0.6882] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.4814 | 0.2328 | 0.3138 [0.2953, 0.3294] | 0.0000 |
| unihan | 9,144 | 0 | 0.4814 | 0.2328 | 0.3138 [0.2953, 0.3294] | 0.0000 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9950 |
| Hangul syllables (precomposed) | 2,269 | 0.6108 [0.5668, 0.6488] | 1.0000 | 0.9987 |
| Archaic Hangul (conjoining jamo) | 705 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9972 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2756 | 0.1976 | 0.9343 |
| 002 | 3 | 0.3169 | 0.2500 | 0.9433 |
| 003 | 3 | 0.3178 | 0.2288 | 0.9166 |
| 004 | 1 | 0.2981 | 0.2140 | 0.9105 |
| 005 | 3 | 0.3929 | 0.3080 | 0.9240 |
| 006 | 3 | 0.3439 | 0.2593 | 0.9362 |
