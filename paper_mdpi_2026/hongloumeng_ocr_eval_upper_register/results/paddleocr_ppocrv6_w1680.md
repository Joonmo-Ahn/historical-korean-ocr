# PaddleOCR ppocrv6 (w1680) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 5,954 (ignored records: 11); predicted characters: 5,533
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.4918 [0.4838, 0.4999] | 0.4921 | 0.4951 [0.4885, 0.5016] |
| bag_recall | 0.4570 [0.4431, 0.4697] | 0.4580 | 0.4614 [0.4485, 0.4729] |
| bag_f1 | 0.4738 [0.4632, 0.4839] | 0.4742 | 0.4776 [0.4676, 0.4863] |
| cer_seq | 0.9585 [0.9493, 0.9671] | 0.9585 | 0.9559 [0.9470, 0.9645] |
| char_coverage | 0.9983 [0.9983, 0.9984] | 0.9983 | 0.9974 [0.9973, 0.9975] |
| vocab_coverage | 0.4983 [0.4974, 0.4992] | 0.4984 | 0.4989 [0.4982, 0.4998] |
| bag_recall_invocab | 0.9171 [0.8893, 0.9423] | 0.9187 | 0.9246 [0.8992, 0.9470] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.4918 | 0.4570 | 0.4738 [0.4632, 0.4839] | 0.9131 |
| unihan | 9,144 | 58 | 0.5023 | 0.4667 | 0.4839 [0.4742, 0.4928] | 0.9326 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.9131 [0.8852, 0.9386] | 0.9956 | 0.9966 |
| Hangul syllables (precomposed) | 2,269 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |
| Archaic Hangul (conjoining jamo) | 705 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.4674 | 0.4507 | 0.9619 |
| 002 | 3 | 0.4572 | 0.4389 | 0.9678 |
| 003 | 3 | 0.4705 | 0.4539 | 0.9671 |
| 004 | 1 | 0.4821 | 0.4708 | 0.9494 |
| 005 | 3 | 0.4852 | 0.4766 | 0.9544 |
| 006 | 3 | 0.5032 | 0.4774 | 0.9348 |
