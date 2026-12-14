# Qwen3-VL-8B-Instruct p3 rp1.05 (w4352) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 29,369
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.0860 [0.0510, 0.1873] | 0.3112 | 0.0860 [0.0510, 0.1873] |
| bag_recall | 0.5137 [0.4182, 0.5737] | 0.5142 | 0.5137 [0.4182, 0.5737] |
| bag_f1 | 0.1473 [0.0912, 0.2805] | 0.3238 | 0.1473 [0.0912, 0.2805] |
| cer_seq | 5.5685 [2.5257, 8.6596] | 5.5201 | 5.5685 [2.5257, 8.6596] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.0860 | 0.5137 | 0.1473 [0.0912, 0.2805] | 0.8409 |
| unihan | 9,144 | 12 | 0.0864 | 0.5162 | 0.1480 [0.0915, 0.2820] | 0.8506 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.8409 [0.6604, 0.9394] | – | – |
| Hangul syllables (precomposed) | 2,908 | 0.5120 [0.4233, 0.5796] | – | – |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.1473 | 0.5137 | 5.5685 |
