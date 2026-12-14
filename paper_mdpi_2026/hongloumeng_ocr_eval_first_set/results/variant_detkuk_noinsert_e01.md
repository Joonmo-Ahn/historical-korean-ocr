# detkuk_noinsert_e01 — char-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 4,855
- matching: one-to-one, IoU >= 0.5
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| det_precision | 0.9889 [0.9851, 0.9923] | 0.9889 | 0.9889 [0.9851, 0.9923] |
| det_recall | 0.9768 [0.9722, 0.9815] | 0.9768 | 0.9768 [0.9722, 0.9815] |
| det_f1 | 0.9828 [0.9803, 0.9853] | 0.9828 | 0.9828 [0.9803, 0.9853] |
| e2e_precision | 0.9209 [0.9128, 0.9288] | 0.9208 | 0.9209 [0.9128, 0.9288] |
| e2e_recall | 0.9097 [0.9017, 0.9175] | 0.9094 | 0.9097 [0.9017, 0.9175] |
| e2e_f1 | 0.9153 [0.9079, 0.9226] | 0.9150 | 0.9153 [0.9079, 0.9226] |
| rec_acc_matched | 0.9313 [0.9236, 0.9390] | 0.9311 | 0.9313 [0.9236, 0.9390] |
| cer_aligned | 0.1013 [0.0935, 0.1091] | 0.1015 | 0.1013 [0.0935, 0.1091] |
| bag_precision | 0.9236 [0.9160, 0.9313] | 0.9234 | 0.9236 [0.9160, 0.9313] |
| bag_recall | 0.9123 [0.9046, 0.9198] | 0.9120 | 0.9123 [0.9046, 0.9198] |
| bag_f1 | 0.9179 [0.9109, 0.9249] | 0.9176 | 0.9179 [0.9109, 0.9249] |
| cer_seq | 0.9697 [0.9649, 0.9745] | 0.9696 | 0.9697 [0.9649, 0.9745] |
| order_agreement | 0.2372 [0.2202, 0.2581] | 0.2378 | 0.2372 [0.2202, 0.2581] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | E2E precision | E2E recall | E2E F1 [95% CI] | CER aligned [95% CI] | Chinese-character e2e recall |
|---|---|---|---|---|---|---|---|
| strict | – | 0 | 0.9209 | 0.9097 | 0.9153 [0.9079, 0.9226] | 0.1013 [0.0935, 0.1091] | 0.6948 |
| unihan | 9,144 | 26 | 0.9263 | 0.9150 | 0.9206 [0.9139, 0.9276] | 0.0960 [0.0884, 0.1030] | 0.7159 |

## By script of the reference character (micro)

| Script | N ref | Detection recall | End-to-end recall [95% CI] | Recognition acc. on matched | Bag recall |
|---|---|---|---|---|---|
| Chinese characters | 1,232 | 0.9075 | 0.6948 [0.6669, 0.7224] | 0.7657 | 0.7054 |
| Hangul syllables (precomposed) | 2,908 | 1.0000 | 0.9935 [0.9906, 0.9960] | 0.9935 | 0.9935 |
| Archaic Hangul (conjoining jamo) | 775 | 1.0000 | 0.9368 [0.9219, 0.9501] | 0.9368 | 0.9368 |

## By script of the predicted character (micro)

| Script | N pred | End-to-end precision | Unmatched predictions (insertions) |
|---|---|---|---|
| Chinese characters | 1,064 | 0.8045 | 16 |
| Hangul syllables (precomposed) | 3,033 | 0.9525 | 33 |
| Archaic Hangul (conjoining jamo) | 758 | 0.9578 | 5 |

## Error budget (micro)

| | Count | Share of reference |
|---|---|---|
| Correct (box and label) | 4,471 | 0.9097 |
| Substitution (box matched, label wrong) | 330 | 0.0671 |
| Deletion (reference character not detected) | 114 | 0.0232 |
| Insertion (prediction without reference) | 54 | 0.0110 |

## Routing of matched characters (reference script > recognizer branch)

| Reference script > branch | Matched | Correct | Accuracy |
|---|---|---|---|
| hangul>old | 2,908 | 2,889 | 0.9935 |
| hanja>kuk | 1,048 | 856 | 0.8168 |
| hanja>old | 70 | 0 | 0.0000 |
| old_hangul>old | 775 | 726 | 0.9368 |

## Per volume (micro inside the volume)

| Volume | Pages | e2e_f1 | cer_aligned | bag_f1 | cer_seq |
|---|---|---|---|---|---|
| 001 | 10 | 0.9153 | 0.1013 | 0.9179 | 0.9697 |
