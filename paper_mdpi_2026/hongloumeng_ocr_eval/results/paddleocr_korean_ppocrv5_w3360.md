# PaddleOCR korean (w3360) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 3,520
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.4491 [0.4217, 0.4748] | 0.4336 | 0.4661 [0.4466, 0.4847] |
| bag_recall | 0.1357 [0.1220, 0.1497] | 0.1341 | 0.1555 [0.1437, 0.1663] |
| bag_f1 | 0.2084 [0.1904, 0.2269] | 0.2029 | 0.2325 [0.2174, 0.2459] |
| cer_seq | 0.9464 [0.9415, 0.9509] | 0.9467 | 0.9393 [0.9362, 0.9426] |
| char_coverage | 0.9973 [0.9950, 0.9991] | 0.9972 | 0.9962 [0.9930, 0.9987] |
| vocab_coverage | 0.5831 [0.5766, 0.5899] | 0.5834 | 0.5783 [0.5712, 0.5860] |
| bag_recall_invocab | 0.2327 [0.2097, 0.2569] | 0.2309 | 0.2694 [0.2500, 0.2880] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.4491 | 0.1357 | 0.2084 [0.1904, 0.2269] | 0.0000 |
| unihan | 9,144 | 0 | 0.4491 | 0.1357 | 0.2084 [0.1904, 0.2269] | 0.0000 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9946 |
| Hangul syllables (precomposed) | 6,794 | 0.2327 [0.2097, 0.2569] | 1.0000 | 0.9981 |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9984 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.1513 | 0.0944 | 0.9561 |
| 002 | 3 | 0.2714 | 0.1850 | 0.9363 |
| 003 | 3 | 0.2141 | 0.1408 | 0.9419 |
| 004 | 1 | 0.2635 | 0.1820 | 0.9139 |
| 005 | 3 | 0.2526 | 0.1684 | 0.9434 |
| 006 | 3 | 0.2423 | 0.1621 | 0.9444 |
