# Qwen3-VL-8B-Instruct p2 (w1120) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 52,072
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.0267 [0.0203, 0.0348] | 0.0290 | 0.0267 [0.0203, 0.0348] |
| bag_recall | 0.2830 [0.2219, 0.3390] | 0.2841 | 0.2830 [0.2219, 0.3390] |
| bag_f1 | 0.0488 [0.0373, 0.0629] | 0.0522 | 0.0488 [0.0373, 0.0629] |
| cer_seq | 10.3957 [8.8754, 11.5888] | 10.4461 | 10.3957 [8.8754, 11.5888] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.0267 | 0.2830 | 0.0488 [0.0373, 0.0629] | 0.8166 |
| unihan | 9,144 | 14 | 0.0270 | 0.2859 | 0.0493 [0.0377, 0.0635] | 0.8279 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.8166 [0.7019, 0.8975] | – | – |
| Hangul syllables (precomposed) | 2,908 | 0.1324 [0.0627, 0.2011] | – | – |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.0488 | 0.2830 | 10.3957 |
