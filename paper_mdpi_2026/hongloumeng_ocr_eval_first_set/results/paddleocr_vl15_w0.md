# PaddleOCR-VL 1.5 (w0) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 23,340
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.0290 [0.0152, 0.0896] | 0.2535 | 0.0290 [0.0152, 0.0896] |
| bag_recall | 0.1379 [0.0970, 0.1805] | 0.1369 | 0.1379 [0.0970, 0.1805] |
| bag_f1 | 0.0480 [0.0269, 0.1113] | 0.1198 | 0.0480 [0.0269, 0.1113] |
| cer_seq | 5.0149 [2.0196, 8.5127] | 5.0714 | 5.0149 [2.0196, 8.5127] |
| char_coverage | 0.8236 [0.7260, 0.9176] | 0.8210 | 0.8236 [0.7260, 0.9176] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.0290 | 0.1379 | 0.0480 [0.0269, 0.1113] | 0.5341 |
| unihan | 9,144 | 9 | 0.0294 | 0.1398 | 0.0486 [0.0271, 0.1130] | 0.5414 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.5341 [0.3813, 0.6917] | – | 0.6558 |
| Hangul syllables (precomposed) | 2,908 | 0.0069 [0.0000, 0.0149] | – | 0.8779 |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | – | 0.8865 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.0480 | 0.1379 | 5.0149 |
