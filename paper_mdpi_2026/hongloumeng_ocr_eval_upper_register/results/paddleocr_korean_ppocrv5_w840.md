# PaddleOCR korean (w840) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 5,954 (ignored records: 11); predicted characters: 3,129
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.5379 [0.5224, 0.5516] | 0.5387 | 0.5293 [0.5166, 0.5407] |
| bag_recall | 0.2827 [0.2769, 0.2880] | 0.2824 | 0.2803 [0.2739, 0.2860] |
| bag_f1 | 0.3706 [0.3622, 0.3780] | 0.3704 | 0.3664 [0.3581, 0.3738] |
| cer_seq | 0.9281 [0.9252, 0.9310] | 0.9281 | 0.9276 [0.9250, 0.9305] |
| char_coverage | 0.9909 [0.9833, 0.9983] | 0.9903 | 0.9944 [0.9913, 0.9973] |
| vocab_coverage | 0.3811 [0.3733, 0.3883] | 0.3817 | 0.3689 [0.3616, 0.3757] |
| bag_recall_invocab | 0.7417 [0.7300, 0.7525] | 0.7423 | 0.7609 [0.7516, 0.7698] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.5379 | 0.2827 | 0.3706 [0.3622, 0.3780] | 0.0000 |
| unihan | 9,144 | 0 | 0.5379 | 0.2827 | 0.3706 [0.3622, 0.3780] | 0.0000 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9893 |
| Hangul syllables (precomposed) | 2,269 | 0.7417 [0.7300, 0.7525] | 1.0000 | 0.9912 |
| Archaic Hangul (conjoining jamo) | 705 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9972 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.3701 | 0.2819 | 0.9266 |
| 002 | 3 | 0.3830 | 0.2911 | 0.9244 |
| 003 | 3 | 0.3627 | 0.2731 | 0.9305 |
| 004 | 1 | 0.3342 | 0.2607 | 0.9183 |
| 005 | 3 | 0.3776 | 0.2902 | 0.9392 |
| 006 | 3 | 0.3709 | 0.2846 | 0.9269 |
