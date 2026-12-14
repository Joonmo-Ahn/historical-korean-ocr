# PaddleOCR ppocrv6 (w0) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 5,954 (ignored records: 11); predicted characters: 4,389
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.4258 [0.4031, 0.4482] | 0.4173 | 0.4137 [0.3943, 0.4308] |
| bag_recall | 0.3139 [0.2905, 0.3365] | 0.3120 | 0.3218 [0.3029, 0.3399] |
| bag_f1 | 0.3614 [0.3384, 0.3831] | 0.3549 | 0.3611 [0.3423, 0.3781] |
| cer_seq | 0.9368 [0.9253, 0.9477] | 0.9372 | 0.9354 [0.9238, 0.9466] |
| char_coverage | 0.9963 [0.9922, 0.9984] | 0.9961 | 0.9966 [0.9949, 0.9975] |
| vocab_coverage | 0.4983 [0.4974, 0.4992] | 0.4984 | 0.4989 [0.4982, 0.4998] |
| bag_recall_invocab | 0.6299 [0.5833, 0.6753] | 0.6257 | 0.6449 [0.6071, 0.6815] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.4258 | 0.3139 | 0.3614 [0.3384, 0.3831] | 0.6272 |
| unihan | 9,144 | 51 | 0.4375 | 0.3225 | 0.3713 [0.3477, 0.3938] | 0.6443 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.6272 [0.5802, 0.6726] | 0.9956 | 0.9946 |
| Hangul syllables (precomposed) | 2,269 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9978 |
| Archaic Hangul (conjoining jamo) | 705 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9986 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.3204 | 0.2649 | 0.9335 |
| 002 | 3 | 0.3935 | 0.3500 | 0.9400 |
| 003 | 3 | 0.2710 | 0.2326 | 0.9482 |
| 004 | 1 | 0.2595 | 0.2257 | 0.9144 |
| 005 | 3 | 0.4233 | 0.3866 | 0.9455 |
| 006 | 3 | 0.4986 | 0.4707 | 0.9309 |
