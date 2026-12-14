# Qwen3-VL-8B-Instruct p1 (w4352) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 55,756
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.0975 [0.0669, 0.1618] | 0.4042 | 0.0930 [0.0684, 0.3267] |
| bag_recall | 0.4667 [0.4230, 0.5010] | 0.4678 | 0.4667 [0.4359, 0.4965] |
| bag_f1 | 0.1613 [0.1157, 0.2432] | 0.3692 | 0.1509 [0.1158, 0.3095] |
| cer_seq | 4.5280 [2.7903, 6.2772] | 4.4692 | 5.9065 [4.1218, 7.6305] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.0975 | 0.4667 | 0.1613 [0.1157, 0.2432] | 0.8490 |
| unihan | 9,144 | 54 | 0.0985 | 0.4714 | 0.1630 [0.1169, 0.2455] | 0.8671 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.8490 [0.7589, 0.9192] | – | – |
| Hangul syllables (precomposed) | 6,794 | 0.4280 [0.3875, 0.4650] | – | – |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2464 | 0.4934 | 2.6649 |
| 002 | 3 | 0.1826 | 0.4366 | 3.6889 |
| 003 | 3 | 0.1005 | 0.4173 | 7.0988 |
| 004 | 1 | 0.0918 | 0.5519 | 10.5264 |
| 005 | 3 | 0.1865 | 0.4707 | 3.9941 |
| 006 | 3 | 0.0976 | 0.4301 | 7.4661 |
