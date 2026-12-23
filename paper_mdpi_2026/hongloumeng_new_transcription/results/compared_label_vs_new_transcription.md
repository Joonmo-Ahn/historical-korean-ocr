# Compared label vs. new transcription — char-level evaluation

- pages: 2 (per volume: 002: 1, 004: 1)
- reference characters: 593 (ignored records: 0); predicted characters: 593
- matching: one-to-one, IoU >= 0.5
- 95% intervals: stratified page-level bootstrap, B = 0

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| det_precision | 1.0000 | 1.0000 | 1.0000 |
| det_recall | 1.0000 | 1.0000 | 1.0000 |
| det_f1 | 1.0000 | 1.0000 | 1.0000 |
| e2e_precision | 0.9359 | 0.9359 | 0.9359 |
| e2e_recall | 0.9359 | 0.9359 | 0.9359 |
| e2e_f1 | 0.9359 | 0.9359 | 0.9359 |
| rec_acc_matched | 0.9359 | 0.9359 | 0.9359 |
| cer_aligned | 0.0641 | 0.0641 | 0.0641 |
| bag_precision | 0.9460 | 0.9460 | 0.9460 |
| bag_recall | 0.9460 | 0.9460 | 0.9460 |
| bag_f1 | 0.9460 | 0.9460 | 0.9460 |
| cer_seq | 0.0573 | 0.0574 | 0.0574 |
| order_agreement | 0.9983 | 0.9983 | 0.9983 |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | E2E precision | E2E recall | E2E F1 [95% CI] | CER aligned [95% CI] | Chinese-character e2e recall |
|---|---|---|---|---|---|---|---|
| strict | – | 0 | 0.9359 | 0.9359 | 0.9359 | 0.0641 | 0.9226 |
| unihan | 9,144 | 11 | 0.9545 | 0.9545 | 0.9545 | 0.0455 | 0.9596 |

## By script of the reference character (micro)

| Script | N ref | Detection recall | End-to-end recall [95% CI] | Recognition acc. on matched | Bag recall |
|---|---|---|---|---|---|
| Chinese characters | 297 | 1.0000 | 0.9226 | 0.9226 | 0.9428 |
| Hangul syllables (precomposed) | 211 | 1.0000 | 0.9858 | 0.9858 | 0.9858 |
| Archaic Hangul (conjoining jamo) | 85 | 1.0000 | 0.8588 | 0.8588 | 0.8588 |

## By script of the predicted character (micro)

| Script | N pred | End-to-end precision | Unmatched predictions (insertions) |
|---|---|---|---|
| Chinese characters | 296 | 0.9257 | 0 |
| Hangul syllables (precomposed) | 221 | 0.9412 | 0 |
| Archaic Hangul (conjoining jamo) | 76 | 0.9605 | 0 |

## Error budget (micro)

| | Count | Share of reference |
|---|---|---|
| Correct (box and label) | 555 | 0.9359 |
| Substitution (box matched, label wrong) | 38 | 0.0641 |
| Deletion (reference character not detected) | 0 | 0.0000 |
| Insertion (prediction without reference) | 0 | 0.0000 |

## Routing of matched characters (reference script > recognizer branch)

| Reference script > branch | Matched | Correct | Accuracy |
|---|---|---|---|
| hangul>old | 211 | 208 | 0.9858 |
| hanja>old | 297 | 274 | 0.9226 |
| old_hangul>old | 85 | 73 | 0.8588 |

## Per volume (micro inside the volume)

| Volume | Pages | e2e_f1 | cer_aligned | bag_f1 | cer_seq |
|---|---|---|---|---|---|
| 002 | 1 | 0.9463 | 0.0537 | 0.9463 | 0.0537 |
| 004 | 1 | 0.9254 | 0.0746 | 0.9458 | 0.0610 |
