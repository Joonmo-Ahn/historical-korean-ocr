# detkuk_haser2023 — char-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 4,486
- matching: one-to-one, IoU >= 0.5
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| det_precision | 0.9824 [0.9776, 0.9863] | 0.9825 | 0.9824 [0.9776, 0.9863] |
| det_recall | 0.8966 [0.8828, 0.9117] | 0.8967 | 0.8966 [0.8828, 0.9117] |
| det_f1 | 0.9376 [0.9303, 0.9454] | 0.9374 | 0.9376 [0.9303, 0.9454] |
| e2e_precision | 0.9235 [0.9141, 0.9335] | 0.9236 | 0.9235 [0.9141, 0.9335] |
| e2e_recall | 0.8429 [0.8339, 0.8537] | 0.8427 | 0.8429 [0.8339, 0.8537] |
| e2e_f1 | 0.8814 [0.8753, 0.8874] | 0.8811 | 0.8814 [0.8753, 0.8874] |
| rec_acc_matched | 0.9401 [0.9321, 0.9484] | 0.9401 | 0.9401 [0.9321, 0.9484] |
| cer_aligned | 0.1731 [0.1629, 0.1819] | 0.1734 | 0.1731 [0.1629, 0.1819] |
| bag_precision | 0.9273 [0.9179, 0.9371] | 0.9274 | 0.9273 [0.9179, 0.9371] |
| bag_recall | 0.8464 [0.8378, 0.8567] | 0.8462 | 0.8464 [0.8378, 0.8567] |
| bag_f1 | 0.8850 [0.8796, 0.8906] | 0.8847 | 0.8850 [0.8796, 0.8906] |
| cer_seq | 0.9502 [0.9445, 0.9562] | 0.9500 | 0.9502 [0.9445, 0.9562] |
| order_agreement | 0.2564 [0.2377, 0.2785] | 0.2569 | 0.2564 [0.2377, 0.2785] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | E2E precision | E2E recall | E2E F1 [95% CI] | CER aligned [95% CI] | Chinese-character e2e recall |
|---|---|---|---|---|---|---|---|
| strict | – | 0 | 0.9235 | 0.8429 | 0.8814 [0.8753, 0.8874] | 0.1731 [0.1629, 0.1819] | 0.4286 |
| unihan | 9,144 | 14 | 0.9267 | 0.8458 | 0.8844 [0.8780, 0.8908] | 0.1703 [0.1591, 0.1797] | 0.4399 |

## By script of the reference character (micro)

| Script | N ref | Detection recall | End-to-end recall [95% CI] | Recognition acc. on matched | Bag recall |
|---|---|---|---|---|---|
| Chinese characters | 1,232 | 0.5877 | 0.4286 [0.3936, 0.4695] | 0.7293 | 0.4424 |
| Hangul syllables (precomposed) | 2,908 | 1.0000 | 0.9935 [0.9906, 0.9960] | 0.9935 | 0.9935 |
| Archaic Hangul (conjoining jamo) | 775 | 1.0000 | 0.9368 [0.9219, 0.9501] | 0.9368 | 0.9368 |

## By script of the predicted character (micro)

| Script | N pred | End-to-end precision | Unmatched predictions (insertions) |
|---|---|---|---|
| Chinese characters | 695 | 0.7597 | 41 |
| Hangul syllables (precomposed) | 3,033 | 0.9525 | 33 |
| Archaic Hangul (conjoining jamo) | 758 | 0.9578 | 5 |

## Error budget (micro)

| | Count | Share of reference |
|---|---|---|
| Correct (box and label) | 4,143 | 0.8429 |
| Substitution (box matched, label wrong) | 264 | 0.0537 |
| Deletion (reference character not detected) | 508 | 0.1034 |
| Insertion (prediction without reference) | 79 | 0.0161 |

## Routing of matched characters (reference script > recognizer branch)

| Reference script > branch | Matched | Correct | Accuracy |
|---|---|---|---|
| hangul>old | 2,908 | 2,889 | 0.9935 |
| hanja>kuk | 654 | 528 | 0.8073 |
| hanja>old | 70 | 0 | 0.0000 |
| old_hangul>old | 775 | 726 | 0.9368 |

## Per volume (micro inside the volume)

| Volume | Pages | e2e_f1 | cer_aligned | bag_f1 | cer_seq |
|---|---|---|---|---|---|
| 001 | 10 | 0.8814 | 0.1731 | 0.8850 | 0.9502 |
