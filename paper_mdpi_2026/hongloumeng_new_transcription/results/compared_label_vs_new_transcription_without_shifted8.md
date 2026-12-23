# Compared label vs. new transcription, without the eight shifted records — char-level evaluation

- pages: 2 (per volume: 002: 1, 004: 1)
- reference characters: 585 (ignored records: 8); predicted characters: 585
- matching: one-to-one, IoU >= 0.5
- 95% intervals: stratified page-level bootstrap, B = 0

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| det_precision | 1.0000 | 1.0000 | 1.0000 |
| det_recall | 1.0000 | 1.0000 | 1.0000 |
| det_f1 | 1.0000 | 1.0000 | 1.0000 |
| e2e_precision | 0.9487 | 0.9488 | 0.9488 |
| e2e_recall | 0.9487 | 0.9488 | 0.9488 |
| e2e_f1 | 0.9487 | 0.9488 | 0.9488 |
| rec_acc_matched | 0.9487 | 0.9488 | 0.9488 |
| cer_aligned | 0.0513 | 0.0512 | 0.0512 |
| bag_precision | 0.9487 | 0.9488 | 0.9488 |
| bag_recall | 0.9487 | 0.9488 | 0.9488 |
| bag_f1 | 0.9487 | 0.9488 | 0.9488 |
| cer_seq | 0.0513 | 0.0512 | 0.0512 |
| order_agreement | 1.0000 | 1.0000 | 1.0000 |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | E2E precision | E2E recall | E2E F1 [95% CI] | CER aligned [95% CI] | Chinese-character e2e recall |
|---|---|---|---|---|---|---|---|
| strict | – | 0 | 0.9487 | 0.9487 | 0.9487 | 0.0513 | 0.9481 |
| unihan | 9,144 | 11 | 0.9675 | 0.9675 | 0.9675 | 0.0325 | 0.9862 |

## By script of the reference character (micro)

| Script | N ref | Detection recall | End-to-end recall [95% CI] | Recognition acc. on matched | Bag recall |
|---|---|---|---|---|---|
| Chinese characters | 289 | 1.0000 | 0.9481 | 0.9481 | 0.9481 |
| Hangul syllables (precomposed) | 211 | 1.0000 | 0.9858 | 0.9858 | 0.9858 |
| Archaic Hangul (conjoining jamo) | 85 | 1.0000 | 0.8588 | 0.8588 | 0.8588 |

## By script of the predicted character (micro)

| Script | N pred | End-to-end precision | Unmatched predictions (insertions) |
|---|---|---|---|
| Chinese characters | 288 | 0.9514 | 0 |
| Hangul syllables (precomposed) | 221 | 0.9412 | 0 |
| Archaic Hangul (conjoining jamo) | 76 | 0.9605 | 0 |

## Error budget (micro)

| | Count | Share of reference |
|---|---|---|
| Correct (box and label) | 555 | 0.9487 |
| Substitution (box matched, label wrong) | 30 | 0.0513 |
| Deletion (reference character not detected) | 0 | 0.0000 |
| Insertion (prediction without reference) | 0 | 0.0000 |

## Routing of matched characters (reference script > recognizer branch)

| Reference script > branch | Matched | Correct | Accuracy |
|---|---|---|---|
| hangul>old | 211 | 208 | 0.9858 |
| hanja>old | 289 | 274 | 0.9481 |
| old_hangul>old | 85 | 73 | 0.8588 |

## Per volume (micro inside the volume)

| Volume | Pages | e2e_f1 | cer_aligned | bag_f1 | cer_seq |
|---|---|---|---|---|---|
| 002 | 1 | 0.9463 | 0.0537 | 0.9463 | 0.0537 |
| 004 | 1 | 0.9512 | 0.0488 | 0.9512 | 0.0488 |
