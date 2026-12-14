# PaddleOCR ppocrv6 (w2240) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 2,358
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.4126 [0.3777, 0.4426] | 0.4115 | 0.4126 [0.3777, 0.4426] |
| bag_recall | 0.1980 [0.1716, 0.2232] | 0.1980 | 0.1980 [0.1716, 0.2232] |
| bag_f1 | 0.2676 [0.2370, 0.2947] | 0.2661 | 0.2676 [0.2370, 0.2947] |
| cer_seq | 0.9577 [0.9510, 0.9632] | 0.9577 | 0.9577 [0.9510, 0.9632] |
| char_coverage | 0.9980 [0.9938, 1.0000] | 0.9980 | 0.9980 [0.9938, 1.0000] |
| vocab_coverage | 0.2498 [0.2444, 0.2550] | 0.2498 | 0.2498 [0.2444, 0.2550] |
| bag_recall_invocab | 0.7923 [0.6966, 0.8824] | 0.7897 | 0.7923 [0.6966, 0.8824] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.4126 | 0.1980 | 0.2676 [0.2370, 0.2947] | 0.7898 |
| unihan | 9,144 | 14 | 0.4186 | 0.2008 | 0.2714 [0.2407, 0.2981] | 0.8011 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.7898 [0.6948, 0.8790] | 0.9968 | 1.0000 |
| Hangul syllables (precomposed) | 2,908 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9972 |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9974 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2676 | 0.1980 | 0.9577 |
