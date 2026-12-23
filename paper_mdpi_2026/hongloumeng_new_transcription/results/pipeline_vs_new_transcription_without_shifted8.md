# Deployed pipeline vs. new transcription, without the eight shifted records — char-level evaluation

- pages: 2 (per volume: 002: 1, 004: 1)
- reference characters: 585 (ignored records: 8); predicted characters: 580
- matching: one-to-one, IoU >= 0.5
- 95% intervals: stratified page-level bootstrap, B = 0

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| det_precision | 0.9862 | 0.9861 | 0.9861 |
| det_recall | 0.9778 | 0.9778 | 0.9778 |
| det_f1 | 0.9820 | 0.9819 | 0.9819 |
| e2e_precision | 0.8500 | 0.8493 | 0.8493 |
| e2e_recall | 0.8427 | 0.8415 | 0.8415 |
| e2e_f1 | 0.8464 | 0.8454 | 0.8454 |
| rec_acc_matched | 0.8619 | 0.8607 | 0.8607 |
| cer_aligned | 0.1709 | 0.1723 | 0.1723 |
| bag_precision | 0.8500 | 0.8493 | 0.8493 |
| bag_recall | 0.8427 | 0.8415 | 0.8415 |
| bag_f1 | 0.8464 | 0.8454 | 0.8454 |
| cer_seq | 0.8786 | 0.8788 | 0.8788 |
| order_agreement | 0.3374 | 0.3382 | 0.3382 |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | E2E precision | E2E recall | E2E F1 [95% CI] | CER aligned [95% CI] | Chinese-character e2e recall |
|---|---|---|---|---|---|---|---|
| strict | – | 0 | 0.8500 | 0.8427 | 0.8464 | 0.1709 | 0.7336 |
| unihan | 9,144 | 5 | 0.8586 | 0.8513 | 0.8549 | 0.1624 | 0.7509 |

## By script of the reference character (micro)

| Script | N ref | Detection recall | End-to-end recall [95% CI] | Recognition acc. on matched | Bag recall |
|---|---|---|---|---|---|
| Chinese characters | 289 | 0.9550 | 0.7336 | 0.7681 | 0.7336 |
| Hangul syllables (precomposed) | 211 | 1.0000 | 0.9858 | 0.9858 | 0.9858 |
| Archaic Hangul (conjoining jamo) | 85 | 1.0000 | 0.8588 | 0.8588 | 0.8588 |

## By script of the predicted character (micro)

| Script | N pred | End-to-end precision | Unmatched predictions (insertions) |
|---|---|---|---|
| Chinese characters | 234 | 0.9060 | 0 |
| Hangul syllables (precomposed) | 259 | 0.8031 | 6 |
| Archaic Hangul (conjoining jamo) | 87 | 0.8391 | 2 |

## Error budget (micro)

| | Count | Share of reference |
|---|---|---|
| Correct (box and label) | 493 | 0.8427 |
| Substitution (box matched, label wrong) | 79 | 0.1350 |
| Deletion (reference character not detected) | 13 | 0.0222 |
| Insertion (prediction without reference) | 8 | 0.0137 |

## Routing of matched characters (reference script > recognizer branch)

| Reference script > branch | Matched | Correct | Accuracy |
|---|---|---|---|
| hangul>old | 211 | 208 | 0.9858 |
| hanja>kuk | 234 | 212 | 0.9060 |
| hanja>old | 42 | 0 | 0.0000 |
| old_hangul>old | 85 | 73 | 0.8588 |

## Per volume (micro inside the volume)

| Volume | Pages | e2e_f1 | cer_aligned | bag_f1 | cer_seq |
|---|---|---|---|---|---|
| 002 | 1 | 0.9137 | 0.1007 | 0.9137 | 0.8725 |
| 004 | 1 | 0.7770 | 0.2439 | 0.7770 | 0.8850 |
