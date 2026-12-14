# Qwen3-VL-8B-Instruct p1 (w2240) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 35,372
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.0566 [0.0396, 0.0987] | 0.2130 | 0.0566 [0.0396, 0.0987] |
| bag_recall | 0.4071 [0.3682, 0.4443] | 0.4070 | 0.4071 [0.3682, 0.4443] |
| bag_f1 | 0.0993 [0.0721, 0.1589] | 0.1978 | 0.0993 [0.0721, 0.1589] |
| cer_seq | 6.9406 [3.9219, 9.9492] | 6.9903 | 6.9406 [3.9219, 9.9492] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.0566 | 0.4071 | 0.0993 [0.0721, 0.1589] | 0.9302 |
| unihan | 9,144 | 12 | 0.0569 | 0.4096 | 0.0999 [0.0727, 0.1595] | 0.9399 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.9302 [0.9219, 0.9399] | – | – |
| Hangul syllables (precomposed) | 2,908 | 0.2940 [0.2272, 0.3569] | – | – |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.0993 | 0.4071 | 6.9406 |
