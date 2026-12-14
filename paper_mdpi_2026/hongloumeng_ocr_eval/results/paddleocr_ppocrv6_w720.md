# PaddleOCR ppocrv6 (w720) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 6,786
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.3621 [0.3507, 0.3742] | 0.3644 | 0.3622 [0.3517, 0.3747] |
| bag_recall | 0.2109 [0.2058, 0.2162] | 0.2103 | 0.2176 [0.2131, 0.2220] |
| bag_f1 | 0.2665 [0.2606, 0.2727] | 0.2660 | 0.2716 [0.2672, 0.2766] |
| cer_seq | 0.9670 [0.9652, 0.9689] | 0.9671 | 0.9651 [0.9635, 0.9668] |
| char_coverage | 0.9991 [0.9991, 0.9992] | 0.9991 | 0.9987 [0.9987, 0.9987] |
| vocab_coverage | 0.2547 [0.2515, 0.2578] | 0.2543 | 0.2560 [0.2531, 0.2589] |
| bag_recall_invocab | 0.8281 [0.8137, 0.8425] | 0.8259 | 0.8496 [0.8378, 0.8610] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.3621 | 0.2109 | 0.2665 [0.2606, 0.2727] | 0.8245 |
| unihan | 9,144 | 128 | 0.3809 | 0.2219 | 0.2804 [0.2745, 0.2865] | 0.8674 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.8245 [0.8101, 0.8389] | 0.9956 | 0.9966 |
| Hangul syllables (precomposed) | 6,794 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2520 | 0.1957 | 0.9697 |
| 002 | 3 | 0.2855 | 0.2294 | 0.9676 |
| 003 | 3 | 0.2767 | 0.2164 | 0.9671 |
| 004 | 1 | 0.2673 | 0.2231 | 0.9589 |
| 005 | 3 | 0.2691 | 0.2211 | 0.9662 |
| 006 | 3 | 0.2787 | 0.2198 | 0.9613 |
