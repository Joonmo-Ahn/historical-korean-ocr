# PaddleOCR-VL 1.5 (w1680) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 25,190
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.0231 [0.0118, 0.0604] | 0.1983 | 0.0231 [0.0118, 0.0604] |
| bag_recall | 0.1182 [0.0815, 0.1560] | 0.1206 | 0.1182 [0.0815, 0.1560] |
| bag_f1 | 0.0386 [0.0210, 0.0814] | 0.0839 | 0.0386 [0.0210, 0.0814] |
| cer_seq | 5.3752 [2.4198, 9.1379] | 5.3156 | 5.3752 [2.4198, 9.1379] |
| char_coverage | 0.8726 [0.7758, 0.9581] | 0.8741 | 0.8726 [0.7758, 0.9581] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.0231 | 0.1182 | 0.0386 [0.0210, 0.0814] | 0.4513 |
| unihan | 9,144 | 9 | 0.0234 | 0.1200 | 0.0392 [0.0215, 0.0826] | 0.4586 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.4513 [0.3063, 0.5923] | – | 0.7459 |
| Hangul syllables (precomposed) | 2,908 | 0.0086 [0.0000, 0.0177] | – | 0.9123 |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | – | 0.9252 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.0386 | 0.1182 | 5.3752 |
