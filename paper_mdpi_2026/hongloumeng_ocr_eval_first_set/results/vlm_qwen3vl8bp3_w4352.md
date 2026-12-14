# Qwen3-VL-8B-Instruct p3 (w4352) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 14,973
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.1629 [0.0727, 0.5583] | 0.4431 | 0.1629 [0.0727, 0.5583] |
| bag_recall | 0.4962 [0.3975, 0.5652] | 0.4966 | 0.4962 [0.3975, 0.5652] |
| bag_f1 | 0.2453 [0.1240, 0.5445] | 0.4389 | 0.2453 [0.1240, 0.5445] |
| cer_seq | 2.7396 [0.6338, 5.8367] | 2.8101 | 2.7396 [0.6338, 5.8367] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.1629 | 0.4962 | 0.2453 [0.1240, 0.5445] | 0.7825 |
| unihan | 9,144 | 11 | 0.1636 | 0.4985 | 0.2464 [0.1245, 0.5473] | 0.7914 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.7825 [0.5966, 0.9144] | – | – |
| Hangul syllables (precomposed) | 2,908 | 0.5072 [0.4195, 0.5696] | – | – |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2453 | 0.4962 | 2.7396 |
