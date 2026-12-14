# Deployed pipeline (ours), IoU 0.9 — char-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 4,879
- matching: one-to-one, IoU >= 0.9
- 95% intervals: stratified page-level bootstrap, B = 0

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| det_precision | 0.9791 | 0.9789 | 0.9791 |
| det_recall | 0.9719 | 0.9717 | 0.9719 |
| det_f1 | 0.9755 | 0.9753 | 0.9755 |
| e2e_precision | 0.9256 | 0.9252 | 0.9256 |
| e2e_recall | 0.9188 | 0.9184 | 0.9188 |
| e2e_f1 | 0.9222 | 0.9218 | 0.9222 |
| rec_acc_matched | 0.9454 | 0.9452 | 0.9454 |
| cer_aligned | 0.1019 | 0.1025 | 0.1019 |
| bag_precision | 0.9285 | 0.9280 | 0.9285 |
| bag_recall | 0.9217 | 0.9212 | 0.9217 |
| bag_f1 | 0.9251 | 0.9246 | 0.9251 |
| cer_seq | 0.9715 | 0.9714 | 0.9715 |
| order_agreement | 0.2414 | 0.2417 | 0.2414 |

## By script of the reference character (micro)

| Script | N ref | Detection recall | End-to-end recall [95% CI] | Recognition acc. on matched | Bag recall |
|---|---|---|---|---|---|
| Chinese characters | 1,232 | 0.8953 | 0.7370 | 0.8232 | 0.7427 |
| Hangul syllables (precomposed) | 2,908 | 0.9993 | 0.9928 | 0.9935 | 0.9935 |
| Archaic Hangul (conjoining jamo) | 775 | 0.9910 | 0.9303 | 0.9388 | 0.9368 |

## By script of the predicted character (micro)

| Script | N pred | End-to-end precision | Unmatched predictions (insertions) |
|---|---|---|---|
| Chinese characters | 1,087 | 0.8353 | 14 |
| Hangul syllables (precomposed) | 3,033 | 0.9519 | 69 |
| Archaic Hangul (conjoining jamo) | 758 | 0.9512 | 18 |
| Other | 1 | 0.0000 | 1 |

## Error budget (micro)

| | Count | Share of reference |
|---|---|---|
| Correct (box and label) | 4,516 | 0.9188 |
| Substitution (box matched, label wrong) | 261 | 0.0531 |
| Deletion (reference character not detected) | 138 | 0.0281 |
| Insertion (prediction without reference) | 102 | 0.0208 |

## Routing of matched characters (reference script > recognizer branch)

| Reference script > branch | Matched | Correct | Accuracy |
|---|---|---|---|
| hangul>old | 2,906 | 2,887 | 0.9935 |
| hanja>kuk | 1,073 | 908 | 0.8462 |
| hanja>old | 30 | 0 | 0.0000 |
| old_hangul>old | 768 | 721 | 0.9388 |

## Per volume (micro inside the volume)

| Volume | Pages | e2e_f1 | cer_aligned | bag_f1 | cer_seq |
|---|---|---|---|---|---|
| 001 | 10 | 0.9222 | 0.1019 | 0.9251 | 0.9715 |
