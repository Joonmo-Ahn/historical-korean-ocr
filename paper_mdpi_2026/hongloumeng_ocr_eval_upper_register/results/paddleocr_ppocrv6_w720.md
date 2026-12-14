# PaddleOCR ppocrv6 (w720) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 5,954 (ignored records: 11); predicted characters: 5,476
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.4489 [0.4403, 0.4584] | 0.4488 | 0.4553 [0.4490, 0.4619] |
| bag_recall | 0.4128 [0.4064, 0.4193] | 0.4120 | 0.4239 [0.4181, 0.4299] |
| bag_f1 | 0.4301 [0.4231, 0.4371] | 0.4294 | 0.4389 [0.4332, 0.4448] |
| cer_seq | 0.9604 [0.9552, 0.9653] | 0.9605 | 0.9584 [0.9540, 0.9631] |
| char_coverage | 0.9983 [0.9983, 0.9984] | 0.9983 | 0.9974 [0.9973, 0.9975] |
| vocab_coverage | 0.4983 [0.4974, 0.4992] | 0.4984 | 0.4989 [0.4982, 0.4998] |
| bag_recall_invocab | 0.8284 [0.8157, 0.8415] | 0.8265 | 0.8495 [0.8378, 0.8620] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.4489 | 0.4128 | 0.4301 [0.4231, 0.4371] | 0.8248 |
| unihan | 9,144 | 134 | 0.4733 | 0.4353 | 0.4535 [0.4457, 0.4611] | 0.8698 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.8248 [0.8117, 0.8380] | 0.9956 | 0.9966 |
| Hangul syllables (precomposed) | 2,269 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |
| Archaic Hangul (conjoining jamo) | 705 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.4114 | 0.3911 | 0.9627 |
| 002 | 3 | 0.4402 | 0.4233 | 0.9678 |
| 003 | 3 | 0.4412 | 0.4248 | 0.9684 |
| 004 | 1 | 0.4515 | 0.4436 | 0.9533 |
| 005 | 3 | 0.4369 | 0.4297 | 0.9544 |
| 006 | 3 | 0.4525 | 0.4309 | 0.9441 |
