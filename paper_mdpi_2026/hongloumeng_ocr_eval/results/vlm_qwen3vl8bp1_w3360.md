# Qwen3-VL-8B-Instruct p1 (w3360) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 41,270
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.1409 [0.0907, 0.2897] | 0.4795 | 0.3756 [0.3530, 0.5446] |
| bag_recall | 0.4989 [0.4594, 0.5350] | 0.4970 | 0.5172 [0.4875, 0.5456] |
| bag_f1 | 0.2197 [0.1526, 0.3698] | 0.4335 | 0.3792 [0.3471, 0.5078] |
| cer_seq | 3.2523 [1.5104, 5.0160] | 3.3437 | 2.3995 [1.1175, 3.8732] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.1409 | 0.4989 | 0.2197 [0.1526, 0.3698] | 0.9282 |
| unihan | 9,144 | 65 | 0.1424 | 0.5045 | 0.2221 [0.1544, 0.3741] | 0.9500 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.9282 [0.9084, 0.9435] | – | – |
| Hangul syllables (precomposed) | 6,794 | 0.4485 [0.3881, 0.5052] | – | – |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.1521 | 0.4671 | 4.8590 |
| 002 | 3 | 0.5992 | 0.5976 | 0.4835 |
| 003 | 3 | 0.1985 | 0.5213 | 3.8527 |
| 004 | 1 | 0.5754 | 0.5714 | 0.4814 |
| 005 | 3 | 0.5640 | 0.4538 | 0.5917 |
| 006 | 3 | 0.1862 | 0.4919 | 4.1289 |
