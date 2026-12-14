# PaddleOCR ppocrv6 (w1680) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 6,096
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.4534 [0.4437, 0.4640] | 0.4545 | 0.4553 [0.4498, 0.4615] |
| bag_recall | 0.2372 [0.2306, 0.2429] | 0.2370 | 0.2407 [0.2370, 0.2441] |
| bag_f1 | 0.3115 [0.3041, 0.3182] | 0.3112 | 0.3147 [0.3109, 0.3185] |
| cer_seq | 0.9578 [0.9547, 0.9607] | 0.9577 | 0.9570 [0.9550, 0.9590] |
| char_coverage | 0.9954 [0.9914, 0.9974] | 0.9953 | 0.9911 [0.9895, 0.9919] |
| vocab_coverage | 0.2547 [0.2515, 0.2578] | 0.2543 | 0.2560 [0.2531, 0.2589] |
| bag_recall_invocab | 0.9316 [0.9098, 0.9487] | 0.9313 | 0.9399 [0.9304, 0.9482] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.4534 | 0.2372 | 0.3115 [0.3041, 0.3182] | 0.9275 |
| unihan | 9,144 | 60 | 0.4633 | 0.2424 | 0.3183 [0.3111, 0.3247] | 0.9477 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.9275 [0.9060, 0.9447] | 0.9956 | 0.9966 |
| Hangul syllables (precomposed) | 6,794 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9948 |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9952 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2986 | 0.2267 | 0.9589 |
| 002 | 3 | 0.3268 | 0.2511 | 0.9652 |
| 003 | 3 | 0.3169 | 0.2435 | 0.9483 |
| 004 | 1 | 0.2989 | 0.2348 | 0.9550 |
| 005 | 3 | 0.3193 | 0.2445 | 0.9558 |
| 006 | 3 | 0.3279 | 0.2436 | 0.9586 |
