# PaddleOCR korean (w720) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 2,217
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.5413 [0.5128, 0.5673] | 0.5428 | 0.5413 [0.5128, 0.5673] |
| bag_recall | 0.2442 [0.2229, 0.2671] | 0.2443 | 0.2442 [0.2229, 0.2671] |
| bag_f1 | 0.3365 [0.3128, 0.3600] | 0.3358 | 0.3365 [0.3128, 0.3600] |
| cer_seq | 0.9280 [0.9219, 0.9342] | 0.9278 | 0.9280 [0.9219, 0.9342] |
| char_coverage | 0.9854 [0.9763, 0.9937] | 0.9851 | 0.9854 [0.9763, 0.9937] |
| vocab_coverage | 0.5917 [0.5850, 0.5976] | 0.5917 | 0.5917 [0.5850, 0.5976] |
| bag_recall_invocab | 0.4127 [0.3773, 0.4501] | 0.4128 | 0.4127 [0.3773, 0.4501] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.5413 | 0.2442 | 0.3365 [0.3128, 0.3600] | 0.0000 |
| unihan | 9,144 | 0 | 0.5413 | 0.2442 | 0.3365 [0.3128, 0.3600] | 0.0000 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9627 |
| Hangul syllables (precomposed) | 2,908 | 0.4127 [0.3773, 0.4501] | 1.0000 | 0.9924 |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9948 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.3365 | 0.2442 | 0.9280 |
