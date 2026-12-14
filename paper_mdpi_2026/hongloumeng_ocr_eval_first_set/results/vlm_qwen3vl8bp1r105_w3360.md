# Qwen3-VL-8B-Instruct p1 rp1.05 (w3360) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 14,730
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.1775 [0.0854, 0.5912] | 0.4734 | 0.1775 [0.0854, 0.5912] |
| bag_recall | 0.5320 [0.4862, 0.5705] | 0.5325 | 0.5320 [0.4862, 0.5705] |
| bag_f1 | 0.2662 [0.1468, 0.5709] | 0.4634 | 0.2662 [0.1468, 0.5709] |
| cer_seq | 2.6385 [0.5711, 5.7230] | 2.7033 | 2.6385 [0.5711, 5.7230] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.1775 | 0.5320 | 0.2662 [0.1468, 0.5709] | 0.9318 |
| unihan | 9,144 | 15 | 0.1785 | 0.5351 | 0.2678 [0.1473, 0.5746] | 0.9440 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.9318 [0.9139, 0.9471] | – | – |
| Hangul syllables (precomposed) | 2,908 | 0.5045 [0.4344, 0.5639] | – | – |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2662 | 0.5320 | 2.6385 |
