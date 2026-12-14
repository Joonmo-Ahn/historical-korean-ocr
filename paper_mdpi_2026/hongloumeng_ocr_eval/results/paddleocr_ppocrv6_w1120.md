# PaddleOCR ppocrv6 (w1120) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 6,757
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.4096 [0.3984, 0.4214] | 0.4129 | 0.4150 [0.4037, 0.4289] |
| bag_recall | 0.2376 [0.2339, 0.2410] | 0.2373 | 0.2401 [0.2372, 0.2427] |
| bag_f1 | 0.3007 [0.2963, 0.3049] | 0.3008 | 0.3042 [0.3009, 0.3073] |
| cer_seq | 0.9645 [0.9622, 0.9665] | 0.9646 | 0.9630 [0.9614, 0.9646] |
| char_coverage | 0.9961 [0.9937, 0.9974] | 0.9961 | 0.9914 [0.9904, 0.9919] |
| vocab_coverage | 0.2547 [0.2515, 0.2578] | 0.2543 | 0.2560 [0.2531, 0.2589] |
| bag_recall_invocab | 0.9329 [0.9267, 0.9392] | 0.9326 | 0.9378 [0.9324, 0.9432] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.4096 | 0.2376 | 0.3007 [0.2963, 0.3049] | 0.9289 |
| unihan | 9,144 | 68 | 0.4197 | 0.2434 | 0.3081 [0.3040, 0.3119] | 0.9517 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.9289 [0.9221, 0.9356] | 0.9956 | 0.9966 |
| Hangul syllables (precomposed) | 6,794 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9960 |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9957 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2903 | 0.2299 | 0.9660 |
| 002 | 3 | 0.3126 | 0.2517 | 0.9664 |
| 003 | 3 | 0.3088 | 0.2416 | 0.9671 |
| 004 | 1 | 0.2980 | 0.2368 | 0.9569 |
| 005 | 3 | 0.3055 | 0.2399 | 0.9636 |
| 006 | 3 | 0.3098 | 0.2408 | 0.9579 |
