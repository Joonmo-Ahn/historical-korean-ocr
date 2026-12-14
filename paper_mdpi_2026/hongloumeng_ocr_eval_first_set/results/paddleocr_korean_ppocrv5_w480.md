# PaddleOCR korean (w480) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 2,638
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.4606 [0.4441, 0.4780] | 0.4620 | 0.4606 [0.4441, 0.4780] |
| bag_recall | 0.2472 [0.2262, 0.2695] | 0.2478 | 0.2472 [0.2262, 0.2695] |
| bag_f1 | 0.3217 [0.3035, 0.3402] | 0.3206 | 0.3217 [0.3035, 0.3402] |
| cer_seq | 0.9327 [0.9276, 0.9374] | 0.9324 | 0.9327 [0.9276, 0.9374] |
| char_coverage | 0.9597 [0.9324, 0.9828] | 0.9602 | 0.9597 [0.9324, 0.9828] |
| vocab_coverage | 0.5917 [0.5850, 0.5976] | 0.5917 | 0.5917 [0.5850, 0.5976] |
| bag_recall_invocab | 0.4178 [0.3807, 0.4583] | 0.4194 | 0.4178 [0.3807, 0.4583] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.4606 | 0.2472 | 0.3217 [0.3035, 0.3402] | 0.0000 |
| unihan | 9,144 | 0 | 0.4606 | 0.2472 | 0.3217 [0.3035, 0.3402] | 0.0000 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9213 |
| Hangul syllables (precomposed) | 2,908 | 0.4178 [0.3807, 0.4583] | 1.0000 | 0.9735 |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9690 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.3217 | 0.2472 | 0.9327 |
