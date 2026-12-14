# PaddleOCR korean (w960) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 5,954 (ignored records: 11); predicted characters: 3,280
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.5299 [0.5141, 0.5454] | 0.5307 | 0.5324 [0.5161, 0.5497] |
| bag_recall | 0.2919 [0.2846, 0.2986] | 0.2916 | 0.2910 [0.2833, 0.2980] |
| bag_f1 | 0.3764 [0.3669, 0.3853] | 0.3762 | 0.3763 [0.3659, 0.3862] |
| cer_seq | 0.9269 [0.9229, 0.9308] | 0.9271 | 0.9254 [0.9226, 0.9283] |
| char_coverage | 0.9963 [0.9922, 0.9984] | 0.9963 | 0.9966 [0.9950, 0.9975] |
| vocab_coverage | 0.3811 [0.3733, 0.3883] | 0.3817 | 0.3689 [0.3616, 0.3757] |
| bag_recall_invocab | 0.7660 [0.7479, 0.7840] | 0.7672 | 0.7907 [0.7776, 0.8036] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.5299 | 0.2919 | 0.3764 [0.3669, 0.3853] | 0.0000 |
| unihan | 9,144 | 0 | 0.5299 | 0.2919 | 0.3764 [0.3669, 0.3853] | 0.0000 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9943 |
| Hangul syllables (precomposed) | 2,269 | 0.7660 [0.7479, 0.7840] | 1.0000 | 0.9982 |
| Archaic Hangul (conjoining jamo) | 705 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9986 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.3734 | 0.2913 | 0.9262 |
| 002 | 3 | 0.3851 | 0.2989 | 0.9244 |
| 003 | 3 | 0.3813 | 0.2895 | 0.9254 |
| 004 | 1 | 0.3678 | 0.2840 | 0.9105 |
| 005 | 3 | 0.3817 | 0.2966 | 0.9379 |
| 006 | 3 | 0.3685 | 0.2859 | 0.9282 |
