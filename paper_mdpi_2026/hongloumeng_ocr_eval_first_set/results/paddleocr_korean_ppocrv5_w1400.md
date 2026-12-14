# PaddleOCR korean (w1400) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 1,676
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.5006 [0.4657, 0.5349] | 0.4995 | 0.5006 [0.4657, 0.5349] |
| bag_recall | 0.1707 [0.1571, 0.1838] | 0.1704 | 0.1707 [0.1571, 0.1838] |
| bag_f1 | 0.2546 [0.2361, 0.2723] | 0.2537 | 0.2546 [0.2361, 0.2723] |
| cer_seq | 0.9422 [0.9343, 0.9493] | 0.9424 | 0.9422 [0.9343, 0.9493] |
| char_coverage | 0.9913 [0.9808, 1.0000] | 0.9914 | 0.9913 [0.9808, 1.0000] |
| vocab_coverage | 0.5917 [0.5850, 0.5976] | 0.5917 | 0.5917 [0.5850, 0.5976] |
| bag_recall_invocab | 0.2885 [0.2636, 0.3132] | 0.2886 | 0.2885 [0.2636, 0.3132] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.5006 | 0.1707 | 0.2546 [0.2361, 0.2723] | 0.0000 |
| unihan | 9,144 | 0 | 0.5006 | 0.1707 | 0.2546 [0.2361, 0.2723] | 0.0000 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9894 |
| Hangul syllables (precomposed) | 2,908 | 0.2885 [0.2636, 0.3132] | 1.0000 | 0.9921 |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9910 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2546 | 0.1707 | 0.9422 |
