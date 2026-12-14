# PaddleOCR ppocrv6 (w960) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 5,954 (ignored records: 11); predicted characters: 5,600
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.4875 [0.4808, 0.4944] | 0.4878 | 0.4902 [0.4858, 0.4949] |
| bag_recall | 0.4585 [0.4546, 0.4623] | 0.4586 | 0.4615 [0.4580, 0.4650] |
| bag_f1 | 0.4726 [0.4675, 0.4774] | 0.4726 | 0.4754 [0.4716, 0.4792] |
| cer_seq | 0.9625 [0.9573, 0.9676] | 0.9629 | 0.9584 [0.9541, 0.9629] |
| char_coverage | 0.9983 [0.9983, 0.9984] | 0.9983 | 0.9974 [0.9973, 0.9975] |
| vocab_coverage | 0.4983 [0.4974, 0.4992] | 0.4984 | 0.4989 [0.4982, 0.4998] |
| bag_recall_invocab | 0.9201 [0.9126, 0.9274] | 0.9200 | 0.9250 [0.9185, 0.9314] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.4875 | 0.4585 | 0.4726 [0.4675, 0.4774] | 0.9161 |
| unihan | 9,144 | 84 | 0.5025 | 0.4726 | 0.4871 [0.4828, 0.4915] | 0.9443 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.9161 [0.9081, 0.9238] | 0.9956 | 0.9966 |
| Hangul syllables (precomposed) | 2,269 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |
| Archaic Hangul (conjoining jamo) | 705 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.4665 | 0.4531 | 0.9708 |
| 002 | 3 | 0.4698 | 0.4533 | 0.9633 |
| 003 | 3 | 0.4811 | 0.4678 | 0.9709 |
| 004 | 1 | 0.4771 | 0.4669 | 0.9533 |
| 005 | 3 | 0.4745 | 0.4651 | 0.9518 |
| 006 | 3 | 0.4833 | 0.4628 | 0.9402 |
