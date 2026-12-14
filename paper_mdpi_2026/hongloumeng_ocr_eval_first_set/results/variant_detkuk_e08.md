# detkuk_e08 — char-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 4,633
- matching: one-to-one, IoU >= 0.5
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| det_precision | 0.9916 [0.9869, 0.9951] | 0.9915 | 0.9916 [0.9869, 0.9951] |
| det_recall | 0.9347 [0.9237, 0.9430] | 0.9340 | 0.9347 [0.9237, 0.9430] |
| det_f1 | 0.9623 [0.9557, 0.9676] | 0.9618 | 0.9623 [0.9557, 0.9676] |
| e2e_precision | 0.9309 [0.9229, 0.9391] | 0.9305 | 0.9309 [0.9229, 0.9391] |
| e2e_recall | 0.8775 [0.8629, 0.8893] | 0.8766 | 0.8775 [0.8629, 0.8893] |
| e2e_f1 | 0.9034 [0.8925, 0.9130] | 0.9027 | 0.9034 [0.8925, 0.9130] |
| rec_acc_matched | 0.9388 [0.9317, 0.9462] | 0.9385 | 0.9388 [0.9317, 0.9462] |
| cer_aligned | 0.1304 [0.1176, 0.1461] | 0.1314 | 0.1304 [0.1176, 0.1461] |
| bag_precision | 0.9327 [0.9254, 0.9402] | 0.9323 | 0.9327 [0.9254, 0.9402] |
| bag_recall | 0.8791 [0.8651, 0.8905] | 0.8783 | 0.8791 [0.8651, 0.8905] |
| bag_f1 | 0.9051 [0.8948, 0.9141] | 0.9044 | 0.9051 [0.8948, 0.9141] |
| cer_seq | 0.9558 [0.9513, 0.9602] | 0.9556 | 0.9558 [0.9513, 0.9602] |
| order_agreement | 0.2501 [0.2342, 0.2694] | 0.2507 | 0.2501 [0.2342, 0.2694] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | E2E precision | E2E recall | E2E F1 [95% CI] | CER aligned [95% CI] | Chinese-character e2e recall |
|---|---|---|---|---|---|---|---|
| strict | – | 0 | 0.9309 | 0.8775 | 0.9034 [0.8925, 0.9130] | 0.1304 [0.1176, 0.1461] | 0.5666 |
| unihan | 9,144 | 19 | 0.9350 | 0.8814 | 0.9074 [0.8981, 0.9160] | 0.1266 [0.1147, 0.1407] | 0.5820 |

## By script of the reference character (micro)

| Script | N ref | Detection recall | End-to-end recall [95% CI] | Recognition acc. on matched | Bag recall |
|---|---|---|---|---|---|
| Chinese characters | 1,232 | 0.7394 | 0.5666 [0.5093, 0.6129] | 0.7662 | 0.5731 |
| Hangul syllables (precomposed) | 2,908 | 1.0000 | 0.9935 [0.9906, 0.9960] | 0.9935 | 0.9935 |
| Archaic Hangul (conjoining jamo) | 775 | 1.0000 | 0.9368 [0.9219, 0.9501] | 0.9368 | 0.9368 |

## By script of the predicted character (micro)

| Script | N pred | End-to-end precision | Unmatched predictions (insertions) |
|---|---|---|---|
| Chinese characters | 842 | 0.8290 | 1 |
| Hangul syllables (precomposed) | 3,033 | 0.9525 | 33 |
| Archaic Hangul (conjoining jamo) | 758 | 0.9578 | 5 |

## Error budget (micro)

| | Count | Share of reference |
|---|---|---|
| Correct (box and label) | 4,313 | 0.8775 |
| Substitution (box matched, label wrong) | 281 | 0.0572 |
| Deletion (reference character not detected) | 321 | 0.0653 |
| Insertion (prediction without reference) | 39 | 0.0079 |

## Routing of matched characters (reference script > recognizer branch)

| Reference script > branch | Matched | Correct | Accuracy |
|---|---|---|---|
| hangul>old | 2,908 | 2,889 | 0.9935 |
| hanja>kuk | 841 | 698 | 0.8300 |
| hanja>old | 70 | 0 | 0.0000 |
| old_hangul>old | 775 | 726 | 0.9368 |

## Per volume (micro inside the volume)

| Volume | Pages | e2e_f1 | cer_aligned | bag_f1 | cer_seq |
|---|---|---|---|---|---|
| 001 | 10 | 0.9034 | 0.1304 | 0.9051 | 0.9558 |
