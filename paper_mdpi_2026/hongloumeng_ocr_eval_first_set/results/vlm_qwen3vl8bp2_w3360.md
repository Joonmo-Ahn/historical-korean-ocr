# Qwen3-VL-8B-Instruct p2 (w3360) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 22,515
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.1073 [0.0587, 0.2764] | 0.3618 | 0.1073 [0.0587, 0.2764] |
| bag_recall | 0.4914 [0.4054, 0.5589] | 0.4926 | 0.4914 [0.4054, 0.5589] |
| bag_f1 | 0.1761 [0.1033, 0.3683] | 0.3688 | 0.1761 [0.1033, 0.3683] |
| cer_seq | 4.2332 [1.5981, 7.3160] | 4.2399 | 4.2332 [1.5981, 7.3160] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.1073 | 0.4914 | 0.1761 [0.1033, 0.3683] | 0.8904 |
| unihan | 9,144 | 16 | 0.1080 | 0.4946 | 0.1773 [0.1039, 0.3711] | 0.9034 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.8904 [0.7892, 0.9453] | – | – |
| Hangul syllables (precomposed) | 2,908 | 0.4532 [0.3454, 0.5465] | – | – |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.1761 | 0.4914 | 4.2332 |
