# Deployed pipeline vs. new transcription — char-level evaluation

- pages: 2 (per volume: 002: 1, 004: 1)
- reference characters: 593 (ignored records: 0); predicted characters: 588
- matching: one-to-one, IoU >= 0.5
- 95% intervals: stratified page-level bootstrap, B = 0

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| det_precision | 0.9864 | 0.9864 | 0.9864 |
| det_recall | 0.9781 | 0.9781 | 0.9781 |
| det_f1 | 0.9822 | 0.9822 | 0.9822 |
| e2e_precision | 0.8384 | 0.8387 | 0.8387 |
| e2e_recall | 0.8314 | 0.8310 | 0.8310 |
| e2e_f1 | 0.8349 | 0.8348 | 0.8348 |
| rec_acc_matched | 0.8500 | 0.8497 | 0.8497 |
| cer_aligned | 0.1821 | 0.1825 | 0.1825 |
| bag_precision | 0.8486 | 0.8489 | 0.8489 |
| bag_recall | 0.8415 | 0.8412 | 0.8412 |
| bag_f1 | 0.8450 | 0.8450 | 0.8450 |
| cer_seq | 0.8769 | 0.8769 | 0.8769 |
| order_agreement | 0.3328 | 0.3329 | 0.3329 |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | E2E precision | E2E recall | E2E F1 [95% CI] | CER aligned [95% CI] | Chinese-character e2e recall |
|---|---|---|---|---|---|---|---|
| strict | – | 0 | 0.8384 | 0.8314 | 0.8349 | 0.1821 | 0.7138 |
| unihan | 9,144 | 5 | 0.8469 | 0.8398 | 0.8434 | 0.1737 | 0.7306 |

## By script of the reference character (micro)

| Script | N ref | Detection recall | End-to-end recall [95% CI] | Recognition acc. on matched | Bag recall |
|---|---|---|---|---|---|
| Chinese characters | 297 | 0.9562 | 0.7138 | 0.7465 | 0.7340 |
| Hangul syllables (precomposed) | 211 | 1.0000 | 0.9858 | 0.9858 | 0.9858 |
| Archaic Hangul (conjoining jamo) | 85 | 1.0000 | 0.8588 | 0.8588 | 0.8588 |

## By script of the predicted character (micro)

| Script | N pred | End-to-end precision | Unmatched predictions (insertions) |
|---|---|---|---|
| Chinese characters | 241 | 0.8797 | 0 |
| Hangul syllables (precomposed) | 260 | 0.8000 | 6 |
| Archaic Hangul (conjoining jamo) | 87 | 0.8391 | 2 |

## Error budget (micro)

| | Count | Share of reference |
|---|---|---|
| Correct (box and label) | 493 | 0.8314 |
| Substitution (box matched, label wrong) | 87 | 0.1467 |
| Deletion (reference character not detected) | 13 | 0.0219 |
| Insertion (prediction without reference) | 8 | 0.0135 |

## Routing of matched characters (reference script > recognizer branch)

| Reference script > branch | Matched | Correct | Accuracy |
|---|---|---|---|
| hangul>old | 211 | 208 | 0.9858 |
| hanja>kuk | 241 | 212 | 0.8797 |
| hanja>old | 43 | 0 | 0.0000 |
| old_hangul>old | 85 | 73 | 0.8588 |

## Per volume (micro inside the volume)

| Volume | Pages | e2e_f1 | cer_aligned | bag_f1 | cer_seq |
|---|---|---|---|---|---|
| 002 | 1 | 0.9137 | 0.1007 | 0.9137 | 0.8725 |
| 004 | 1 | 0.7559 | 0.2644 | 0.7763 | 0.8814 |
