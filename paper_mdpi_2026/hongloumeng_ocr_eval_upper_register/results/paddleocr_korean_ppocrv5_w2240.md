# PaddleOCR korean (w2240) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 5,954 (ignored records: 11); predicted characters: 2,801
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.5352 [0.5169, 0.5538] | 0.5337 | 0.5460 [0.5287, 0.5656] |
| bag_recall | 0.2518 [0.2369, 0.2647] | 0.2506 | 0.2698 [0.2564, 0.2828] |
| bag_f1 | 0.3424 [0.3266, 0.3562] | 0.3386 | 0.3602 [0.3460, 0.3728] |
| cer_seq | 0.9281 [0.9239, 0.9327] | 0.9279 | 0.9228 [0.9198, 0.9258] |
| char_coverage | 0.9978 [0.9968, 0.9984] | 0.9977 | 0.9972 [0.9968, 0.9975] |
| vocab_coverage | 0.3811 [0.3733, 0.3883] | 0.3817 | 0.3689 [0.3616, 0.3757] |
| bag_recall_invocab | 0.6606 [0.6222, 0.6948] | 0.6648 | 0.7363 [0.7027, 0.7696] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.5352 | 0.2518 | 0.3424 [0.3266, 0.3562] | 0.0000 |
| unihan | 9,144 | 0 | 0.5352 | 0.2518 | 0.3424 [0.3266, 0.3562] | 0.0000 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9963 |
| Hangul syllables (precomposed) | 2,269 | 0.6606 [0.6222, 0.6948] | 1.0000 | 0.9991 |
| Archaic Hangul (conjoining jamo) | 705 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2929 | 0.2057 | 0.9298 |
| 002 | 3 | 0.3722 | 0.2911 | 0.9322 |
| 003 | 3 | 0.3847 | 0.2933 | 0.9254 |
| 004 | 1 | 0.3708 | 0.2763 | 0.8872 |
| 005 | 3 | 0.3997 | 0.3067 | 0.9303 |
| 006 | 3 | 0.3410 | 0.2460 | 0.9322 |
