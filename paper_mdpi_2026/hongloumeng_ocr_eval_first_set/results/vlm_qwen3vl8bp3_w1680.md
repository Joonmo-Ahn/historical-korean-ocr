# Qwen3-VL-8B-Instruct p3 (w1680) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 32,458
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.0551 [0.0367, 0.1072] | 0.3108 | 0.0551 [0.0367, 0.1072] |
| bag_recall | 0.3636 [0.3502, 0.3757] | 0.3634 | 0.3636 [0.3502, 0.3757] |
| bag_f1 | 0.0956 [0.0665, 0.1655] | 0.2349 | 0.0956 [0.0665, 0.1655] |
| cer_seq | 6.5089 [3.4506, 9.5465] | 6.4591 | 6.5089 [3.4506, 9.5465] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.0551 | 0.3636 | 0.0956 [0.0665, 0.1655] | 0.9010 |
| unihan | 9,144 | 16 | 0.0555 | 0.3668 | 0.0965 [0.0671, 0.1671] | 0.9140 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.9010 [0.8723, 0.9261] | – | – |
| Hangul syllables (precomposed) | 2,908 | 0.2328 [0.2135, 0.2505] | – | – |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.0956 | 0.3636 | 6.5089 |
