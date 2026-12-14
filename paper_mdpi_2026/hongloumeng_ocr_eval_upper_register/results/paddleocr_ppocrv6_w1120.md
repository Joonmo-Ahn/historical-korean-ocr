# PaddleOCR ppocrv6 (w1120) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 5,954 (ignored records: 11); predicted characters: 5,626
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.4938 [0.4871, 0.5007] | 0.4940 | 0.4970 [0.4925, 0.5019] |
| bag_recall | 0.4666 [0.4630, 0.4700] | 0.4665 | 0.4688 [0.4660, 0.4716] |
| bag_f1 | 0.4798 [0.4750, 0.4845] | 0.4798 | 0.4824 [0.4790, 0.4860] |
| cer_seq | 0.9610 [0.9550, 0.9668] | 0.9614 | 0.9559 [0.9504, 0.9614] |
| char_coverage | 0.9983 [0.9983, 0.9984] | 0.9983 | 0.9974 [0.9973, 0.9975] |
| vocab_coverage | 0.4983 [0.4974, 0.4992] | 0.4984 | 0.4989 [0.4982, 0.4998] |
| bag_recall_invocab | 0.9363 [0.9291, 0.9428] | 0.9360 | 0.9395 [0.9343, 0.9448] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.4938 | 0.4666 | 0.4798 [0.4750, 0.4845] | 0.9322 |
| unihan | 9,144 | 70 | 0.5062 | 0.4783 | 0.4919 [0.4873, 0.4966] | 0.9557 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.9322 [0.9249, 0.9391] | 0.9956 | 0.9966 |
| Hangul syllables (precomposed) | 2,269 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |
| Archaic Hangul (conjoining jamo) | 705 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.4734 | 0.4621 | 0.9712 |
| 002 | 3 | 0.4799 | 0.4633 | 0.9622 |
| 003 | 3 | 0.4864 | 0.4741 | 0.9684 |
| 004 | 1 | 0.4811 | 0.4708 | 0.9494 |
| 005 | 3 | 0.4788 | 0.4715 | 0.9518 |
| 006 | 3 | 0.4948 | 0.4707 | 0.9322 |
