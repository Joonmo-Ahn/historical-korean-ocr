# PaddleOCR ppocrv6 (w3360) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 5,101
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.4278 [0.4061, 0.4478] | 0.4222 | 0.4353 [0.4141, 0.4529] |
| bag_recall | 0.1873 [0.1719, 0.2024] | 0.1871 | 0.2051 [0.1915, 0.2182] |
| bag_f1 | 0.2605 [0.2421, 0.2785] | 0.2577 | 0.2782 [0.2613, 0.2935] |
| cer_seq | 0.9552 [0.9520, 0.9583] | 0.9552 | 0.9543 [0.9522, 0.9565] |
| char_coverage | 0.9991 [0.9991, 0.9992] | 0.9991 | 0.9987 [0.9987, 0.9987] |
| vocab_coverage | 0.2547 [0.2515, 0.2578] | 0.2543 | 0.2560 [0.2531, 0.2589] |
| bag_recall_invocab | 0.7354 [0.6756, 0.7945] | 0.7348 | 0.8008 [0.7493, 0.8492] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.4278 | 0.1873 | 0.2605 [0.2421, 0.2785] | 0.7322 |
| unihan | 9,144 | 57 | 0.4389 | 0.1922 | 0.2673 [0.2489, 0.2851] | 0.7513 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.7322 [0.6727, 0.7911] | 0.9956 | 0.9966 |
| Hangul syllables (precomposed) | 6,794 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2176 | 0.1495 | 0.9587 |
| 002 | 3 | 0.2637 | 0.1940 | 0.9592 |
| 003 | 3 | 0.2696 | 0.1957 | 0.9496 |
| 004 | 1 | 0.2920 | 0.2211 | 0.9589 |
| 005 | 3 | 0.3103 | 0.2367 | 0.9408 |
| 006 | 3 | 0.3157 | 0.2334 | 0.9586 |
