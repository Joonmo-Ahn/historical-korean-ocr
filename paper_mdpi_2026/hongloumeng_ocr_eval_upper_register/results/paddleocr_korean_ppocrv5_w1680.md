# PaddleOCR korean (w1680) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 5,954 (ignored records: 11); predicted characters: 3,096
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.5423 [0.5244, 0.5592] | 0.5427 | 0.5518 [0.5321, 0.5712] |
| bag_recall | 0.2820 [0.2739, 0.2895] | 0.2813 | 0.2866 [0.2792, 0.2932] |
| bag_f1 | 0.3710 [0.3604, 0.3808] | 0.3702 | 0.3770 [0.3665, 0.3866] |
| cer_seq | 0.9279 [0.9233, 0.9326] | 0.9281 | 0.9255 [0.9207, 0.9305] |
| char_coverage | 0.9983 [0.9983, 0.9984] | 0.9983 | 0.9974 [0.9973, 0.9975] |
| vocab_coverage | 0.3811 [0.3733, 0.3883] | 0.3817 | 0.3689 [0.3616, 0.3757] |
| bag_recall_invocab | 0.7400 [0.7185, 0.7603] | 0.7417 | 0.7794 [0.7653, 0.7943] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.5423 | 0.2820 | 0.3710 [0.3604, 0.3808] | 0.0000 |
| unihan | 9,144 | 0 | 0.5423 | 0.2820 | 0.3710 [0.3604, 0.3808] | 0.0000 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9966 |
| Hangul syllables (precomposed) | 2,269 | 0.7400 [0.7185, 0.7603] | 1.0000 | 1.0000 |
| Archaic Hangul (conjoining jamo) | 705 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.3552 | 0.2682 | 0.9294 |
| 002 | 3 | 0.3839 | 0.3011 | 0.9256 |
| 003 | 3 | 0.3795 | 0.2908 | 0.9254 |
| 004 | 1 | 0.3792 | 0.2840 | 0.9105 |
| 005 | 3 | 0.4043 | 0.3067 | 0.9341 |
| 006 | 3 | 0.3601 | 0.2686 | 0.9282 |
