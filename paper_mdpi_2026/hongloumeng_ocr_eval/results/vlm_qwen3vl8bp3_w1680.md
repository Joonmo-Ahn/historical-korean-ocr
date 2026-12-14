# Qwen3-VL-8B-Instruct p3 (w1680) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 81,290
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.0518 [0.0398, 0.0723] | 0.3108 | 0.1742 [0.1615, 0.3108] |
| bag_recall | 0.3612 [0.3334, 0.3847] | 0.3620 | 0.3639 [0.3320, 0.3914] |
| bag_f1 | 0.0906 [0.0716, 0.1210] | 0.2315 | 0.1653 [0.1462, 0.2545] |
| cer_seq | 6.8742 [5.0290, 8.7607] | 6.8365 | 6.3103 [4.6172, 8.0982] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.0518 | 0.3612 | 0.0906 [0.0716, 0.1210] | 0.8883 |
| unihan | 9,144 | 60 | 0.0525 | 0.3663 | 0.0918 [0.0725, 0.1228] | 0.9084 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.8883 [0.8347, 0.9268] | – | – |
| Hangul syllables (precomposed) | 6,794 | 0.2298 [0.2009, 0.2565] | – | – |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.0956 | 0.3636 | 6.5089 |
| 002 | 3 | 0.0748 | 0.2979 | 6.8523 |
| 003 | 3 | 0.1491 | 0.3857 | 4.1596 |
| 004 | 1 | 0.5085 | 0.3816 | 0.6321 |
| 005 | 3 | 0.0432 | 0.3231 | 13.7159 |
| 006 | 3 | 0.1205 | 0.4315 | 5.9932 |
