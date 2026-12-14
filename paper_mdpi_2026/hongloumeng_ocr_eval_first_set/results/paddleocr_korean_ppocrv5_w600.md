# PaddleOCR korean (w600) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 2,684
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.4981 [0.4810, 0.5176] | 0.5010 | 0.4981 [0.4810, 0.5176] |
| bag_recall | 0.2720 [0.2443, 0.2984] | 0.2726 | 0.2720 [0.2443, 0.2984] |
| bag_f1 | 0.3519 [0.3283, 0.3731] | 0.3503 | 0.3519 [0.3283, 0.3731] |
| cer_seq | 0.9306 [0.9250, 0.9363] | 0.9304 | 0.9306 [0.9250, 0.9363] |
| char_coverage | 0.9894 [0.9776, 0.9984] | 0.9896 | 0.9894 [0.9776, 0.9984] |
| vocab_coverage | 0.5917 [0.5850, 0.5976] | 0.5917 | 0.5917 [0.5850, 0.5976] |
| bag_recall_invocab | 0.4598 [0.4125, 0.5040] | 0.4608 | 0.4598 [0.4125, 0.5040] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.4981 | 0.2720 | 0.3519 [0.3283, 0.3731] | 0.0000 |
| unihan | 9,144 | 0 | 0.4981 | 0.2720 | 0.3519 [0.3283, 0.3731] | 0.0000 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9773 |
| Hangul syllables (precomposed) | 2,908 | 0.4598 [0.4125, 0.5040] | 1.0000 | 0.9924 |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9974 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.3519 | 0.2720 | 0.9306 |
