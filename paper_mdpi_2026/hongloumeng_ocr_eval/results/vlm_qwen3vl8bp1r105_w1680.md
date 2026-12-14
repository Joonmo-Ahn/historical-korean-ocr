# Qwen3-VL-8B-Instruct p1 rp1.05 (w1680) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 73,357
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.0596 [0.0455, 0.0854] | 0.3198 | 0.0597 [0.0468, 0.2847] |
| bag_recall | 0.3753 [0.3531, 0.3958] | 0.3754 | 0.3842 [0.3582, 0.4080] |
| bag_f1 | 0.1029 [0.0809, 0.1395] | 0.2394 | 0.1023 [0.0827, 0.2224] |
| cer_seq | 6.1831 [4.4076, 8.0097] | 6.1137 | 6.8865 [5.1267, 8.5927] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.0596 | 0.3753 | 0.1029 [0.0809, 0.1395] | 0.9081 |
| unihan | 9,144 | 64 | 0.0605 | 0.3808 | 0.1044 [0.0822, 0.1414] | 0.9295 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.9081 [0.8791, 0.9299] | – | – |
| Hangul syllables (precomposed) | 6,794 | 0.2454 [0.2163, 0.2740] | – | – |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.1067 | 0.3679 | 5.8045 |
| 002 | 3 | 0.0776 | 0.3243 | 7.2264 |
| 003 | 3 | 0.1504 | 0.3889 | 4.1596 |
| 004 | 1 | 0.0662 | 0.4207 | 11.3268 |
| 005 | 3 | 0.1063 | 0.3778 | 5.9571 |
| 006 | 3 | 0.1064 | 0.4254 | 6.8446 |
