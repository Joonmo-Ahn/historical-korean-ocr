# Deployed pipeline (ours), IoU 0.9 — char-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 11,684
- matching: one-to-one, IoU >= 0.9
- 95% intervals: stratified page-level bootstrap, B = 0

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| det_precision | 0.9621 | 0.9620 | 0.9571 |
| det_recall | 0.9648 | 0.9643 | 0.9627 |
| det_f1 | 0.9634 | 0.9631 | 0.9598 |
| e2e_precision | 0.9034 | 0.9032 | 0.8935 |
| e2e_recall | 0.9059 | 0.9051 | 0.8985 |
| e2e_f1 | 0.9046 | 0.9041 | 0.8959 |
| rec_acc_matched | 0.9390 | 0.9385 | 0.9332 |
| cer_aligned | 0.1321 | 0.1337 | 0.1453 |
| bag_precision | 0.9055 | 0.9053 | 0.8951 |
| bag_recall | 0.9081 | 0.9073 | 0.9002 |
| bag_f1 | 0.9068 | 0.9062 | 0.8976 |
| cer_seq | 0.9772 | 0.9773 | 0.9783 |
| order_agreement | 0.2384 | 0.2389 | 0.2406 |

## By script of the reference character (micro)

| Script | N ref | Detection recall | End-to-end recall [95% CI] | Recognition acc. on matched | Bag recall |
|---|---|---|---|---|---|
| Chinese characters | 2,980 | 0.8678 | 0.6936 | 0.7993 | 0.6980 |
| Hangul syllables (precomposed) | 6,794 | 0.9994 | 0.9919 | 0.9925 | 0.9922 |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.9936 | 0.9318 | 0.9378 | 0.9371 |

## By script of the predicted character (micro)

| Script | N pred | End-to-end precision | Unmatched predictions (insertions) |
|---|---|---|---|
| Chinese characters | 2,365 | 0.8740 | 16 |
| Hangul syllables (precomposed) | 7,376 | 0.9136 | 326 |
| Archaic Hangul (conjoining jamo) | 1,941 | 0.9011 | 100 |
| Other | 2 | 0.0000 | 1 |

## Error budget (micro)

| | Count | Share of reference |
|---|---|---|
| Correct (box and label) | 10,555 | 0.9059 |
| Substitution (box matched, label wrong) | 686 | 0.0589 |
| Deletion (reference character not detected) | 410 | 0.0352 |
| Insertion (prediction without reference) | 443 | 0.0380 |

## Routing of matched characters (reference script > recognizer branch)

| Reference script > branch | Matched | Correct | Accuracy |
|---|---|---|---|
| hangul>old | 6,790 | 6,739 | 0.9925 |
| hanja>kuk | 2,350 | 2,067 | 0.8796 |
| hanja>old | 236 | 0 | 0.0000 |
| old_hangul>old | 1,865 | 1,749 | 0.9378 |

## Per volume (micro inside the volume)

| Volume | Pages | e2e_f1 | cer_aligned | bag_f1 | cer_seq |
|---|---|---|---|---|---|
| 001 | 10 | 0.9222 | 0.1019 | 0.9251 | 0.9715 |
| 002 | 3 | 0.9518 | 0.0583 | 0.9530 | 0.9712 |
| 003 | 3 | 0.8995 | 0.1395 | 0.9002 | 0.9800 |
| 004 | 1 | 0.8913 | 0.1331 | 0.8913 | 0.9667 |
| 005 | 3 | 0.8784 | 0.1612 | 0.8810 | 0.9792 |
| 006 | 3 | 0.8323 | 0.2775 | 0.8349 | 1.0014 |
