# detkuk_1000p_e17 — char-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 4,567
- matching: one-to-one, IoU >= 0.5
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| det_precision | 0.9899 [0.9851, 0.9941] | 0.9898 | 0.9899 [0.9851, 0.9941] |
| det_recall | 0.9198 [0.9096, 0.9295] | 0.9198 | 0.9198 [0.9096, 0.9295] |
| det_f1 | 0.9536 [0.9477, 0.9594] | 0.9534 | 0.9536 [0.9477, 0.9594] |
| e2e_precision | 0.9288 [0.9200, 0.9373] | 0.9287 | 0.9288 [0.9200, 0.9373] |
| e2e_recall | 0.8631 [0.8553, 0.8701] | 0.8629 | 0.8631 [0.8553, 0.8701] |
| e2e_f1 | 0.8947 [0.8887, 0.9007] | 0.8945 | 0.8947 [0.8887, 0.9007] |
| rec_acc_matched | 0.9383 [0.9324, 0.9447] | 0.9382 | 0.9383 [0.9324, 0.9447] |
| cer_aligned | 0.1463 [0.1368, 0.1558] | 0.1466 | 0.1463 [0.1368, 0.1558] |
| bag_precision | 0.9306 [0.9222, 0.9385] | 0.9305 | 0.9306 [0.9222, 0.9385] |
| bag_recall | 0.8647 [0.8577, 0.8711] | 0.8646 | 0.8647 [0.8577, 0.8711] |
| bag_f1 | 0.8964 [0.8911, 0.9016] | 0.8963 | 0.8964 [0.8911, 0.9016] |
| cer_seq | 0.9530 [0.9473, 0.9582] | 0.9529 | 0.9530 [0.9473, 0.9582] |
| order_agreement | 0.2528 [0.2360, 0.2746] | 0.2534 | 0.2528 [0.2360, 0.2746] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | E2E precision | E2E recall | E2E F1 [95% CI] | CER aligned [95% CI] | Chinese-character e2e recall |
|---|---|---|---|---|---|---|---|
| strict | – | 0 | 0.9288 | 0.8631 | 0.8947 [0.8887, 0.9007] | 0.1463 [0.1368, 0.1558] | 0.5089 |
| unihan | 9,144 | 24 | 0.9341 | 0.8680 | 0.8998 [0.8938, 0.9056] | 0.1414 [0.1322, 0.1508] | 0.5284 |

## By script of the reference character (micro)

| Script | N ref | Detection recall | End-to-end recall [95% CI] | Recognition acc. on matched | Bag recall |
|---|---|---|---|---|---|
| Chinese characters | 1,232 | 0.6802 | 0.5089 [0.4800, 0.5391] | 0.7482 | 0.5154 |
| Hangul syllables (precomposed) | 2,908 | 1.0000 | 0.9935 [0.9906, 0.9960] | 0.9935 | 0.9935 |
| Archaic Hangul (conjoining jamo) | 775 | 1.0000 | 0.9368 [0.9219, 0.9501] | 0.9368 | 0.9368 |

## By script of the predicted character (micro)

| Script | N pred | End-to-end precision | Unmatched predictions (insertions) |
|---|---|---|---|
| Chinese characters | 776 | 0.8080 | 8 |
| Hangul syllables (precomposed) | 3,033 | 0.9525 | 33 |
| Archaic Hangul (conjoining jamo) | 758 | 0.9578 | 5 |

## Error budget (micro)

| | Count | Share of reference |
|---|---|---|
| Correct (box and label) | 4,242 | 0.8631 |
| Substitution (box matched, label wrong) | 279 | 0.0568 |
| Deletion (reference character not detected) | 394 | 0.0802 |
| Insertion (prediction without reference) | 46 | 0.0094 |

## Routing of matched characters (reference script > recognizer branch)

| Reference script > branch | Matched | Correct | Accuracy |
|---|---|---|---|
| hangul>old | 2,908 | 2,889 | 0.9935 |
| hanja>kuk | 768 | 627 | 0.8164 |
| hanja>old | 70 | 0 | 0.0000 |
| old_hangul>old | 775 | 726 | 0.9368 |

## Per volume (micro inside the volume)

| Volume | Pages | e2e_f1 | cer_aligned | bag_f1 | cer_seq |
|---|---|---|---|---|---|
| 001 | 10 | 0.8947 | 0.1463 | 0.8964 | 0.9530 |
