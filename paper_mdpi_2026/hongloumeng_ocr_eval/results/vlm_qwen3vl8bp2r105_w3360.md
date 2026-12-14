# Qwen3-VL-8B-Instruct p2 rp1.05 (w3360) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 39,694
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.1536 [0.0985, 0.2841] | 0.4223 | 0.2819 [0.2526, 0.4543] |
| bag_recall | 0.5233 [0.4767, 0.5632] | 0.5223 | 0.5309 [0.4952, 0.5659] |
| bag_f1 | 0.2375 [0.1637, 0.3735] | 0.4359 | 0.3288 [0.2881, 0.4754] |
| cer_seq | 3.0174 [1.5530, 4.5606] | 3.0191 | 2.9992 [1.5352, 4.5941] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.1536 | 0.5233 | 0.2375 [0.1637, 0.3735] | 0.8943 |
| unihan | 9,144 | 61 | 0.1551 | 0.5285 | 0.2399 [0.1653, 0.3770] | 0.9148 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.8943 [0.8443, 0.9311] | – | – |
| Hangul syllables (precomposed) | 6,794 | 0.5052 [0.4443, 0.5599] | – | – |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2838 | 0.5158 | 2.2867 |
| 002 | 3 | 0.2239 | 0.5634 | 3.5351 |
| 003 | 3 | 0.0954 | 0.3966 | 6.9839 |
| 004 | 1 | 0.5768 | 0.5695 | 0.4814 |
| 005 | 3 | 0.5959 | 0.5949 | 0.5332 |
| 006 | 3 | 0.1972 | 0.5455 | 4.1750 |
