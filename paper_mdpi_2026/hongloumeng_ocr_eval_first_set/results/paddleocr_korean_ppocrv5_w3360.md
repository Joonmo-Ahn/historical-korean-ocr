# PaddleOCR korean (w3360) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 1,255
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.4414 [0.3704, 0.5043] | 0.4387 | 0.4414 [0.3704, 0.5043] |
| bag_recall | 0.1127 [0.0922, 0.1328] | 0.1127 | 0.1127 [0.0922, 0.1328] |
| bag_f1 | 0.1796 [0.1485, 0.2095] | 0.1787 | 0.1796 [0.1485, 0.2095] |
| cer_seq | 0.9516 [0.9453, 0.9580] | 0.9516 | 0.9516 [0.9453, 0.9580] |
| char_coverage | 0.9982 [0.9944, 1.0000] | 0.9982 | 0.9982 [0.9944, 1.0000] |
| vocab_coverage | 0.5917 [0.5850, 0.5976] | 0.5917 | 0.5917 [0.5850, 0.5976] |
| bag_recall_invocab | 0.1905 [0.1561, 0.2251] | 0.1906 | 0.1905 [0.1561, 0.2251] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.4414 | 0.1127 | 0.1796 [0.1485, 0.2095] | 0.0000 |
| unihan | 9,144 | 0 | 0.4414 | 0.1127 | 0.1796 [0.1485, 0.2095] | 0.0000 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9992 |
| Hangul syllables (precomposed) | 2,908 | 0.1905 [0.1561, 0.2251] | 1.0000 | 0.9972 |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.1796 | 0.1127 | 0.9516 |
