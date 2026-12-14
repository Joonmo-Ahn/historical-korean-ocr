# Qwen3-VL-8B-Instruct p3 (w3360) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 41,697
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.1415 [0.0977, 0.2302] | 0.4553 | 0.3857 [0.3634, 0.5303] |
| bag_recall | 0.5064 [0.4733, 0.5370] | 0.5051 | 0.4826 [0.4455, 0.5162] |
| bag_f1 | 0.2212 [0.1625, 0.3165] | 0.4305 | 0.3638 [0.3338, 0.4694] |
| cer_seq | 3.2289 [1.9024, 4.6375] | 3.2515 | 3.1309 [2.2472, 4.1550] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.1415 | 0.5064 | 0.2212 [0.1625, 0.3165] | 0.9174 |
| unihan | 9,144 | 62 | 0.1430 | 0.5117 | 0.2235 [0.1642, 0.3194] | 0.9383 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.9174 [0.8920, 0.9388] | – | – |
| Hangul syllables (precomposed) | 6,794 | 0.4660 [0.4168, 0.5127] | – | – |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2542 | 0.5318 | 2.7390 |
| 002 | 3 | 0.5967 | 0.5946 | 0.4829 |
| 003 | 3 | 0.0673 | 0.3934 | 10.3450 |
| 004 | 1 | 0.5137 | 0.3855 | 0.6341 |
| 005 | 3 | 0.1842 | 0.4733 | 4.0429 |
| 006 | 3 | 0.5670 | 0.5170 | 0.5414 |
