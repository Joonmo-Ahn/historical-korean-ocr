# Qwen3-VL-8B-Instruct p2 rp1.05 (w4352) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 60,729
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.0952 [0.0710, 0.1368] | 0.3289 | 0.1522 [0.1283, 0.2582] |
| bag_recall | 0.4960 [0.4542, 0.5353] | 0.4956 | 0.4804 [0.4272, 0.5287] |
| bag_f1 | 0.1597 [0.1230, 0.2171] | 0.3471 | 0.1981 [0.1702, 0.2942] |
| cer_seq | 4.8292 [3.4671, 6.1970] | 4.7368 | 6.4084 [4.9805, 7.7076] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.0952 | 0.4960 | 0.1597 [0.1230, 0.2171] | 0.8436 |
| unihan | 9,144 | 52 | 0.0960 | 0.5005 | 0.1611 [0.1241, 0.2188] | 0.8611 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.8436 [0.7782, 0.9041] | – | – |
| Hangul syllables (precomposed) | 6,794 | 0.4806 [0.4321, 0.5274] | – | – |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.3091 | 0.5479 | 2.1318 |
| 002 | 3 | 0.0879 | 0.4883 | 9.6655 |
| 003 | 3 | 0.0907 | 0.3992 | 7.4864 |
| 004 | 1 | 0.0887 | 0.5342 | 10.5871 |
| 005 | 3 | 0.5369 | 0.5696 | 0.7646 |
| 006 | 3 | 0.0754 | 0.3433 | 7.8148 |
