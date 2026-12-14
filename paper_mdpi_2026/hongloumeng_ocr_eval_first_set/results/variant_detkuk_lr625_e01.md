# detkuk_lr625_e01 — char-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 4,835
- matching: one-to-one, IoU >= 0.5
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| det_precision | 0.9892 [0.9849, 0.9928] | 0.9893 | 0.9892 [0.9849, 0.9928] |
| det_recall | 0.9731 [0.9689, 0.9768] | 0.9730 | 0.9731 [0.9689, 0.9768] |
| det_f1 | 0.9811 [0.9786, 0.9832] | 0.9810 | 0.9811 [0.9786, 0.9832] |
| e2e_precision | 0.9220 [0.9134, 0.9299] | 0.9217 | 0.9220 [0.9134, 0.9299] |
| e2e_recall | 0.9070 [0.8964, 0.9168] | 0.9066 | 0.9070 [0.8964, 0.9168] |
| e2e_f1 | 0.9145 [0.9053, 0.9230] | 0.9141 | 0.9145 [0.9053, 0.9230] |
| rec_acc_matched | 0.9321 [0.9235, 0.9398] | 0.9318 | 0.9321 [0.9235, 0.9398] |
| cer_aligned | 0.1036 [0.0939, 0.1139] | 0.1040 | 0.1036 [0.0939, 0.1139] |
| bag_precision | 0.9247 [0.9159, 0.9331] | 0.9244 | 0.9247 [0.9159, 0.9331] |
| bag_recall | 0.9097 [0.8989, 0.9199] | 0.9092 | 0.9097 [0.8989, 0.9199] |
| bag_f1 | 0.9171 [0.9077, 0.9260] | 0.9167 | 0.9171 [0.9077, 0.9260] |
| cer_seq | 0.9697 [0.9647, 0.9741] | 0.9696 | 0.9697 [0.9647, 0.9741] |
| order_agreement | 0.2398 [0.2248, 0.2589] | 0.2402 | 0.2398 [0.2248, 0.2589] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | E2E precision | E2E recall | E2E F1 [95% CI] | CER aligned [95% CI] | Chinese-character e2e recall |
|---|---|---|---|---|---|---|---|
| strict | – | 0 | 0.9220 | 0.9070 | 0.9145 [0.9053, 0.9230] | 0.1036 [0.0939, 0.1139] | 0.6843 |
| unihan | 9,144 | 26 | 0.9274 | 0.9123 | 0.9198 [0.9116, 0.9277] | 0.0983 [0.0893, 0.1076] | 0.7054 |

## By script of the reference character (micro)

| Script | N ref | Detection recall | End-to-end recall [95% CI] | Recognition acc. on matched | Bag recall |
|---|---|---|---|---|---|
| Chinese characters | 1,232 | 0.8929 | 0.6843 [0.6464, 0.7200] | 0.7664 | 0.6948 |
| Hangul syllables (precomposed) | 2,908 | 1.0000 | 0.9935 [0.9906, 0.9960] | 0.9935 | 0.9935 |
| Archaic Hangul (conjoining jamo) | 775 | 1.0000 | 0.9368 [0.9219, 0.9501] | 0.9368 | 0.9368 |

## By script of the predicted character (micro)

| Script | N pred | End-to-end precision | Unmatched predictions (insertions) |
|---|---|---|---|
| Chinese characters | 1,043 | 0.8082 | 14 |
| Hangul syllables (precomposed) | 3,034 | 0.9522 | 33 |
| Archaic Hangul (conjoining jamo) | 758 | 0.9578 | 5 |

## Error budget (micro)

| | Count | Share of reference |
|---|---|---|
| Correct (box and label) | 4,458 | 0.9070 |
| Substitution (box matched, label wrong) | 325 | 0.0661 |
| Deletion (reference character not detected) | 132 | 0.0269 |
| Insertion (prediction without reference) | 52 | 0.0106 |

## Routing of matched characters (reference script > recognizer branch)

| Reference script > branch | Matched | Correct | Accuracy |
|---|---|---|---|
| hangul>old | 2,908 | 2,889 | 0.9935 |
| hanja>kuk | 1,030 | 843 | 0.8184 |
| hanja>old | 70 | 0 | 0.0000 |
| old_hangul>old | 775 | 726 | 0.9368 |

## Per volume (micro inside the volume)

| Volume | Pages | e2e_f1 | cer_aligned | bag_f1 | cer_seq |
|---|---|---|---|---|---|
| 001 | 10 | 0.9145 | 0.1036 | 0.9171 | 0.9697 |
