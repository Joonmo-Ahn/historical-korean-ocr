# PaddleOCR-VL 1.5 (w1120) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 46,708
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.0123 [0.0080, 0.0207] | 0.0206 | 0.0123 [0.0080, 0.0207] |
| bag_recall | 0.1168 [0.0826, 0.1502] | 0.1183 | 0.1168 [0.0826, 0.1502] |
| bag_f1 | 0.0222 [0.0148, 0.0356] | 0.0330 | 0.0222 [0.0148, 0.0356] |
| cer_seq | 9.4557 [5.7312, 13.2446] | 9.2831 | 9.4557 [5.7312, 13.2446] |
| char_coverage | 0.8560 [0.7659, 0.9381] | 0.8576 | 0.8560 [0.7659, 0.9381] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.0123 | 0.1168 | 0.0222 [0.0148, 0.0356] | 0.4318 |
| unihan | 9,144 | 8 | 0.0125 | 0.1184 | 0.0225 [0.0150, 0.0360] | 0.4383 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.4318 [0.3061, 0.5643] | – | 0.7127 |
| Hangul syllables (precomposed) | 2,908 | 0.0144 [0.0024, 0.0285] | – | 0.9020 |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | – | 0.9110 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.0222 | 0.1168 | 9.4557 |
