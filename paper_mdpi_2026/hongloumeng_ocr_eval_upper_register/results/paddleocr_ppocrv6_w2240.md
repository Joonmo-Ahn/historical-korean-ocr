# PaddleOCR ppocrv6 (w2240) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 5,954 (ignored records: 11); predicted characters: 5,445
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.4830 [0.4752, 0.4914] | 0.4823 | 0.4900 [0.4844, 0.4952] |
| bag_recall | 0.4417 [0.4263, 0.4563] | 0.4415 | 0.4540 [0.4437, 0.4639] |
| bag_f1 | 0.4614 [0.4498, 0.4726] | 0.4606 | 0.4712 [0.4631, 0.4787] |
| cer_seq | 0.9578 [0.9510, 0.9643] | 0.9575 | 0.9553 [0.9499, 0.9605] |
| char_coverage | 0.9983 [0.9983, 0.9984] | 0.9983 | 0.9974 [0.9973, 0.9975] |
| vocab_coverage | 0.4983 [0.4974, 0.4992] | 0.4984 | 0.4989 [0.4982, 0.4998] |
| bag_recall_invocab | 0.8864 [0.8555, 0.9158] | 0.8856 | 0.9097 [0.8887, 0.9300] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.4830 | 0.4417 | 0.4614 [0.4498, 0.4726] | 0.8826 |
| unihan | 9,144 | 66 | 0.4951 | 0.4528 | 0.4730 [0.4614, 0.4841] | 0.9047 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.8826 [0.8521, 0.9117] | 0.9956 | 0.9966 |
| Hangul syllables (precomposed) | 2,269 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |
| Archaic Hangul (conjoining jamo) | 705 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.4423 | 0.4187 | 0.9538 |
| 002 | 3 | 0.4378 | 0.4167 | 0.9700 |
| 003 | 3 | 0.4884 | 0.4779 | 0.9810 |
| 004 | 1 | 0.4811 | 0.4708 | 0.9261 |
| 005 | 3 | 0.4700 | 0.4613 | 0.9632 |
| 006 | 3 | 0.5074 | 0.4787 | 0.9375 |
