# recold_e100 — char-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 4,879
- matching: one-to-one, IoU >= 0.5
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| det_precision | 0.9920 [0.9876, 0.9953] | 0.9920 | 0.9920 [0.9876, 0.9953] |
| det_recall | 0.9847 [0.9816, 0.9877] | 0.9846 | 0.9847 [0.9816, 0.9877] |
| det_f1 | 0.9884 [0.9848, 0.9911] | 0.9883 | 0.9884 [0.9848, 0.9911] |
| e2e_precision | 0.9053 [0.8938, 0.9152] | 0.9050 | 0.9053 [0.8938, 0.9152] |
| e2e_recall | 0.8987 [0.8875, 0.9096] | 0.8983 | 0.8987 [0.8875, 0.9096] |
| e2e_f1 | 0.9020 [0.8906, 0.9123] | 0.9016 | 0.9020 [0.8906, 0.9123] |
| rec_acc_matched | 0.9126 [0.9032, 0.9217] | 0.9123 | 0.9126 [0.9032, 0.9217] |
| cer_aligned | 0.1093 [0.0972, 0.1234] | 0.1097 | 0.1093 [0.0972, 0.1234] |
| bag_precision | 0.9065 [0.8947, 0.9164] | 0.9062 | 0.9065 [0.8947, 0.9164] |
| bag_recall | 0.8999 [0.8884, 0.9107] | 0.8995 | 0.8999 [0.8884, 0.9107] |
| bag_f1 | 0.9032 [0.8916, 0.9135] | 0.9028 | 0.9032 [0.8916, 0.9135] |
| cer_seq | 0.9731 [0.9683, 0.9775] | 0.9730 | 0.9731 [0.9683, 0.9775] |
| order_agreement | 0.2386 [0.2237, 0.2573] | 0.2390 | 0.2386 [0.2237, 0.2573] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | E2E precision | E2E recall | E2E F1 [95% CI] | CER aligned [95% CI] | Chinese-character e2e recall |
|---|---|---|---|---|---|---|---|
| strict | – | 0 | 0.9053 | 0.8987 | 0.9020 [0.8906, 0.9123] | 0.1093 [0.0972, 0.1234] | 0.7403 |
| unihan | 9,144 | 26 | 0.9106 | 0.9040 | 0.9073 [0.8963, 0.9173] | 0.1040 [0.0924, 0.1179] | 0.7614 |

## By script of the reference character (micro)

| Script | N ref | Detection recall | End-to-end recall [95% CI] | Recognition acc. on matched | Bag recall |
|---|---|---|---|---|---|
| Chinese characters | 1,232 | 0.9391 | 0.7403 [0.7076, 0.7708] | 0.7882 | 0.7427 |
| Hangul syllables (precomposed) | 2,908 | 1.0000 | 0.9694 [0.9612, 0.9762] | 0.9694 | 0.9704 |
| Archaic Hangul (conjoining jamo) | 775 | 1.0000 | 0.8852 [0.8639, 0.9035] | 0.8852 | 0.8852 |

## By script of the predicted character (micro)

| Script | N pred | End-to-end precision | Unmatched predictions (insertions) |
|---|---|---|---|
| Chinese characters | 1,087 | 0.8390 | 1 |
| Hangul syllables (precomposed) | 3,048 | 0.9249 | 33 |
| Archaic Hangul (conjoining jamo) | 743 | 0.9233 | 5 |
| Other | 1 | 0.0000 | 0 |

## Error budget (micro)

| | Count | Share of reference |
|---|---|---|
| Correct (box and label) | 4,417 | 0.8987 |
| Substitution (box matched, label wrong) | 423 | 0.0861 |
| Deletion (reference character not detected) | 75 | 0.0153 |
| Insertion (prediction without reference) | 39 | 0.0079 |

## Routing of matched characters (reference script > recognizer branch)

| Reference script > branch | Matched | Correct | Accuracy |
|---|---|---|---|
| hangul>old | 2,908 | 2,819 | 0.9694 |
| hanja>kuk | 1,087 | 912 | 0.8390 |
| hanja>old | 70 | 0 | 0.0000 |
| old_hangul>old | 775 | 686 | 0.8852 |

## Per volume (micro inside the volume)

| Volume | Pages | e2e_f1 | cer_aligned | bag_f1 | cer_seq |
|---|---|---|---|---|---|
| 001 | 10 | 0.9020 | 0.1093 | 0.9032 | 0.9731 |
