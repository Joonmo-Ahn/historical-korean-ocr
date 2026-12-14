# PaddleOCR ppocrv6 (w720) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 2,720
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.3537 [0.3344, 0.3748] | 0.3552 | 0.3537 [0.3344, 0.3748] |
| bag_recall | 0.1957 [0.1867, 0.2050] | 0.1957 | 0.1957 [0.1867, 0.2050] |
| bag_f1 | 0.2520 [0.2402, 0.2638] | 0.2521 | 0.2520 [0.2402, 0.2638] |
| cer_seq | 0.9697 [0.9666, 0.9729] | 0.9698 | 0.9697 [0.9666, 0.9729] |
| char_coverage | 1.0000 [1.0000, 1.0000] | 1.0000 | 1.0000 [1.0000, 1.0000] |
| vocab_coverage | 0.2498 [0.2444, 0.2550] | 0.2498 | 0.2498 [0.2444, 0.2550] |
| bag_recall_invocab | 0.7834 [0.7566, 0.8105] | 0.7827 | 0.7834 [0.7566, 0.8105] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.3537 | 0.1957 | 0.2520 [0.2402, 0.2638] | 0.7808 |
| unihan | 9,144 | 48 | 0.3713 | 0.2055 | 0.2646 [0.2524, 0.2770] | 0.8198 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.7808 [0.7529, 0.8083] | 0.9968 | 1.0000 |
| Hangul syllables (precomposed) | 2,908 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2520 | 0.1957 | 0.9697 |
