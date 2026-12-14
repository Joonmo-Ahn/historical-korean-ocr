# Qwen3-VL-8B-Instruct p1 (w2240) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 94,852
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.0500 [0.0395, 0.0657] | 0.2074 | 0.0498 [0.0393, 0.1764] |
| bag_recall | 0.4071 [0.3764, 0.4356] | 0.4066 | 0.4210 [0.3889, 0.4504] |
| bag_f1 | 0.0891 [0.0718, 0.1135] | 0.1819 | 0.0880 [0.0713, 0.1701] |
| cer_seq | 7.8913 [6.1047, 9.6455] | 7.8443 | 8.6130 [6.9340, 10.2514] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.0500 | 0.4071 | 0.0891 [0.0718, 0.1135] | 0.8987 |
| unihan | 9,144 | 57 | 0.0506 | 0.4120 | 0.0901 [0.0727, 0.1148] | 0.9178 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.8987 [0.8505, 0.9328] | – | – |
| Hangul syllables (precomposed) | 6,794 | 0.3039 [0.2634, 0.3433] | – | – |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.0993 | 0.4071 | 6.9406 |
| 002 | 3 | 0.0868 | 0.4877 | 9.8018 |
| 003 | 3 | 0.0944 | 0.4057 | 7.4134 |
| 004 | 1 | 0.0854 | 0.5421 | 11.2524 |
| 005 | 3 | 0.1003 | 0.2815 | 4.6990 |
| 006 | 3 | 0.0621 | 0.4016 | 11.5706 |
