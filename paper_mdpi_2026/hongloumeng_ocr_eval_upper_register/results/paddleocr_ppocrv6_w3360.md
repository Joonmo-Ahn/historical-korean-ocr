# PaddleOCR ppocrv6 (w3360) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 5,954 (ignored records: 11); predicted characters: 4,727
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.4504 [0.4245, 0.4742] | 0.4438 | 0.4544 [0.4375, 0.4693] |
| bag_recall | 0.3576 [0.3255, 0.3887] | 0.3573 | 0.3760 [0.3534, 0.3982] |
| bag_f1 | 0.3987 [0.3687, 0.4267] | 0.3943 | 0.4110 [0.3907, 0.4296] |
| cer_seq | 0.9441 [0.9347, 0.9529] | 0.9434 | 0.9432 [0.9362, 0.9508] |
| char_coverage | 0.9983 [0.9983, 0.9984] | 0.9983 | 0.9974 [0.9973, 0.9975] |
| vocab_coverage | 0.4983 [0.4974, 0.4992] | 0.4984 | 0.4989 [0.4982, 0.4998] |
| bag_recall_invocab | 0.7176 [0.6524, 0.7808] | 0.7173 | 0.7538 [0.7076, 0.7990] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.4504 | 0.3576 | 0.3987 [0.3687, 0.4267] | 0.7144 |
| unihan | 9,144 | 55 | 0.4620 | 0.3668 | 0.4090 [0.3791, 0.4366] | 0.7329 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.7144 [0.6500, 0.7769] | 0.9956 | 0.9966 |
| Hangul syllables (precomposed) | 2,269 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |
| Archaic Hangul (conjoining jamo) | 705 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.3613 | 0.3091 | 0.9391 |
| 002 | 3 | 0.4413 | 0.4200 | 0.9700 |
| 003 | 3 | 0.3789 | 0.3401 | 0.9444 |
| 004 | 1 | 0.4119 | 0.3774 | 0.9261 |
| 005 | 3 | 0.4156 | 0.3840 | 0.9341 |
| 006 | 3 | 0.4568 | 0.4255 | 0.9455 |
