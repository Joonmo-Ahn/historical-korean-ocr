# Qwen3-VL-8B-Instruct p3 (w2240) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 81,828
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.0600 [0.0470, 0.0814] | 0.2857 | 0.1844 [0.1718, 0.3215] |
| bag_recall | 0.4213 [0.3789, 0.4547] | 0.4204 | 0.4239 [0.4000, 0.4463] |
| bag_f1 | 0.1050 [0.0842, 0.1365] | 0.2318 | 0.1806 [0.1620, 0.2710] |
| cer_seq | 6.7951 [5.0306, 8.5017] | 6.7709 | 5.8182 [4.2750, 7.3943] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.0600 | 0.4213 | 0.1050 [0.0842, 0.1365] | 0.8872 |
| unihan | 9,144 | 57 | 0.0607 | 0.4261 | 0.1062 [0.0852, 0.1381] | 0.9064 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.8872 [0.7999, 0.9377] | – | – |
| Hangul syllables (precomposed) | 6,794 | 0.3332 [0.2935, 0.3717] | – | – |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.0923 | 0.4020 | 7.4505 |
| 002 | 3 | 0.0856 | 0.4841 | 9.8793 |
| 003 | 3 | 0.1000 | 0.4193 | 7.1944 |
| 004 | 1 | 0.5189 | 0.3894 | 0.6321 |
| 005 | 3 | 0.1614 | 0.4213 | 4.1593 |
| 006 | 3 | 0.1253 | 0.4274 | 5.5936 |
