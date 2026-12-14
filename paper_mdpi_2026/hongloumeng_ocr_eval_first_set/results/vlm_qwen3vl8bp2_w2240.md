# Qwen3-VL-8B-Instruct p2 (w2240) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 45,008
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.0428 [0.0348, 0.0594] | 0.0958 | 0.0428 [0.0348, 0.0594] |
| bag_recall | 0.3921 [0.3430, 0.4356] | 0.3922 | 0.3921 [0.3430, 0.4356] |
| bag_f1 | 0.0772 [0.0637, 0.1031] | 0.1162 | 0.0772 [0.0637, 0.1031] |
| cer_seq | 8.8743 [6.3272, 11.0327] | 8.9476 | 8.8743 [6.3272, 11.0327] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.0428 | 0.3921 | 0.0772 [0.0637, 0.1031] | 0.9229 |
| unihan | 9,144 | 13 | 0.0431 | 0.3947 | 0.0777 [0.0642, 0.1036] | 0.9334 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.9229 [0.9096, 0.9360] | – | – |
| Hangul syllables (precomposed) | 2,908 | 0.2717 [0.1880, 0.3461] | – | – |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.0772 | 0.3921 | 8.8743 |
