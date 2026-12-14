# Deployed pipeline (ours), IoU 0.3 — char-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 4,879
- matching: one-to-one, IoU >= 0.3
- 95% intervals: stratified page-level bootstrap, B = 0

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| det_precision | 0.9965 | 0.9965 | 0.9965 |
| det_recall | 0.9892 | 0.9892 | 0.9892 |
| det_f1 | 0.9929 | 0.9928 | 0.9929 |
| e2e_precision | 0.9279 | 0.9275 | 0.9279 |
| e2e_recall | 0.9211 | 0.9206 | 0.9211 |
| e2e_f1 | 0.9244 | 0.9240 | 0.9244 |
| rec_acc_matched | 0.9311 | 0.9307 | 0.9311 |
| cer_aligned | 0.0824 | 0.0828 | 0.0824 |
| bag_precision | 0.9285 | 0.9280 | 0.9285 |
| bag_recall | 0.9217 | 0.9212 | 0.9217 |
| bag_f1 | 0.9251 | 0.9246 | 0.9251 |
| cer_seq | 0.9715 | 0.9714 | 0.9715 |
| order_agreement | 0.2380 | 0.2383 | 0.2380 |

## By script of the reference character (micro)

| Script | N ref | Detection recall | End-to-end recall [95% CI] | Recognition acc. on matched | Bag recall |
|---|---|---|---|---|---|
| Chinese characters | 1,232 | 0.9570 | 0.7403 | 0.7735 | 0.7427 |
| Hangul syllables (precomposed) | 2,908 | 1.0000 | 0.9935 | 0.9935 | 0.9935 |
| Archaic Hangul (conjoining jamo) | 775 | 1.0000 | 0.9368 | 0.9368 | 0.9368 |

## By script of the predicted character (micro)

| Script | N pred | End-to-end precision | Unmatched predictions (insertions) |
|---|---|---|---|
| Chinese characters | 1,087 | 0.8390 | 1 |
| Hangul syllables (precomposed) | 3,033 | 0.9525 | 16 |
| Archaic Hangul (conjoining jamo) | 758 | 0.9578 | 0 |
| Other | 1 | 0.0000 | 0 |

## Error budget (micro)

| | Count | Share of reference |
|---|---|---|
| Correct (box and label) | 4,527 | 0.9211 |
| Substitution (box matched, label wrong) | 335 | 0.0682 |
| Deletion (reference character not detected) | 53 | 0.0108 |
| Insertion (prediction without reference) | 17 | 0.0035 |

## Routing of matched characters (reference script > recognizer branch)

| Reference script > branch | Matched | Correct | Accuracy |
|---|---|---|---|
| hangul>old | 2,908 | 2,889 | 0.9935 |
| hanja>kuk | 1,087 | 912 | 0.8390 |
| hanja>old | 92 | 0 | 0.0000 |
| old_hangul>old | 775 | 726 | 0.9368 |

## Per volume (micro inside the volume)

| Volume | Pages | e2e_f1 | cer_aligned | bag_f1 | cer_seq |
|---|---|---|---|---|---|
| 001 | 10 | 0.9244 | 0.0824 | 0.9251 | 0.9715 |
