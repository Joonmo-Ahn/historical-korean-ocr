# Qwen3-VL-8B-Instruct p1 (w1120) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 30,026
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.0440 [0.0229, 0.1036] | 0.2985 | 0.0440 [0.0229, 0.1036] |
| bag_recall | 0.2686 [0.1939, 0.3354] | 0.2701 | 0.2686 [0.1939, 0.3354] |
| bag_f1 | 0.0756 [0.0410, 0.1560] | 0.2147 | 0.0756 [0.0410, 0.1560] |
| cer_seq | 6.0975 [3.1105, 8.9105] | 5.9831 | 6.0975 [3.1105, 8.9105] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.0440 | 0.2686 | 0.0756 [0.0410, 0.1560] | 0.7670 |
| unihan | 9,144 | 15 | 0.0445 | 0.2716 | 0.0764 [0.0415, 0.1574] | 0.7792 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.7670 [0.6006, 0.9015] | – | – |
| Hangul syllables (precomposed) | 2,908 | 0.1290 [0.0555, 0.1995] | – | – |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.0756 | 0.2686 | 6.0975 |
