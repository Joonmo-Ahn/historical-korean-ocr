# Deployed pipeline (ours), IoU 0.7 — char-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 11,684
- matching: one-to-one, IoU >= 0.7
- 95% intervals: stratified page-level bootstrap, B = 0

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| det_precision | 0.9709 | 0.9708 | 0.9660 |
| det_recall | 0.9737 | 0.9732 | 0.9717 |
| det_f1 | 0.9723 | 0.9719 | 0.9688 |
| e2e_precision | 0.9047 | 0.9045 | 0.8944 |
| e2e_recall | 0.9073 | 0.9065 | 0.8994 |
| e2e_f1 | 0.9060 | 0.9054 | 0.8968 |
| rec_acc_matched | 0.9319 | 0.9312 | 0.9254 |
| cer_aligned | 0.1219 | 0.1234 | 0.1353 |
| bag_precision | 0.9055 | 0.9053 | 0.8951 |
| bag_recall | 0.9081 | 0.9073 | 0.9002 |
| bag_f1 | 0.9068 | 0.9062 | 0.8976 |
| cer_seq | 0.9772 | 0.9773 | 0.9783 |
| order_agreement | 0.2365 | 0.2370 | 0.2385 |

## By script of the reference character (micro)

| Script | N ref | Detection recall | End-to-end recall [95% CI] | Recognition acc. on matched | Bag recall |
|---|---|---|---|---|---|
| Chinese characters | 2,980 | 0.8973 | 0.6953 | 0.7749 | 0.6980 |
| Hangul syllables (precomposed) | 6,794 | 1.0000 | 0.9922 | 0.9922 | 0.9922 |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.9995 | 0.9366 | 0.9371 | 0.9371 |

## By script of the predicted character (micro)

| Script | N pred | End-to-end precision | Unmatched predictions (insertions) |
|---|---|---|---|
| Chinese characters | 2,365 | 0.8761 | 3 |
| Hangul syllables (precomposed) | 7,376 | 0.9139 | 261 |
| Archaic Hangul (conjoining jamo) | 1,941 | 0.9057 | 75 |
| Other | 2 | 0.0000 | 1 |

## Error budget (micro)

| | Count | Share of reference |
|---|---|---|
| Correct (box and label) | 10,571 | 0.9073 |
| Substitution (box matched, label wrong) | 773 | 0.0663 |
| Deletion (reference character not detected) | 307 | 0.0263 |
| Insertion (prediction without reference) | 340 | 0.0292 |

## Routing of matched characters (reference script > recognizer branch)

| Reference script > branch | Matched | Correct | Accuracy |
|---|---|---|---|
| hangul>old | 6,794 | 6,741 | 0.9922 |
| hanja>kuk | 2,363 | 2,072 | 0.8769 |
| hanja>old | 311 | 0 | 0.0000 |
| old_hangul>old | 1,876 | 1,758 | 0.9371 |

## Per volume (micro inside the volume)

| Volume | Pages | e2e_f1 | cer_aligned | bag_f1 | cer_seq |
|---|---|---|---|---|---|
| 001 | 10 | 0.9244 | 0.0930 | 0.9251 | 0.9715 |
| 002 | 3 | 0.9530 | 0.0535 | 0.9530 | 0.9712 |
| 003 | 3 | 0.9002 | 0.1273 | 0.9002 | 0.9800 |
| 004 | 1 | 0.8913 | 0.1311 | 0.8913 | 0.9667 |
| 005 | 3 | 0.8791 | 0.1541 | 0.8810 | 0.9792 |
| 006 | 3 | 0.8329 | 0.2531 | 0.8349 | 1.0014 |
