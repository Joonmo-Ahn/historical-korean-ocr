# Qwen3-VL-8B-Instruct p2 (w3360) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 44,453
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.1388 [0.0937, 0.2409] | 0.4049 | 0.3327 [0.3085, 0.4370] |
| bag_recall | 0.5297 [0.4903, 0.5628] | 0.5293 | 0.5483 [0.5239, 0.5698] |
| bag_f1 | 0.2200 [0.1582, 0.3366] | 0.4180 | 0.3709 [0.3409, 0.4645] |
| cer_seq | 3.4099 [1.8967, 4.9864] | 3.4058 | 2.7558 [1.5255, 4.0333] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.1388 | 0.5297 | 0.2200 [0.1582, 0.3366] | 0.9117 |
| unihan | 9,144 | 63 | 0.1403 | 0.5351 | 0.2223 [0.1598, 0.3404] | 0.9329 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.9117 [0.8666, 0.9403] | – | – |
| Hangul syllables (precomposed) | 6,794 | 0.5085 [0.4564, 0.5555] | – | – |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.1761 | 0.4914 | 4.2332 |
| 002 | 3 | 0.2238 | 0.5640 | 3.5447 |
| 003 | 3 | 0.1183 | 0.4987 | 7.0401 |
| 004 | 1 | 0.5788 | 0.5714 | 0.4638 |
| 005 | 3 | 0.5606 | 0.5923 | 0.6144 |
| 006 | 3 | 0.5677 | 0.5719 | 0.6384 |
