# PaddleOCR ppocrv6 (w960) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 2,737
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.4070 [0.3817, 0.4353] | 0.4116 | 0.4070 [0.3817, 0.4353] |
| bag_recall | 0.2267 [0.2191, 0.2331] | 0.2267 | 0.2267 [0.2191, 0.2331] |
| bag_f1 | 0.2912 [0.2794, 0.3022] | 0.2919 | 0.2912 [0.2794, 0.3022] |
| cer_seq | 0.9668 [0.9618, 0.9709] | 0.9670 | 0.9668 [0.9618, 0.9709] |
| char_coverage | 1.0000 [1.0000, 1.0000] | 1.0000 | 1.0000 [1.0000, 1.0000] |
| vocab_coverage | 0.2498 [0.2444, 0.2550] | 0.2498 | 0.2498 [0.2444, 0.2550] |
| bag_recall_invocab | 0.9072 [0.8936, 0.9206] | 0.9073 | 0.9072 [0.8936, 0.9206] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.4070 | 0.2267 | 0.2912 [0.2794, 0.3022] | 0.9042 |
| unihan | 9,144 | 20 | 0.4143 | 0.2307 | 0.2964 [0.2849, 0.3069] | 0.9205 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.9042 [0.8912, 0.9173] | 0.9968 | 1.0000 |
| Hangul syllables (precomposed) | 2,908 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2912 | 0.2267 | 0.9668 |
