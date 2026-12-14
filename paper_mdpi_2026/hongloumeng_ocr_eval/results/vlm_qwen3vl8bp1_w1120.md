# Qwen3-VL-8B-Instruct p1 (w1120) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 69,920
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.0481 [0.0332, 0.0737] | 0.3048 | 0.1437 [0.1245, 0.2617] |
| bag_recall | 0.2885 [0.2466, 0.3274] | 0.2886 | 0.2889 [0.2514, 0.3223] |
| bag_f1 | 0.0824 [0.0587, 0.1196] | 0.2250 | 0.1319 [0.1078, 0.2168] |
| cer_seq | 5.9886 [4.3606, 7.6033] | 6.0227 | 6.6858 [5.3389, 8.1496] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.0481 | 0.2885 | 0.0824 [0.0587, 0.1196] | 0.8023 |
| unihan | 9,144 | 59 | 0.0489 | 0.2935 | 0.0839 [0.0598, 0.1216] | 0.8221 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.8023 [0.7189, 0.8731] | – | – |
| Hangul syllables (precomposed) | 6,794 | 0.1428 [0.0965, 0.1862] | – | – |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.0756 | 0.2686 | 6.0975 |
| 002 | 3 | 0.4328 | 0.3237 | 0.7153 |
| 003 | 3 | 0.1105 | 0.2758 | 4.0317 |
| 004 | 1 | 0.0360 | 0.2290 | 11.6027 |
| 005 | 3 | 0.0853 | 0.3121 | 6.2614 |
| 006 | 3 | 0.0513 | 0.3243 | 11.4064 |
