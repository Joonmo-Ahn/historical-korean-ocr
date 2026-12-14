# PaddleOCR korean (w600) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 6,700
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.4961 [0.4822, 0.5093] | 0.4979 | 0.4914 [0.4785, 0.5038] |
| bag_recall | 0.2853 [0.2697, 0.3001] | 0.2844 | 0.2876 [0.2741, 0.3000] |
| bag_f1 | 0.3623 [0.3481, 0.3752] | 0.3598 | 0.3623 [0.3491, 0.3738] |
| cer_seq | 0.9282 [0.9256, 0.9309] | 0.9281 | 0.9257 [0.9241, 0.9272] |
| char_coverage | 0.9906 [0.9840, 0.9962] | 0.9906 | 0.9878 [0.9820, 0.9923] |
| vocab_coverage | 0.5831 [0.5766, 0.5899] | 0.5834 | 0.5783 [0.5712, 0.5860] |
| bag_recall_invocab | 0.4893 [0.4621, 0.5147] | 0.4880 | 0.4975 [0.4738, 0.5199] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.4961 | 0.2853 | 0.3623 [0.3481, 0.3752] | 0.0000 |
| unihan | 9,144 | 0 | 0.4961 | 0.2853 | 0.3623 [0.3481, 0.3752] | 0.0000 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9822 |
| Hangul syllables (precomposed) | 6,794 | 0.4893 [0.4621, 0.5147] | 1.0000 | 0.9931 |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9947 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.3519 | 0.2720 | 0.9306 |
| 002 | 3 | 0.4091 | 0.3447 | 0.9243 |
| 003 | 3 | 0.3543 | 0.2817 | 0.9276 |
| 004 | 1 | 0.3399 | 0.2701 | 0.9139 |
| 005 | 3 | 0.3507 | 0.2731 | 0.9330 |
| 006 | 3 | 0.3679 | 0.2843 | 0.9247 |
