# PaddleOCR korean (w1680) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 1,694
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.5094 [0.4760, 0.5440] | 0.5086 | 0.5094 [0.4760, 0.5440] |
| bag_recall | 0.1756 [0.1616, 0.1911] | 0.1755 | 0.1756 [0.1616, 0.1911] |
| bag_f1 | 0.2612 [0.2416, 0.2815] | 0.2604 | 0.2612 [0.2416, 0.2815] |
| cer_seq | 0.9396 [0.9315, 0.9469] | 0.9395 | 0.9396 [0.9315, 0.9469] |
| char_coverage | 0.9998 [0.9994, 1.0000] | 0.9998 | 0.9998 [0.9994, 1.0000] |
| vocab_coverage | 0.5917 [0.5850, 0.5976] | 0.5917 | 0.5917 [0.5850, 0.5976] |
| bag_recall_invocab | 0.2968 [0.2718, 0.3239] | 0.2968 | 0.2968 [0.2718, 0.3239] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.5094 | 0.1756 | 0.2612 [0.2416, 0.2815] | 0.0000 |
| unihan | 9,144 | 0 | 0.5094 | 0.1756 | 0.2612 [0.2416, 0.2815] | 0.0000 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9992 |
| Hangul syllables (precomposed) | 2,908 | 0.2968 [0.2718, 0.3239] | 1.0000 | 1.0000 |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2612 | 0.1756 | 0.9396 |
