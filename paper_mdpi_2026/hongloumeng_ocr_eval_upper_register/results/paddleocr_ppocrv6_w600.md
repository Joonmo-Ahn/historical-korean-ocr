# PaddleOCR ppocrv6 (w600) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 5,954 (ignored records: 11); predicted characters: 5,355
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.3927 [0.3808, 0.4050] | 0.3924 | 0.4020 [0.3916, 0.4125] |
| bag_recall | 0.3532 [0.3450, 0.3613] | 0.3523 | 0.3661 [0.3581, 0.3742] |
| bag_f1 | 0.3719 [0.3624, 0.3815] | 0.3710 | 0.3831 [0.3744, 0.3919] |
| cer_seq | 0.9659 [0.9611, 0.9705] | 0.9663 | 0.9636 [0.9596, 0.9678] |
| char_coverage | 0.9983 [0.9983, 0.9984] | 0.9983 | 0.9974 [0.9973, 0.9975] |
| vocab_coverage | 0.4983 [0.4974, 0.4992] | 0.4984 | 0.4989 [0.4982, 0.4998] |
| bag_recall_invocab | 0.7088 [0.6923, 0.7254] | 0.7068 | 0.7337 [0.7173, 0.7504] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.3927 | 0.3532 | 0.3719 [0.3624, 0.3815] | 0.7057 |
| unihan | 9,144 | 171 | 0.4246 | 0.3819 | 0.4022 [0.3927, 0.4111] | 0.7631 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.7057 [0.6892, 0.7223] | 0.9956 | 0.9966 |
| Hangul syllables (precomposed) | 2,269 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |
| Archaic Hangul (conjoining jamo) | 705 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.3451 | 0.3225 | 0.9684 |
| 002 | 3 | 0.3906 | 0.3700 | 0.9633 |
| 003 | 3 | 0.3982 | 0.3831 | 0.9772 |
| 004 | 1 | 0.3934 | 0.3735 | 0.9533 |
| 005 | 3 | 0.3858 | 0.3777 | 0.9582 |
| 006 | 3 | 0.3856 | 0.3697 | 0.9614 |
