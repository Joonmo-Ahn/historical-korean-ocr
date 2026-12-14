# PaddleOCR korean (w720) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 5,402
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.5479 [0.5339, 0.5617] | 0.5504 | 0.5460 [0.5357, 0.5574] |
| bag_recall | 0.2541 [0.2422, 0.2665] | 0.2531 | 0.2521 [0.2416, 0.2630] |
| bag_f1 | 0.3472 [0.3348, 0.3595] | 0.3451 | 0.3441 [0.3341, 0.3540] |
| cer_seq | 0.9258 [0.9224, 0.9294] | 0.9260 | 0.9256 [0.9226, 0.9287] |
| char_coverage | 0.9911 [0.9873, 0.9946] | 0.9908 | 0.9891 [0.9875, 0.9905] |
| vocab_coverage | 0.5831 [0.5766, 0.5899] | 0.5834 | 0.5783 [0.5712, 0.5860] |
| bag_recall_invocab | 0.4357 [0.4153, 0.4572] | 0.4343 | 0.4358 [0.4171, 0.4553] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.5479 | 0.2541 | 0.3472 [0.3348, 0.3595] | 0.0000 |
| unihan | 9,144 | 0 | 0.5479 | 0.2541 | 0.3472 [0.3348, 0.3595] | 0.0000 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9775 |
| Hangul syllables (precomposed) | 6,794 | 0.4357 [0.4153, 0.4572] | 1.0000 | 0.9956 |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9963 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.3365 | 0.2442 | 0.9280 |
| 002 | 3 | 0.3873 | 0.3039 | 0.9177 |
| 003 | 3 | 0.3475 | 0.2539 | 0.9238 |
| 004 | 1 | 0.2948 | 0.2094 | 0.9295 |
| 005 | 3 | 0.3377 | 0.2406 | 0.9311 |
| 006 | 3 | 0.3607 | 0.2605 | 0.9233 |
