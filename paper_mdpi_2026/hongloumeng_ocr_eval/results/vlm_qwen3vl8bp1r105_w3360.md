# Qwen3-VL-8B-Instruct p1 rp1.05 (w3360) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 35,608
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.1656 [0.1081, 0.3000] | 0.4896 | 0.3504 [0.3253, 0.5346] |
| bag_recall | 0.5061 [0.4696, 0.5396] | 0.5053 | 0.5030 [0.4629, 0.5396] |
| bag_f1 | 0.2496 [0.1768, 0.3828] | 0.4513 | 0.3721 [0.3422, 0.4846] |
| cer_seq | 2.7537 [1.4404, 4.1079] | 2.7852 | 2.5523 [1.2758, 3.8199] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.1656 | 0.5061 | 0.2496 [0.1768, 0.3828] | 0.9141 |
| unihan | 9,144 | 59 | 0.1673 | 0.5112 | 0.2521 [0.1787, 0.3864] | 0.9339 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.9141 [0.8872, 0.9369] | – | – |
| Hangul syllables (precomposed) | 6,794 | 0.4670 [0.4144, 0.5158] | – | – |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2662 | 0.5320 | 2.6385 |
| 002 | 3 | 0.5731 | 0.5718 | 0.6072 |
| 003 | 3 | 0.0998 | 0.4167 | 7.0084 |
| 004 | 1 | 0.5794 | 0.5714 | 0.4697 |
| 005 | 3 | 0.1736 | 0.4330 | 3.9005 |
| 006 | 3 | 0.5403 | 0.4932 | 0.6893 |
