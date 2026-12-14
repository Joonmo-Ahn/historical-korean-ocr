# Qwen3-VL-8B-Instruct p3 (w1120) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 69,761
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.0495 [0.0343, 0.0776] | 0.3015 | 0.0533 [0.0369, 0.2574] |
| bag_recall | 0.2965 [0.2575, 0.3309] | 0.2976 | 0.2852 [0.2482, 0.3191] |
| bag_f1 | 0.0849 [0.0608, 0.1246] | 0.2223 | 0.0889 [0.0641, 0.2091] |
| cer_seq | 5.9532 [4.0656, 7.8013] | 5.9293 | 5.7977 [4.1576, 7.5040] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.0495 | 0.2965 | 0.0849 [0.0608, 0.1246] | 0.7916 |
| unihan | 9,144 | 51 | 0.0503 | 0.3009 | 0.0861 [0.0616, 0.1263] | 0.8087 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.7916 [0.7111, 0.8630] | – | – |
| Hangul syllables (precomposed) | 6,794 | 0.1613 [0.1227, 0.1969] | – | – |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.0762 | 0.3080 | 7.0399 |
| 002 | 3 | 0.1174 | 0.2733 | 3.7369 |
| 003 | 3 | 0.1157 | 0.2901 | 3.9677 |
| 004 | 1 | 0.0505 | 0.2250 | 7.8513 |
| 005 | 3 | 0.0653 | 0.2438 | 6.4902 |
| 006 | 3 | 0.1080 | 0.3711 | 5.7001 |
