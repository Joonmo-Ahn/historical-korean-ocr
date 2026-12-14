# PaddleOCR ppocrv6 (w2240) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 5,872
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.4346 [0.4198, 0.4478] | 0.4336 | 0.4309 [0.4209, 0.4403] |
| bag_recall | 0.2190 [0.2062, 0.2311] | 0.2185 | 0.2219 [0.2135, 0.2293] |
| bag_f1 | 0.2913 [0.2773, 0.3037] | 0.2897 | 0.2928 [0.2839, 0.3003] |
| cer_seq | 0.9555 [0.9521, 0.9585] | 0.9555 | 0.9541 [0.9515, 0.9567] |
| char_coverage | 0.9983 [0.9965, 0.9992] | 0.9983 | 0.9983 [0.9977, 0.9987] |
| vocab_coverage | 0.2547 [0.2515, 0.2578] | 0.2543 | 0.2560 [0.2531, 0.2589] |
| bag_recall_invocab | 0.8601 [0.8162, 0.9010] | 0.8566 | 0.8658 [0.8378, 0.8901] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.4346 | 0.2190 | 0.2913 [0.2773, 0.3037] | 0.8564 |
| unihan | 9,144 | 53 | 0.4436 | 0.2236 | 0.2973 [0.2836, 0.3094] | 0.8742 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.8564 [0.8125, 0.8972] | 0.9956 | 0.9966 |
| Hangul syllables (precomposed) | 6,794 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9988 |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9989 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2676 | 0.1980 | 0.9577 |
| 002 | 3 | 0.3121 | 0.2378 | 0.9598 |
| 003 | 3 | 0.3177 | 0.2435 | 0.9503 |
| 004 | 1 | 0.2311 | 0.1761 | 0.9511 |
| 005 | 3 | 0.3037 | 0.2308 | 0.9447 |
| 006 | 3 | 0.3249 | 0.2449 | 0.9613 |
