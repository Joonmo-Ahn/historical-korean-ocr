# PaddleOCR ppocrv6 (w4480) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 5,954 (ignored records: 11); predicted characters: 4,600
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.4463 [0.4199, 0.4717] | 0.4427 | 0.4379 [0.4115, 0.4628] |
| bag_recall | 0.3448 [0.3149, 0.3740] | 0.3444 | 0.3483 [0.3196, 0.3747] |
| bag_f1 | 0.3890 [0.3604, 0.4163] | 0.3858 | 0.3877 [0.3599, 0.4131] |
| cer_seq | 0.9434 [0.9335, 0.9532] | 0.9430 | 0.9444 [0.9359, 0.9531] |
| char_coverage | 0.9983 [0.9983, 0.9984] | 0.9983 | 0.9974 [0.9973, 0.9975] |
| vocab_coverage | 0.4983 [0.4974, 0.4992] | 0.4984 | 0.4989 [0.4982, 0.4998] |
| bag_recall_invocab | 0.6919 [0.6320, 0.7507] | 0.6909 | 0.6979 [0.6406, 0.7502] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.4463 | 0.3448 | 0.3890 [0.3604, 0.4163] | 0.6889 |
| unihan | 9,144 | 48 | 0.4567 | 0.3529 | 0.3981 [0.3692, 0.4257] | 0.7050 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.6889 [0.6291, 0.7471] | 0.9956 | 0.9966 |
| Hangul syllables (precomposed) | 2,269 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |
| Archaic Hangul (conjoining jamo) | 705 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.3741 | 0.3229 | 0.9379 |
| 002 | 3 | 0.3687 | 0.3222 | 0.9567 |
| 003 | 3 | 0.3997 | 0.3616 | 0.9532 |
| 004 | 1 | 0.3298 | 0.2996 | 0.9377 |
| 005 | 3 | 0.4342 | 0.4018 | 0.9341 |
| 006 | 3 | 0.4196 | 0.3816 | 0.9468 |
