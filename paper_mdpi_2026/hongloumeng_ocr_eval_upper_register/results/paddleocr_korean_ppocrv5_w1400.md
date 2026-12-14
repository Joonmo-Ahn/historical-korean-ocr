# PaddleOCR korean (w1400) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 5,954 (ignored records: 11); predicted characters: 3,200
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.5397 [0.5213, 0.5564] | 0.5404 | 0.5488 [0.5289, 0.5670] |
| bag_recall | 0.2901 [0.2822, 0.2976] | 0.2894 | 0.2933 [0.2854, 0.3004] |
| bag_f1 | 0.3773 [0.3668, 0.3870] | 0.3766 | 0.3822 [0.3709, 0.3923] |
| cer_seq | 0.9283 [0.9230, 0.9331] | 0.9286 | 0.9248 [0.9191, 0.9299] |
| char_coverage | 0.9961 [0.9920, 0.9983] | 0.9959 | 0.9965 [0.9948, 0.9975] |
| vocab_coverage | 0.3811 [0.3733, 0.3883] | 0.3817 | 0.3689 [0.3616, 0.3757] |
| bag_recall_invocab | 0.7611 [0.7426, 0.7796] | 0.7621 | 0.7974 [0.7844, 0.8101] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.5397 | 0.2901 | 0.3773 [0.3668, 0.3870] | 0.0000 |
| unihan | 9,144 | 0 | 0.5397 | 0.2901 | 0.3773 [0.3668, 0.3870] | 0.0000 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9943 |
| Hangul syllables (precomposed) | 2,269 | 0.7611 [0.7426, 0.7796] | 1.0000 | 0.9978 |
| Archaic Hangul (conjoining jamo) | 705 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9986 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.3637 | 0.2795 | 0.9314 |
| 002 | 3 | 0.3869 | 0.3022 | 0.9267 |
| 003 | 3 | 0.3762 | 0.2882 | 0.9292 |
| 004 | 1 | 0.3795 | 0.2879 | 0.9066 |
| 005 | 3 | 0.4017 | 0.3067 | 0.9240 |
| 006 | 3 | 0.3854 | 0.2952 | 0.9309 |
