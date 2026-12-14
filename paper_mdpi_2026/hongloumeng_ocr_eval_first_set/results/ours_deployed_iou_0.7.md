# Deployed pipeline (ours), IoU 0.7 — char-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 4,879
- matching: one-to-one, IoU >= 0.7
- 95% intervals: stratified page-level bootstrap, B = 0

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| det_precision | 0.9859 | 0.9857 | 0.9859 |
| det_recall | 0.9786 | 0.9784 | 0.9786 |
| det_f1 | 0.9822 | 0.9820 | 0.9822 |
| e2e_precision | 0.9279 | 0.9275 | 0.9279 |
| e2e_recall | 0.9211 | 0.9206 | 0.9211 |
| e2e_f1 | 0.9244 | 0.9240 | 0.9244 |
| rec_acc_matched | 0.9412 | 0.9409 | 0.9412 |
| cer_aligned | 0.0930 | 0.0936 | 0.0930 |
| bag_precision | 0.9285 | 0.9280 | 0.9285 |
| bag_recall | 0.9217 | 0.9212 | 0.9217 |
| bag_f1 | 0.9251 | 0.9246 | 0.9251 |
| cer_seq | 0.9715 | 0.9714 | 0.9715 |
| order_agreement | 0.2401 | 0.2405 | 0.2401 |

## By script of the reference character (micro)

| Script | N ref | Detection recall | End-to-end recall [95% CI] | Recognition acc. on matched | Bag recall |
|---|---|---|---|---|---|
| Chinese characters | 1,232 | 0.9148 | 0.7403 | 0.8092 | 0.7427 |
| Hangul syllables (precomposed) | 2,908 | 1.0000 | 0.9935 | 0.9935 | 0.9935 |
| Archaic Hangul (conjoining jamo) | 775 | 1.0000 | 0.9368 | 0.9368 | 0.9368 |

## By script of the predicted character (micro)

| Script | N pred | End-to-end precision | Unmatched predictions (insertions) |
|---|---|---|---|
| Chinese characters | 1,087 | 0.8390 | 2 |
| Hangul syllables (precomposed) | 3,033 | 0.9525 | 54 |
| Archaic Hangul (conjoining jamo) | 758 | 0.9578 | 12 |
| Other | 1 | 0.0000 | 1 |

## Error budget (micro)

| | Count | Share of reference |
|---|---|---|
| Correct (box and label) | 4,527 | 0.9211 |
| Substitution (box matched, label wrong) | 283 | 0.0576 |
| Deletion (reference character not detected) | 105 | 0.0214 |
| Insertion (prediction without reference) | 69 | 0.0140 |

## Routing of matched characters (reference script > recognizer branch)

| Reference script > branch | Matched | Correct | Accuracy |
|---|---|---|---|
| hangul>old | 2,908 | 2,889 | 0.9935 |
| hanja>kuk | 1,085 | 912 | 0.8406 |
| hanja>old | 42 | 0 | 0.0000 |
| old_hangul>old | 775 | 726 | 0.9368 |

## Per volume (micro inside the volume)

| Volume | Pages | e2e_f1 | cer_aligned | bag_f1 | cer_seq |
|---|---|---|---|---|---|
| 001 | 10 | 0.9244 | 0.0930 | 0.9251 | 0.9715 |
