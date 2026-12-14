# Qwen3-VL-8B-Instruct p1 (w1680) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 27,961
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.0635 [0.0407, 0.1316] | 0.3246 | 0.0635 [0.0407, 0.1316] |
| bag_recall | 0.3611 [0.3464, 0.3751] | 0.3611 | 0.3611 [0.3464, 0.3751] |
| bag_f1 | 0.1080 [0.0730, 0.1937] | 0.2460 | 0.1080 [0.0730, 0.1937] |
| cer_seq | 5.5994 [2.7962, 8.6221] | 5.5374 | 5.5994 [2.7962, 8.6221] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.0635 | 0.3611 | 0.1080 [0.0730, 0.1937] | 0.9172 |
| unihan | 9,144 | 16 | 0.0641 | 0.3644 | 0.1090 [0.0739, 0.1952] | 0.9302 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.9172 [0.8987, 0.9325] | – | – |
| Hangul syllables (precomposed) | 2,908 | 0.2218 [0.1941, 0.2468] | – | – |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.1080 | 0.3611 | 5.5994 |
