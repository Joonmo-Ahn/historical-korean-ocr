# Qwen3-VL-8B-Instruct p3 rp1.05 (w3360) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 26,068
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.2318 [0.1443, 0.4021] | 0.5315 | 0.4820 [0.4505, 0.5705] |
| bag_recall | 0.5186 [0.4848, 0.5509] | 0.5173 | 0.4941 [0.4546, 0.5309] |
| bag_f1 | 0.3204 [0.2251, 0.4629] | 0.4987 | 0.4464 [0.4134, 0.5208] |
| cer_seq | 1.9078 [0.9952, 3.1762] | 1.9099 | 1.8796 [0.7876, 2.6669] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.2318 | 0.5186 | 0.3204 [0.2251, 0.4629] | 0.9171 |
| unihan | 9,144 | 60 | 0.2341 | 0.5237 | 0.3236 [0.2273, 0.4672] | 0.9372 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.9171 [0.8929, 0.9395] | – | – |
| Hangul syllables (precomposed) | 6,794 | 0.4870 [0.4369, 0.5346] | – | – |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.3596 | 0.5408 | 1.6081 |
| 002 | 3 | 0.5859 | 0.6144 | 0.5646 |
| 003 | 3 | 0.0922 | 0.3921 | 7.1802 |
| 004 | 1 | 0.5085 | 0.3816 | 0.6399 |
| 005 | 3 | 0.5559 | 0.5111 | 0.7516 |
| 006 | 3 | 0.5762 | 0.5244 | 0.5332 |
