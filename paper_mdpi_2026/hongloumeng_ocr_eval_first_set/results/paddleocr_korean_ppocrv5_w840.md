# PaddleOCR korean (w840) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 1,901
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.5555 [0.5215, 0.5871] | 0.5552 | 0.5555 [0.5215, 0.5871] |
| bag_recall | 0.2149 [0.1951, 0.2350] | 0.2147 | 0.2149 [0.1951, 0.2350] |
| bag_f1 | 0.3099 [0.2858, 0.3329] | 0.3086 | 0.3099 [0.2858, 0.3329] |
| cer_seq | 0.9318 [0.9239, 0.9398] | 0.9320 | 0.9318 [0.9239, 0.9398] |
| char_coverage | 0.9990 [0.9968, 1.0000] | 0.9988 | 0.9990 [0.9968, 1.0000] |
| vocab_coverage | 0.5917 [0.5850, 0.5976] | 0.5917 | 0.5917 [0.5850, 0.5976] |
| bag_recall_invocab | 0.3631 [0.3279, 0.3985] | 0.3632 | 0.3631 [0.3279, 0.3985] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.5555 | 0.2149 | 0.3099 [0.2858, 0.3329] | 0.0000 |
| unihan | 9,144 | 0 | 0.5555 | 0.2149 | 0.3099 [0.2858, 0.3329] | 0.0000 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9959 |
| Hangul syllables (precomposed) | 2,908 | 0.3631 [0.3279, 0.3985] | 1.0000 | 1.0000 |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.3099 | 0.2149 | 0.9318 |
