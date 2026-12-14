# PaddleOCR korean (w0) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 1,303
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.4290 [0.3686, 0.4757] | 0.4030 | 0.4290 [0.3686, 0.4757] |
| bag_recall | 0.1137 [0.0784, 0.1527] | 0.1135 | 0.1137 [0.0784, 0.1527] |
| bag_f1 | 0.1798 [0.1293, 0.2305] | 0.1735 | 0.1798 [0.1293, 0.2305] |
| cer_seq | 0.9514 [0.9376, 0.9643] | 0.9514 | 0.9514 [0.9376, 0.9643] |
| char_coverage | 0.9882 [0.9812, 0.9949] | 0.9883 | 0.9882 [0.9812, 0.9949] |
| vocab_coverage | 0.5917 [0.5850, 0.5976] | 0.5917 | 0.5917 [0.5850, 0.5976] |
| bag_recall_invocab | 0.1922 [0.1314, 0.2597] | 0.1929 | 0.1922 [0.1314, 0.2597] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.4290 | 0.1137 | 0.1798 [0.1293, 0.2305] | 0.0000 |
| unihan | 9,144 | 0 | 0.4290 | 0.1137 | 0.1798 [0.1293, 0.2305] | 0.0000 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9846 |
| Hangul syllables (precomposed) | 2,908 | 0.1922 [0.1314, 0.2597] | 1.0000 | 0.9893 |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9897 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.1798 | 0.1137 | 0.9514 |
