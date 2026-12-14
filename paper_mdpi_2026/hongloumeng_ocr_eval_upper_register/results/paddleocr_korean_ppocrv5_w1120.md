# PaddleOCR korean (w1120) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 5,954 (ignored records: 11); predicted characters: 3,319
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.5282 [0.5103, 0.5475] | 0.5293 | 0.5356 [0.5174, 0.5544] |
| bag_recall | 0.2944 [0.2873, 0.3013] | 0.2939 | 0.2957 [0.2882, 0.3026] |
| bag_f1 | 0.3781 [0.3683, 0.3879] | 0.3776 | 0.3810 [0.3703, 0.3910] |
| cer_seq | 0.9291 [0.9250, 0.9332] | 0.9291 | 0.9269 [0.9235, 0.9304] |
| char_coverage | 0.9968 [0.9937, 0.9984] | 0.9968 | 0.9968 [0.9956, 0.9975] |
| vocab_coverage | 0.3811 [0.3733, 0.3883] | 0.3817 | 0.3689 [0.3616, 0.3757] |
| bag_recall_invocab | 0.7726 [0.7562, 0.7888] | 0.7734 | 0.8036 [0.7921, 0.8155] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.5282 | 0.2944 | 0.3781 [0.3683, 0.3879] | 0.0000 |
| unihan | 9,144 | 0 | 0.5282 | 0.2944 | 0.3781 [0.3683, 0.3879] | 0.0000 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9943 |
| Hangul syllables (precomposed) | 2,269 | 0.7726 [0.7562, 0.7888] | 1.0000 | 0.9996 |
| Archaic Hangul (conjoining jamo) | 705 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9986 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.3692 | 0.2888 | 0.9298 |
| 002 | 3 | 0.3907 | 0.3089 | 0.9256 |
| 003 | 3 | 0.3737 | 0.2870 | 0.9279 |
| 004 | 1 | 0.3788 | 0.2918 | 0.9105 |
| 005 | 3 | 0.3948 | 0.3067 | 0.9366 |
| 006 | 3 | 0.3789 | 0.2912 | 0.9309 |
