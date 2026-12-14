# PaddleOCR ppocrv6 (w0) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 2,051
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.4261 [0.3787, 0.4676] | 0.4197 | 0.4261 [0.3787, 0.4676] |
| bag_recall | 0.1778 [0.1472, 0.2063] | 0.1779 | 0.1778 [0.1472, 0.2063] |
| bag_f1 | 0.2509 [0.2121, 0.2858] | 0.2493 | 0.2509 [0.2121, 0.2858] |
| cer_seq | 0.9563 [0.9478, 0.9636] | 0.9560 | 0.9563 [0.9478, 0.9636] |
| char_coverage | 0.9868 [0.9749, 0.9966] | 0.9871 | 0.9868 [0.9749, 0.9966] |
| vocab_coverage | 0.2498 [0.2444, 0.2550] | 0.2498 | 0.2498 [0.2444, 0.2550] |
| bag_recall_invocab | 0.7117 [0.6010, 0.8119] | 0.7074 | 0.7117 [0.6010, 0.8119] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.4261 | 0.1778 | 0.2509 [0.2121, 0.2858] | 0.7094 |
| unihan | 9,144 | 11 | 0.4315 | 0.1801 | 0.2541 [0.2160, 0.2881] | 0.7183 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.7094 [0.5981, 0.8100] | 0.9968 | 0.9886 |
| Hangul syllables (precomposed) | 2,908 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9856 |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9884 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2509 | 0.1778 | 0.9563 |
