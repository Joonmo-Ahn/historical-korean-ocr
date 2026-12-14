# Qwen3-VL-8B-Instruct p1 rp1.05 (w2240) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 38,220
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.0550 [0.0385, 0.0958] | 0.2025 | 0.0550 [0.0385, 0.0958] |
| bag_recall | 0.4281 [0.3831, 0.4721] | 0.4261 | 0.4281 [0.3831, 0.4721] |
| bag_f1 | 0.0976 [0.0704, 0.1580] | 0.2033 | 0.0976 [0.0704, 0.1580] |
| cer_seq | 7.4863 [4.2988, 10.5387] | 7.5409 | 7.4863 [4.2988, 10.5387] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.0550 | 0.4281 | 0.0976 [0.0704, 0.1580] | 0.9229 |
| unihan | 9,144 | 12 | 0.0554 | 0.4305 | 0.0981 [0.0709, 0.1588] | 0.9326 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.9229 [0.8999, 0.9397] | – | – |
| Hangul syllables (precomposed) | 2,908 | 0.3325 [0.2514, 0.4082] | – | – |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.0976 | 0.4281 | 7.4863 |
