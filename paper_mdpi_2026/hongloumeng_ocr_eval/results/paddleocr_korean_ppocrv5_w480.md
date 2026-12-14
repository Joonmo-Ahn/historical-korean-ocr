# PaddleOCR korean (w480) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 6,320
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.4573 [0.4443, 0.4697] | 0.4577 | 0.4544 [0.4405, 0.4669] |
| bag_recall | 0.2480 [0.2336, 0.2627] | 0.2479 | 0.2473 [0.2330, 0.2609] |
| bag_f1 | 0.3216 [0.3075, 0.3352] | 0.3202 | 0.3201 [0.3052, 0.3333] |
| cer_seq | 0.9321 [0.9291, 0.9351] | 0.9322 | 0.9318 [0.9291, 0.9346] |
| char_coverage | 0.9772 [0.9653, 0.9875] | 0.9770 | 0.9822 [0.9766, 0.9877] |
| vocab_coverage | 0.5831 [0.5766, 0.5899] | 0.5834 | 0.5783 [0.5712, 0.5860] |
| bag_recall_invocab | 0.4254 [0.4010, 0.4507] | 0.4252 | 0.4275 [0.4044, 0.4508] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.4573 | 0.2480 | 0.3216 [0.3075, 0.3352] | 0.0000 |
| unihan | 9,144 | 0 | 0.4573 | 0.2480 | 0.3216 [0.3075, 0.3352] | 0.0000 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9544 |
| Hangul syllables (precomposed) | 6,794 | 0.4254 [0.4010, 0.4507] | 1.0000 | 0.9857 |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9824 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.3217 | 0.2472 | 0.9327 |
| 002 | 3 | 0.3351 | 0.2607 | 0.9231 |
| 003 | 3 | 0.3006 | 0.2248 | 0.9348 |
| 004 | 1 | 0.3096 | 0.2387 | 0.9295 |
| 005 | 3 | 0.3171 | 0.2516 | 0.9363 |
| 006 | 3 | 0.3363 | 0.2605 | 0.9342 |
