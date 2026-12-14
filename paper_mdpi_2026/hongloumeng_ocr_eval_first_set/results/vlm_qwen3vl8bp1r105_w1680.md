# Qwen3-VL-8B-Instruct p1 rp1.05 (w1680) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 28,960
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.0624 [0.0408, 0.1261] | 0.3239 | 0.0624 [0.0408, 0.1261] |
| bag_recall | 0.3679 [0.3563, 0.3788] | 0.3677 | 0.3679 [0.3563, 0.3788] |
| bag_f1 | 0.1067 [0.0734, 0.1877] | 0.2443 | 0.1067 [0.0734, 0.1877] |
| cer_seq | 5.8045 [2.9527, 8.8152] | 5.7579 | 5.8045 [2.9527, 8.8152] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.0624 | 0.3679 | 0.1067 [0.0734, 0.1877] | 0.9172 |
| unihan | 9,144 | 17 | 0.0630 | 0.3713 | 0.1077 [0.0742, 0.1894] | 0.9310 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.9172 [0.9002, 0.9317] | – | – |
| Hangul syllables (precomposed) | 2,908 | 0.2331 [0.2095, 0.2552] | – | – |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.1067 | 0.3679 | 5.8045 |
