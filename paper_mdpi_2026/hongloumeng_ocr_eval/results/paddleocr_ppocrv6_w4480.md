# PaddleOCR ppocrv6 (w4480) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 4,986
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.4204 [0.3972, 0.4428] | 0.4188 | 0.4297 [0.4126, 0.4462] |
| bag_recall | 0.1799 [0.1684, 0.1916] | 0.1801 | 0.1967 [0.1860, 0.2073] |
| bag_f1 | 0.2520 [0.2368, 0.2672] | 0.2509 | 0.2693 [0.2561, 0.2821] |
| cer_seq | 0.9581 [0.9551, 0.9611] | 0.9581 | 0.9563 [0.9544, 0.9581] |
| char_coverage | 0.9955 [0.9924, 0.9974] | 0.9955 | 0.9911 [0.9899, 0.9918] |
| vocab_coverage | 0.2547 [0.2515, 0.2578] | 0.2543 | 0.2560 [0.2531, 0.2589] |
| bag_recall_invocab | 0.7064 [0.6593, 0.7544] | 0.7084 | 0.7686 [0.7247, 0.8132] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.4204 | 0.1799 | 0.2520 [0.2368, 0.2672] | 0.7034 |
| unihan | 9,144 | 54 | 0.4312 | 0.1845 | 0.2585 [0.2427, 0.2741] | 0.7215 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.7034 [0.6573, 0.7501] | 0.9956 | 0.9936 |
| Hangul syllables (precomposed) | 6,794 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9962 |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9963 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2160 | 0.1487 | 0.9626 |
| 002 | 3 | 0.2447 | 0.1742 | 0.9616 |
| 003 | 3 | 0.2747 | 0.2022 | 0.9522 |
| 004 | 1 | 0.2979 | 0.2250 | 0.9569 |
| 005 | 3 | 0.2790 | 0.2074 | 0.9506 |
| 006 | 3 | 0.3037 | 0.2225 | 0.9539 |
