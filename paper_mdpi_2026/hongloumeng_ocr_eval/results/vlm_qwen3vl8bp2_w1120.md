# Qwen3-VL-8B-Instruct p2 (w1120) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 113,187
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.0313 [0.0262, 0.0377] | 0.0509 | 0.0327 [0.0272, 0.1048] |
| bag_recall | 0.3044 [0.2682, 0.3385] | 0.3040 | 0.3021 [0.2686, 0.3323] |
| bag_f1 | 0.0568 [0.0479, 0.0677] | 0.0741 | 0.0590 [0.0496, 0.1229] |
| cer_seq | 9.4970 [8.3459, 10.5577] | 9.5599 | 9.2037 [7.9665, 10.3185] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.0313 | 0.3044 | 0.0568 [0.0479, 0.0677] | 0.8339 |
| unihan | 9,144 | 59 | 0.0319 | 0.3095 | 0.0578 [0.0487, 0.0688] | 0.8537 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.8339 [0.7801, 0.8768] | – | – |
| Hangul syllables (precomposed) | 6,794 | 0.1563 [0.1095, 0.2007] | – | – |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.0488 | 0.2830 | 10.3957 |
| 002 | 3 | 0.0782 | 0.3327 | 7.2781 |
| 003 | 3 | 0.0571 | 0.3230 | 10.0245 |
| 004 | 1 | 0.0404 | 0.2153 | 9.5636 |
| 005 | 3 | 0.0678 | 0.3375 | 8.7282 |
| 006 | 3 | 0.0613 | 0.3209 | 9.2320 |
