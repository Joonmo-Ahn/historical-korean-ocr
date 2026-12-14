# PaddleOCR ppocrv6 (w1120) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 2,870
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.3937 [0.3777, 0.4123] | 0.3965 | 0.3937 [0.3777, 0.4123] |
| bag_recall | 0.2299 [0.2228, 0.2362] | 0.2299 | 0.2299 [0.2228, 0.2362] |
| bag_f1 | 0.2903 [0.2812, 0.2987] | 0.2908 | 0.2903 [0.2812, 0.2987] |
| cer_seq | 0.9660 [0.9616, 0.9700] | 0.9663 | 0.9660 [0.9616, 0.9700] |
| char_coverage | 0.9972 [0.9914, 1.0000] | 0.9972 | 0.9972 [0.9914, 1.0000] |
| vocab_coverage | 0.2498 [0.2444, 0.2550] | 0.2498 | 0.2498 [0.2444, 0.2550] |
| bag_recall_invocab | 0.9202 [0.9088, 0.9317] | 0.9202 | 0.9202 [0.9088, 0.9317] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.3937 | 0.2299 | 0.2903 [0.2812, 0.2987] | 0.9172 |
| unihan | 9,144 | 19 | 0.4003 | 0.2338 | 0.2952 [0.2868, 0.3028] | 0.9326 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.9172 [0.9049, 0.9293] | 0.9968 | 1.0000 |
| Hangul syllables (precomposed) | 2,908 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9966 |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9948 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2903 | 0.2299 | 0.9660 |
