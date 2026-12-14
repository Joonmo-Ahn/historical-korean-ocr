# Deployed pipeline (ours) — char-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 11,684
- matching: one-to-one, IoU >= 0.5
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| det_precision | 0.9813 [0.9758, 0.9859] | 0.9813 | 0.9784 [0.9718, 0.9837] |
| det_recall | 0.9840 [0.9822, 0.9859] | 0.9839 | 0.9843 [0.9826, 0.9860] |
| det_f1 | 0.9826 [0.9794, 0.9856] | 0.9825 | 0.9812 [0.9773, 0.9846] |
| e2e_precision | 0.9048 [0.8964, 0.9122] | 0.9046 | 0.8945 [0.8844, 0.9027] |
| e2e_recall | 0.9074 [0.9020, 0.9124] | 0.9066 | 0.8995 [0.8938, 0.9045] |
| e2e_f1 | 0.9061 [0.8993, 0.9121] | 0.9055 | 0.8969 [0.8889, 0.9035] |
| rec_acc_matched | 0.9221 [0.9172, 0.9268] | 0.9214 | 0.9138 [0.9082, 0.9189] |
| cer_aligned | 0.1114 [0.1030, 0.1212] | 0.1127 | 0.1226 [0.1131, 0.1355] |
| bag_precision | 0.9055 [0.8973, 0.9126] | 0.9053 | 0.8951 [0.8854, 0.9031] |
| bag_recall | 0.9081 [0.9029, 0.9130] | 0.9073 | 0.9002 [0.8947, 0.9051] |
| bag_f1 | 0.9068 [0.9003, 0.9126] | 0.9062 | 0.8976 [0.8899, 0.9040] |
| cer_seq | 0.9772 [0.9742, 0.9802] | 0.9773 | 0.9783 [0.9754, 0.9816] |
| order_agreement | 0.2341 [0.2266, 0.2429] | 0.2345 | 0.2355 [0.2301, 0.2412] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | E2E precision | E2E recall | E2E F1 [95% CI] | CER aligned [95% CI] | Chinese-character e2e recall |
|---|---|---|---|---|---|---|---|
| strict | – | 0 | 0.9048 | 0.9074 | 0.9061 [0.8993, 0.9121] | 0.1114 [0.1030, 0.1212] | 0.6953 |
| unihan | 9,144 | 69 | 0.9107 | 0.9133 | 0.9120 [0.9057, 0.9176] | 0.1055 [0.0975, 0.1150] | 0.7185 |

## By script of the reference character (micro)

| Script | N ref | Detection recall | End-to-end recall [95% CI] | Recognition acc. on matched | Bag recall |
|---|---|---|---|---|---|
| Chinese characters | 2,980 | 0.9376 | 0.6953 [0.6763, 0.7135] | 0.7416 | 0.6980 |
| Hangul syllables (precomposed) | 6,794 | 1.0000 | 0.9922 [0.9906, 0.9938] | 0.9922 | 0.9922 |
| Archaic Hangul (conjoining jamo) | 1,877 | 1.0000 | 0.9371 [0.9262, 0.9480] | 0.9371 | 0.9371 |

## By script of the predicted character (micro)

| Script | N pred | End-to-end precision | Unmatched predictions (insertions) |
|---|---|---|---|
| Chinese characters | 2,365 | 0.8761 | 2 |
| Hangul syllables (precomposed) | 7,376 | 0.9139 | 171 |
| Archaic Hangul (conjoining jamo) | 1,941 | 0.9062 | 46 |
| Other | 2 | 0.0000 | 0 |

## Error budget (micro)

| | Count | Share of reference |
|---|---|---|
| Correct (box and label) | 10,572 | 0.9074 |
| Substitution (box matched, label wrong) | 893 | 0.0766 |
| Deletion (reference character not detected) | 186 | 0.0160 |
| Insertion (prediction without reference) | 219 | 0.0188 |

## Routing of matched characters (reference script > recognizer branch)

| Reference script > branch | Matched | Correct | Accuracy |
|---|---|---|---|
| hangul>old | 6,794 | 6,741 | 0.9922 |
| hanja>kuk | 2,365 | 2,072 | 0.8761 |
| hanja>old | 429 | 0 | 0.0000 |
| old_hangul>old | 1,877 | 1,759 | 0.9371 |

## Per volume (micro inside the volume)

| Volume | Pages | e2e_f1 | cer_aligned | bag_f1 | cer_seq |
|---|---|---|---|---|---|
| 001 | 10 | 0.9244 | 0.0869 | 0.9251 | 0.9715 |
| 002 | 3 | 0.9530 | 0.0529 | 0.9530 | 0.9712 |
| 003 | 3 | 0.9002 | 0.1176 | 0.9002 | 0.9800 |
| 004 | 1 | 0.8913 | 0.1174 | 0.8913 | 0.9667 |
| 005 | 3 | 0.8791 | 0.1391 | 0.8810 | 0.9792 |
| 006 | 3 | 0.8336 | 0.2218 | 0.8349 | 1.0014 |
