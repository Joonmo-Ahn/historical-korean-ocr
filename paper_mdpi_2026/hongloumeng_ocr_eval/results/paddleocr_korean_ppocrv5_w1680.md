# PaddleOCR korean (w1680) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 4,109
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.5169 [0.4975, 0.5375] | 0.5149 | 0.5181 [0.4997, 0.5372] |
| bag_recall | 0.1823 [0.1736, 0.1912] | 0.1816 | 0.1801 [0.1720, 0.1880] |
| bag_f1 | 0.2695 [0.2578, 0.2814] | 0.2680 | 0.2668 [0.2558, 0.2777] |
| cer_seq | 0.9392 [0.9349, 0.9435] | 0.9393 | 0.9381 [0.9346, 0.9420] |
| char_coverage | 0.9975 [0.9973, 0.9976] | 0.9975 | 0.9928 [0.9927, 0.9928] |
| vocab_coverage | 0.5831 [0.5766, 0.5899] | 0.5834 | 0.5783 [0.5712, 0.5860] |
| bag_recall_invocab | 0.3126 [0.2976, 0.3283] | 0.3116 | 0.3113 [0.2974, 0.3260] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.5169 | 0.1823 | 0.2695 [0.2578, 0.2814] | 0.0000 |
| unihan | 9,144 | 0 | 0.5169 | 0.1823 | 0.2695 [0.2578, 0.2814] | 0.0000 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9963 |
| Hangul syllables (precomposed) | 6,794 | 0.3126 [0.2976, 0.3283] | 1.0000 | 0.9978 |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9984 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2612 | 0.1756 | 0.9396 |
| 002 | 3 | 0.2856 | 0.1964 | 0.9417 |
| 003 | 3 | 0.2969 | 0.2035 | 0.9309 |
| 004 | 1 | 0.2232 | 0.1429 | 0.9295 |
| 005 | 3 | 0.2770 | 0.1886 | 0.9402 |
| 006 | 3 | 0.2572 | 0.1737 | 0.9464 |
