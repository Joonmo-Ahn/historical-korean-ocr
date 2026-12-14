# PaddleOCR ppocrv6 (w1680) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 2,547
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.4374 [0.4159, 0.4609] | 0.4386 | 0.4374 [0.4159, 0.4609] |
| bag_recall | 0.2267 [0.2119, 0.2386] | 0.2269 | 0.2267 [0.2119, 0.2386] |
| bag_f1 | 0.2986 [0.2814, 0.3134] | 0.2988 | 0.2986 [0.2814, 0.3134] |
| cer_seq | 0.9589 [0.9525, 0.9651] | 0.9587 | 0.9589 [0.9525, 0.9651] |
| char_coverage | 0.9953 [0.9858, 1.0000] | 0.9954 | 0.9953 [0.9858, 1.0000] |
| vocab_coverage | 0.2498 [0.2444, 0.2550] | 0.2498 | 0.2498 [0.2444, 0.2550] |
| bag_recall_invocab | 0.9072 [0.8542, 0.9474] | 0.9079 | 0.9072 [0.8542, 0.9474] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.4374 | 0.2267 | 0.2986 [0.2814, 0.3134] | 0.9042 |
| unihan | 9,144 | 14 | 0.4429 | 0.2295 | 0.3023 [0.2861, 0.3163] | 0.9156 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.9042 [0.8528, 0.9441] | 0.9968 | 1.0000 |
| Hangul syllables (precomposed) | 2,908 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9938 |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9935 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2986 | 0.2267 | 0.9589 |
