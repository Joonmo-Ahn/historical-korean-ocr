# PaddleOCR ppocrv6 (w840) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 5,954 (ignored records: 11); predicted characters: 5,539
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.4764 [0.4689, 0.4844] | 0.4764 | 0.4800 [0.4748, 0.4853] |
| bag_recall | 0.4432 [0.4375, 0.4489] | 0.4428 | 0.4484 [0.4437, 0.4532] |
| bag_f1 | 0.4592 [0.4531, 0.4655] | 0.4589 | 0.4636 [0.4589, 0.4684] |
| cer_seq | 0.9607 [0.9544, 0.9665] | 0.9611 | 0.9581 [0.9531, 0.9633] |
| char_coverage | 0.9983 [0.9983, 0.9984] | 0.9983 | 0.9974 [0.9973, 0.9975] |
| vocab_coverage | 0.4983 [0.4974, 0.4992] | 0.4984 | 0.4989 [0.4982, 0.4998] |
| bag_recall_invocab | 0.8895 [0.8786, 0.9008] | 0.8885 | 0.8988 [0.8899, 0.9079] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.4764 | 0.4432 | 0.4592 [0.4531, 0.4655] | 0.8856 |
| unihan | 9,144 | 98 | 0.4941 | 0.4597 | 0.4763 [0.4707, 0.4819] | 0.9185 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.8856 [0.8740, 0.8972] | 0.9956 | 0.9966 |
| Hangul syllables (precomposed) | 2,269 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |
| Archaic Hangul (conjoining jamo) | 705 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.4478 | 0.4308 | 0.9651 |
| 002 | 3 | 0.4685 | 0.4500 | 0.9633 |
| 003 | 3 | 0.4672 | 0.4551 | 0.9722 |
| 004 | 1 | 0.4631 | 0.4514 | 0.9533 |
| 005 | 3 | 0.4609 | 0.4525 | 0.9531 |
| 006 | 3 | 0.4741 | 0.4508 | 0.9415 |
