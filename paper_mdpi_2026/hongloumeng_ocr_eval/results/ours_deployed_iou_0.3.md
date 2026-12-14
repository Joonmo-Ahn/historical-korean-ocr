# Deployed pipeline (ours), IoU 0.3 — char-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 11,684
- matching: one-to-one, IoU >= 0.3
- 95% intervals: stratified page-level bootstrap, B = 0

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| det_precision | 0.9899 | 0.9899 | 0.9883 |
| det_recall | 0.9927 | 0.9927 | 0.9944 |
| det_f1 | 0.9913 | 0.9912 | 0.9913 |
| e2e_precision | 0.9048 | 0.9046 | 0.8945 |
| e2e_recall | 0.9074 | 0.9066 | 0.8995 |
| e2e_f1 | 0.9061 | 0.9055 | 0.8969 |
| rec_acc_matched | 0.9141 | 0.9134 | 0.9047 |
| cer_aligned | 0.1027 | 0.1038 | 0.1125 |
| bag_precision | 0.9055 | 0.9053 | 0.8951 |
| bag_recall | 0.9081 | 0.9073 | 0.9002 |
| bag_f1 | 0.9068 | 0.9062 | 0.8976 |
| cer_seq | 0.9772 | 0.9773 | 0.9783 |
| order_agreement | 0.2322 | 0.2326 | 0.2332 |

## By script of the reference character (micro)

| Script | N ref | Detection recall | End-to-end recall [95% CI] | Recognition acc. on matched | Bag recall |
|---|---|---|---|---|---|
| Chinese characters | 2,980 | 0.9715 | 0.6953 | 0.7157 | 0.6980 |
| Hangul syllables (precomposed) | 6,794 | 1.0000 | 0.9922 | 0.9922 | 0.9922 |
| Archaic Hangul (conjoining jamo) | 1,877 | 1.0000 | 0.9371 | 0.9371 | 0.9371 |

## By script of the predicted character (micro)

| Script | N pred | End-to-end precision | Unmatched predictions (insertions) |
|---|---|---|---|
| Chinese characters | 2,365 | 0.8761 | 2 |
| Hangul syllables (precomposed) | 7,376 | 0.9139 | 94 |
| Archaic Hangul (conjoining jamo) | 1,941 | 0.9062 | 22 |
| Other | 2 | 0.0000 | 0 |

## Error budget (micro)

| | Count | Share of reference |
|---|---|---|
| Correct (box and label) | 10,572 | 0.9074 |
| Substitution (box matched, label wrong) | 994 | 0.0853 |
| Deletion (reference character not detected) | 85 | 0.0073 |
| Insertion (prediction without reference) | 118 | 0.0101 |

## Routing of matched characters (reference script > recognizer branch)

| Reference script > branch | Matched | Correct | Accuracy |
|---|---|---|---|
| hangul>old | 6,794 | 6,741 | 0.9922 |
| hanja>kuk | 2,365 | 2,072 | 0.8761 |
| hanja>old | 530 | 0 | 0.0000 |
| old_hangul>old | 1,877 | 1,759 | 0.9371 |

## Per volume (micro inside the volume)

| Volume | Pages | e2e_f1 | cer_aligned | bag_f1 | cer_seq |
|---|---|---|---|---|---|
| 001 | 10 | 0.9244 | 0.0824 | 0.9251 | 0.9715 |
| 002 | 3 | 0.9530 | 0.0523 | 0.9530 | 0.9712 |
| 003 | 3 | 0.9002 | 0.1047 | 0.9002 | 0.9800 |
| 004 | 1 | 0.8913 | 0.1115 | 0.8913 | 0.9667 |
| 005 | 3 | 0.8791 | 0.1274 | 0.8810 | 0.9792 |
| 006 | 3 | 0.8336 | 0.1967 | 0.8349 | 1.0014 |
