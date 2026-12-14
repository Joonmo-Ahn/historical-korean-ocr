# PaddleOCR korean (w960) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 1,798
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.5445 [0.5197, 0.5668] | 0.5438 | 0.5445 [0.5197, 0.5668] |
| bag_recall | 0.1992 [0.1862, 0.2125] | 0.1990 | 0.1992 [0.1862, 0.2125] |
| bag_f1 | 0.2917 [0.2755, 0.3067] | 0.2908 | 0.2917 [0.2755, 0.3067] |
| cer_seq | 0.9375 [0.9317, 0.9429] | 0.9377 | 0.9375 [0.9317, 0.9429] |
| char_coverage | 1.0000 [1.0000, 1.0000] | 1.0000 | 1.0000 [1.0000, 1.0000] |
| vocab_coverage | 0.5917 [0.5850, 0.5976] | 0.5917 | 0.5917 [0.5850, 0.5976] |
| bag_recall_invocab | 0.3367 [0.3137, 0.3606] | 0.3366 | 0.3367 [0.3137, 0.3606] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.5445 | 0.1992 | 0.2917 [0.2755, 0.3067] | 0.0000 |
| unihan | 9,144 | 0 | 0.5445 | 0.1992 | 0.2917 [0.2755, 0.3067] | 0.0000 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |
| Hangul syllables (precomposed) | 2,908 | 0.3367 [0.3137, 0.3606] | 1.0000 | 1.0000 |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2917 | 0.1992 | 0.9375 |
