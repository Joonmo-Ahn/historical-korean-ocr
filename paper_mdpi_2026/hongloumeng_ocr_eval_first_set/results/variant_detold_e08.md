# detold_e08 — char-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 4,880
- matching: one-to-one, IoU >= 0.5
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| det_precision | 0.9934 [0.9917, 0.9951] | 0.9934 | 0.9934 [0.9917, 0.9951] |
| det_recall | 0.9864 [0.9843, 0.9886] | 0.9863 | 0.9864 [0.9843, 0.9886] |
| det_f1 | 0.9899 [0.9884, 0.9914] | 0.9898 | 0.9899 [0.9884, 0.9914] |
| e2e_precision | 0.9203 [0.9146, 0.9254] | 0.9202 | 0.9203 [0.9146, 0.9254] |
| e2e_recall | 0.9137 [0.9079, 0.9191] | 0.9136 | 0.9137 [0.9079, 0.9191] |
| e2e_f1 | 0.9170 [0.9113, 0.9221] | 0.9169 | 0.9170 [0.9113, 0.9221] |
| rec_acc_matched | 0.9264 [0.9197, 0.9320] | 0.9263 | 0.9264 [0.9197, 0.9320] |
| cer_aligned | 0.0928 [0.0877, 0.0979] | 0.0929 | 0.0928 [0.0877, 0.0979] |
| bag_precision | 0.9211 [0.9160, 0.9258] | 0.9210 | 0.9211 [0.9160, 0.9258] |
| bag_recall | 0.9145 [0.9092, 0.9194] | 0.9144 | 0.9145 [0.9092, 0.9194] |
| bag_f1 | 0.9178 [0.9127, 0.9225] | 0.9177 | 0.9178 [0.9127, 0.9225] |
| cer_seq | 0.9746 [0.9719, 0.9771] | 0.9744 | 0.9746 [0.9719, 0.9771] |
| order_agreement | 0.2370 [0.2219, 0.2540] | 0.2375 | 0.2370 [0.2219, 0.2540] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | E2E precision | E2E recall | E2E F1 [95% CI] | CER aligned [95% CI] | Chinese-character e2e recall |
|---|---|---|---|---|---|---|---|
| strict | – | 0 | 0.9203 | 0.9137 | 0.9170 [0.9113, 0.9221] | 0.0928 [0.0877, 0.0979] | 0.7443 |
| unihan | 9,144 | 29 | 0.9262 | 0.9196 | 0.9229 [0.9177, 0.9281] | 0.0869 [0.0817, 0.0916] | 0.7679 |

## By script of the reference character (micro)

| Script | N ref | Detection recall | End-to-end recall [95% CI] | Recognition acc. on matched | Bag recall |
|---|---|---|---|---|---|
| Chinese characters | 1,232 | 0.9489 | 0.7443 [0.7209, 0.7651] | 0.7844 | 0.7468 |
| Hangul syllables (precomposed) | 2,908 | 0.9990 | 0.9818 [0.9770, 0.9865] | 0.9828 | 0.9821 |
| Archaic Hangul (conjoining jamo) | 775 | 0.9987 | 0.9277 [0.9092, 0.9448] | 0.9289 | 0.9277 |

## By script of the predicted character (micro)

| Script | N pred | End-to-end precision | Unmatched predictions (insertions) |
|---|---|---|---|
| Chinese characters | 1,090 | 0.8413 | 1 |
| Hangul syllables (precomposed) | 3,029 | 0.9426 | 22 |
| Archaic Hangul (conjoining jamo) | 760 | 0.9461 | 9 |
| Other | 1 | 0.0000 | 0 |

## Error budget (micro)

| | Count | Share of reference |
|---|---|---|
| Correct (box and label) | 4,491 | 0.9137 |
| Substitution (box matched, label wrong) | 357 | 0.0726 |
| Deletion (reference character not detected) | 67 | 0.0136 |
| Insertion (prediction without reference) | 32 | 0.0065 |

## Routing of matched characters (reference script > recognizer branch)

| Reference script > branch | Matched | Correct | Accuracy |
|---|---|---|---|
| hangul>old | 2,905 | 2,855 | 0.9828 |
| hanja>kuk | 1,090 | 917 | 0.8413 |
| hanja>old | 79 | 0 | 0.0000 |
| old_hangul>old | 774 | 719 | 0.9289 |

## Per volume (micro inside the volume)

| Volume | Pages | e2e_f1 | cer_aligned | bag_f1 | cer_seq |
|---|---|---|---|---|---|
| 001 | 10 | 0.9170 | 0.0928 | 0.9178 | 0.9746 |
