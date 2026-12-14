# PaddleOCR ppocrv6 (w1400) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 5,954 (ignored records: 11); predicted characters: 5,561
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.4922 [0.4858, 0.4990] | 0.4921 | 0.4961 [0.4914, 0.5014] |
| bag_recall | 0.4597 [0.4468, 0.4710] | 0.4600 | 0.4677 [0.4620, 0.4731] |
| bag_f1 | 0.4754 [0.4663, 0.4838] | 0.4751 | 0.4814 [0.4767, 0.4862] |
| cer_seq | 0.9605 [0.9528, 0.9678] | 0.9605 | 0.9599 [0.9534, 0.9664] |
| char_coverage | 0.9983 [0.9983, 0.9984] | 0.9983 | 0.9974 [0.9973, 0.9975] |
| vocab_coverage | 0.4983 [0.4974, 0.4992] | 0.4984 | 0.4989 [0.4982, 0.4998] |
| bag_recall_invocab | 0.9225 [0.8965, 0.9452] | 0.9228 | 0.9374 [0.9261, 0.9480] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.4922 | 0.4597 | 0.4754 [0.4663, 0.4838] | 0.9185 |
| unihan | 9,144 | 65 | 0.5039 | 0.4706 | 0.4867 [0.4784, 0.4941] | 0.9403 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.9185 [0.8928, 0.9409] | 0.9956 | 0.9966 |
| Hangul syllables (precomposed) | 2,269 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |
| Archaic Hangul (conjoining jamo) | 705 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.4592 | 0.4402 | 0.9602 |
| 002 | 3 | 0.4818 | 0.4700 | 0.9689 |
| 003 | 3 | 0.4884 | 0.4779 | 0.9772 |
| 004 | 1 | 0.4783 | 0.4708 | 0.9572 |
| 005 | 3 | 0.4826 | 0.4740 | 0.9569 |
| 006 | 3 | 0.4983 | 0.4734 | 0.9388 |
