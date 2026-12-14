# PaddleOCR ppocrv6 (w600) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 6,528
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.3258 [0.3155, 0.3371] | 0.3269 | 0.3302 [0.3219, 0.3397] |
| bag_recall | 0.1826 [0.1783, 0.1869] | 0.1822 | 0.1892 [0.1848, 0.1936] |
| bag_f1 | 0.2340 [0.2286, 0.2395] | 0.2335 | 0.2404 [0.2356, 0.2455] |
| cer_seq | 0.9707 [0.9689, 0.9726] | 0.9708 | 0.9689 [0.9673, 0.9706] |
| char_coverage | 0.9991 [0.9989, 0.9992] | 0.9991 | 0.9987 [0.9986, 0.9987] |
| vocab_coverage | 0.2547 [0.2515, 0.2578] | 0.2543 | 0.2560 [0.2531, 0.2589] |
| bag_recall_invocab | 0.7169 [0.7032, 0.7315] | 0.7157 | 0.7386 [0.7249, 0.7539] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.3258 | 0.1826 | 0.2340 [0.2286, 0.2395] | 0.7138 |
| unihan | 9,144 | 151 | 0.3490 | 0.1955 | 0.2506 [0.2449, 0.2563] | 0.7644 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.7138 [0.7002, 0.7281] | 0.9956 | 0.9966 |
| Hangul syllables (precomposed) | 6,794 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9995 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2182 | 0.1670 | 0.9731 |
| 002 | 3 | 0.2475 | 0.1952 | 0.9706 |
| 003 | 3 | 0.2548 | 0.1964 | 0.9709 |
| 004 | 1 | 0.2426 | 0.1918 | 0.9628 |
| 005 | 3 | 0.2377 | 0.1912 | 0.9688 |
| 006 | 3 | 0.2414 | 0.1934 | 0.9674 |
