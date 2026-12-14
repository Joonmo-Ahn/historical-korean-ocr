# PaddleOCR korean (w840) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 4,549
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.5694 [0.5518, 0.5857] | 0.5663 | 0.5745 [0.5619, 0.5864] |
| bag_recall | 0.2223 [0.2117, 0.2332] | 0.2210 | 0.2259 [0.2168, 0.2354] |
| bag_f1 | 0.3198 [0.3070, 0.3325] | 0.3170 | 0.3239 [0.3126, 0.3349] |
| cer_seq | 0.9292 [0.9250, 0.9333] | 0.9296 | 0.9266 [0.9232, 0.9298] |
| char_coverage | 0.9969 [0.9960, 0.9974] | 0.9968 | 0.9917 [0.9913, 0.9919] |
| vocab_coverage | 0.5831 [0.5766, 0.5899] | 0.5834 | 0.5783 [0.5712, 0.5860] |
| bag_recall_invocab | 0.3812 [0.3630, 0.4001] | 0.3793 | 0.3909 [0.3764, 0.4066] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.5694 | 0.2223 | 0.3198 [0.3070, 0.3325] | 0.0000 |
| unihan | 9,144 | 0 | 0.5694 | 0.2223 | 0.3198 [0.3070, 0.3325] | 0.0000 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9950 |
| Hangul syllables (precomposed) | 6,794 | 0.3812 [0.3630, 0.4001] | 1.0000 | 0.9975 |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9979 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.3099 | 0.2149 | 0.9318 |
| 002 | 3 | 0.3851 | 0.2793 | 0.9147 |
| 003 | 3 | 0.3063 | 0.2125 | 0.9270 |
| 004 | 1 | 0.3403 | 0.2387 | 0.9119 |
| 005 | 3 | 0.3126 | 0.2146 | 0.9363 |
| 006 | 3 | 0.2890 | 0.1954 | 0.9376 |
