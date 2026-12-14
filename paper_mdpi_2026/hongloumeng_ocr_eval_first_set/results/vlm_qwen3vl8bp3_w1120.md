# Qwen3-VL-8B-Instruct p3 (w1120) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 34,816
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.0435 [0.0271, 0.0878] | 0.3001 | 0.0435 [0.0271, 0.0878] |
| bag_recall | 0.3080 [0.2481, 0.3546] | 0.3081 | 0.3080 [0.2481, 0.3546] |
| bag_f1 | 0.0762 [0.0491, 0.1392] | 0.2147 | 0.0762 [0.0491, 0.1392] |
| cer_seq | 7.0399 [3.8605, 10.0801] | 6.8861 | 7.0399 [3.8605, 10.0801] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.0435 | 0.3080 | 0.0762 [0.0491, 0.1392] | 0.8052 |
| unihan | 9,144 | 15 | 0.0439 | 0.3111 | 0.0770 [0.0498, 0.1405] | 0.8174 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.8052 [0.6882, 0.8936] | – | – |
| Hangul syllables (precomposed) | 2,908 | 0.1795 [0.1124, 0.2393] | – | – |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.0762 | 0.3080 | 7.0399 |
