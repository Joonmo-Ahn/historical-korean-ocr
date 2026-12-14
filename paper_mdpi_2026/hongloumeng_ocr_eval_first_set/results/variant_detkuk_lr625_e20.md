# detkuk_lr625_e20 — char-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 4,880
- matching: one-to-one, IoU >= 0.5
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| det_precision | 0.9918 [0.9874, 0.9952] | 0.9918 | 0.9918 [0.9874, 0.9952] |
| det_recall | 0.9847 [0.9822, 0.9871] | 0.9847 | 0.9847 [0.9822, 0.9871] |
| det_f1 | 0.9883 [0.9854, 0.9903] | 0.9882 | 0.9883 [0.9854, 0.9903] |
| e2e_precision | 0.9234 [0.9169, 0.9291] | 0.9230 | 0.9234 [0.9169, 0.9291] |
| e2e_recall | 0.9168 [0.9100, 0.9225] | 0.9164 | 0.9168 [0.9100, 0.9225] |
| e2e_f1 | 0.9201 [0.9138, 0.9255] | 0.9197 | 0.9201 [0.9138, 0.9255] |
| rec_acc_matched | 0.9310 [0.9259, 0.9355] | 0.9307 | 0.9310 [0.9259, 0.9355] |
| cer_aligned | 0.0914 [0.0844, 0.0999] | 0.0918 | 0.0914 [0.0844, 0.0999] |
| bag_precision | 0.9252 [0.9182, 0.9311] | 0.9248 | 0.9252 [0.9182, 0.9311] |
| bag_recall | 0.9186 [0.9114, 0.9246] | 0.9182 | 0.9186 [0.9114, 0.9246] |
| bag_f1 | 0.9219 [0.9151, 0.9275] | 0.9215 | 0.9219 [0.9151, 0.9275] |
| cer_seq | 0.9717 [0.9674, 0.9758] | 0.9716 | 0.9717 [0.9674, 0.9758] |
| order_agreement | 0.2386 [0.2235, 0.2573] | 0.2390 | 0.2386 [0.2235, 0.2573] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | E2E precision | E2E recall | E2E F1 [95% CI] | CER aligned [95% CI] | Chinese-character e2e recall |
|---|---|---|---|---|---|---|---|
| strict | – | 0 | 0.9234 | 0.9168 | 0.9201 [0.9138, 0.9255] | 0.0914 [0.0844, 0.0999] | 0.7232 |
| unihan | 9,144 | 23 | 0.9281 | 0.9215 | 0.9248 [0.9196, 0.9298] | 0.0867 [0.0803, 0.0942] | 0.7419 |

## By script of the reference character (micro)

| Script | N ref | Detection recall | End-to-end recall [95% CI] | Recognition acc. on matched | Bag recall |
|---|---|---|---|---|---|
| Chinese characters | 1,232 | 0.9391 | 0.7232 [0.6967, 0.7465] | 0.7701 | 0.7305 |
| Hangul syllables (precomposed) | 2,908 | 1.0000 | 0.9935 [0.9906, 0.9960] | 0.9935 | 0.9935 |
| Archaic Hangul (conjoining jamo) | 775 | 1.0000 | 0.9368 [0.9219, 0.9501] | 0.9368 | 0.9368 |

## By script of the predicted character (micro)

| Script | N pred | End-to-end precision | Unmatched predictions (insertions) |
|---|---|---|---|
| Chinese characters | 1,087 | 0.8197 | 2 |
| Hangul syllables (precomposed) | 3,033 | 0.9525 | 33 |
| Archaic Hangul (conjoining jamo) | 758 | 0.9578 | 5 |
| Other | 2 | 0.0000 | 0 |

## Error budget (micro)

| | Count | Share of reference |
|---|---|---|
| Correct (box and label) | 4,506 | 0.9168 |
| Substitution (box matched, label wrong) | 334 | 0.0680 |
| Deletion (reference character not detected) | 75 | 0.0153 |
| Insertion (prediction without reference) | 40 | 0.0081 |

## Routing of matched characters (reference script > recognizer branch)

| Reference script > branch | Matched | Correct | Accuracy |
|---|---|---|---|
| hangul>old | 2,908 | 2,889 | 0.9935 |
| hanja>kuk | 1,087 | 891 | 0.8197 |
| hanja>old | 70 | 0 | 0.0000 |
| old_hangul>old | 775 | 726 | 0.9368 |

## Per volume (micro inside the volume)

| Volume | Pages | e2e_f1 | cer_aligned | bag_f1 | cer_seq |
|---|---|---|---|---|---|
| 001 | 10 | 0.9201 | 0.0914 | 0.9219 | 0.9717 |
