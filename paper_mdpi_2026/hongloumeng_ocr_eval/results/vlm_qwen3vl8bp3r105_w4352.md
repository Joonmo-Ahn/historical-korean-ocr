# Qwen3-VL-8B-Instruct p3 rp1.05 (w4352) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 68,348
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.0886 [0.0652, 0.1299] | 0.3150 | 0.0956 [0.0704, 0.3034] |
| bag_recall | 0.5200 [0.4743, 0.5530] | 0.5191 | 0.5220 [0.4934, 0.5472] |
| bag_f1 | 0.1515 [0.1153, 0.2090] | 0.3202 | 0.1591 [0.1222, 0.3226] |
| cer_seq | 5.4943 [3.7451, 7.3681] | 5.5072 | 6.0868 [4.5366, 7.8036] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.0886 | 0.5200 | 0.1515 [0.1153, 0.2090] | 0.8973 |
| unihan | 9,144 | 59 | 0.0895 | 0.5250 | 0.1529 [0.1164, 0.2107] | 0.9171 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.8973 [0.8214, 0.9399] | – | – |
| Hangul syllables (precomposed) | 6,794 | 0.4981 [0.4502, 0.5398] | – | – |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.1473 | 0.5137 | 5.5685 |
| 002 | 3 | 0.2257 | 0.5598 | 3.6276 |
| 003 | 3 | 0.1985 | 0.5239 | 3.9916 |
| 004 | 1 | 0.0873 | 0.5264 | 10.6086 |
| 005 | 3 | 0.2040 | 0.5442 | 3.8953 |
| 006 | 3 | 0.0917 | 0.4640 | 8.8290 |
