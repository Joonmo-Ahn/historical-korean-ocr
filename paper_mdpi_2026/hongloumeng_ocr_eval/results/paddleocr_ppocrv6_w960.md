# PaddleOCR ppocrv6 (w960) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 6,635
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.4119 [0.3977, 0.4272] | 0.4158 | 0.4088 [0.3964, 0.4231] |
| bag_recall | 0.2346 [0.2304, 0.2385] | 0.2343 | 0.2371 [0.2333, 0.2406] |
| bag_f1 | 0.2989 [0.2929, 0.3047] | 0.2991 | 0.3000 [0.2955, 0.3045] |
| cer_seq | 0.9651 [0.9625, 0.9674] | 0.9652 | 0.9637 [0.9618, 0.9657] |
| char_coverage | 0.9973 [0.9973, 0.9974] | 0.9974 | 0.9918 [0.9918, 0.9919] |
| vocab_coverage | 0.2547 [0.2515, 0.2578] | 0.2543 | 0.2560 [0.2531, 0.2589] |
| bag_recall_invocab | 0.9211 [0.9125, 0.9299] | 0.9207 | 0.9260 [0.9179, 0.9346] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.4119 | 0.2346 | 0.2989 [0.2929, 0.3047] | 0.9171 |
| unihan | 9,144 | 79 | 0.4238 | 0.2414 | 0.3076 [0.3018, 0.3128] | 0.9436 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.9171 [0.9082, 0.9259] | 0.9956 | 0.9966 |
| Hangul syllables (precomposed) | 6,794 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9975 |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9979 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2912 | 0.2267 | 0.9668 |
| 002 | 3 | 0.3111 | 0.2480 | 0.9664 |
| 003 | 3 | 0.3071 | 0.2397 | 0.9664 |
| 004 | 1 | 0.2847 | 0.2329 | 0.9589 |
| 005 | 3 | 0.3038 | 0.2386 | 0.9629 |
| 006 | 3 | 0.3020 | 0.2368 | 0.9607 |
