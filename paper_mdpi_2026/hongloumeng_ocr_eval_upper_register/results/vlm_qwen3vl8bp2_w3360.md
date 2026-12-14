# Qwen3-VL-8B-Instruct p2 (w3360) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 5,954 (ignored records: 11); predicted characters: 20,265
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.2116 [0.0843, 0.7568] | 0.7169 | 0.6409 [0.6248, 0.7561] |
| bag_recall | 0.7202 [0.7024, 0.7376] | 0.7185 | 0.7299 [0.7193, 0.7401] |
| bag_f1 | 0.3271 [0.1507, 0.7444] | 0.7046 | 0.6486 [0.6271, 0.7462] |
| cer_seq | 2.7462 [0.2786, 7.7778] | 3.0551 | 1.2709 [0.2738, 3.3456] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.2116 | 0.7202 | 0.3271 [0.1507, 0.7444] | 0.9366 |
| unihan | 9,144 | 65 | 0.2148 | 0.7311 | 0.3320 [0.1529, 0.7556] | 0.9584 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.9366 [0.9257, 0.9466] | – | – |
| Hangul syllables (precomposed) | 2,269 | 0.6598 [0.6182, 0.6984] | – | – |
| Archaic Hangul (conjoining jamo) | 705 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.1771 | 0.6933 | 6.2426 |
| 002 | 3 | 0.7343 | 0.7356 | 0.2700 |
| 003 | 3 | 0.7396 | 0.7219 | 0.2845 |
| 004 | 1 | 0.7251 | 0.7237 | 0.2763 |
| 005 | 3 | 0.7658 | 0.7605 | 0.2446 |
| 006 | 3 | 0.7497 | 0.7447 | 0.3072 |
