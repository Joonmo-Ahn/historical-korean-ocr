# PaddleOCR korean (w1400) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 3,995
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.5324 [0.5138, 0.5509] | 0.5303 | 0.5471 [0.5319, 0.5617] |
| bag_recall | 0.1826 [0.1749, 0.1902] | 0.1818 | 0.1893 [0.1825, 0.1961] |
| bag_f1 | 0.2719 [0.2615, 0.2821] | 0.2704 | 0.2812 [0.2718, 0.2903] |
| cer_seq | 0.9393 [0.9354, 0.9430] | 0.9395 | 0.9361 [0.9332, 0.9391] |
| char_coverage | 0.9955 [0.9911, 0.9991] | 0.9954 | 0.9972 [0.9955, 0.9987] |
| vocab_coverage | 0.5831 [0.5766, 0.5899] | 0.5834 | 0.5783 [0.5712, 0.5860] |
| bag_recall_invocab | 0.3131 [0.2992, 0.3275] | 0.3122 | 0.3277 [0.3156, 0.3409] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.5324 | 0.1826 | 0.2719 [0.2615, 0.2821] | 0.0000 |
| unihan | 9,144 | 0 | 0.5324 | 0.1826 | 0.2719 [0.2615, 0.2821] | 0.0000 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9923 |
| Hangul syllables (precomposed) | 6,794 | 0.3131 [0.2992, 0.3275] | 1.0000 | 0.9966 |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9963 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2546 | 0.1707 | 0.9422 |
| 002 | 3 | 0.2992 | 0.2024 | 0.9405 |
| 003 | 3 | 0.2834 | 0.1925 | 0.9302 |
| 004 | 1 | 0.3037 | 0.2074 | 0.9198 |
| 005 | 3 | 0.2825 | 0.1886 | 0.9395 |
| 006 | 3 | 0.2639 | 0.1744 | 0.9444 |
