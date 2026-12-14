# detkuk_e01 — char-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 4,875
- matching: one-to-one, IoU >= 0.5
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| det_precision | 0.9908 [0.9866, 0.9942] | 0.9907 | 0.9908 [0.9866, 0.9942] |
| det_recall | 0.9827 [0.9796, 0.9855] | 0.9826 | 0.9827 [0.9796, 0.9855] |
| det_f1 | 0.9867 [0.9840, 0.9888] | 0.9866 | 0.9867 [0.9840, 0.9888] |
| e2e_precision | 0.9218 [0.9150, 0.9282] | 0.9215 | 0.9218 [0.9150, 0.9282] |
| e2e_recall | 0.9143 [0.9066, 0.9211] | 0.9140 | 0.9143 [0.9066, 0.9211] |
| e2e_f1 | 0.9181 [0.9111, 0.9243] | 0.9177 | 0.9181 [0.9111, 0.9243] |
| rec_acc_matched | 0.9304 [0.9241, 0.9363] | 0.9302 | 0.9304 [0.9241, 0.9363] |
| cer_aligned | 0.0948 [0.0877, 0.1034] | 0.0952 | 0.0948 [0.0877, 0.1034] |
| bag_precision | 0.9241 [0.9170, 0.9306] | 0.9238 | 0.9241 [0.9170, 0.9306] |
| bag_recall | 0.9166 [0.9085, 0.9237] | 0.9162 | 0.9166 [0.9085, 0.9237] |
| bag_f1 | 0.9203 [0.9130, 0.9267] | 0.9200 | 0.9203 [0.9130, 0.9267] |
| cer_seq | 0.9721 [0.9677, 0.9760] | 0.9720 | 0.9721 [0.9677, 0.9760] |
| order_agreement | 0.2416 [0.2254, 0.2616] | 0.2422 | 0.2416 [0.2254, 0.2616] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | E2E precision | E2E recall | E2E F1 [95% CI] | CER aligned [95% CI] | Chinese-character e2e recall |
|---|---|---|---|---|---|---|---|
| strict | – | 0 | 0.9218 | 0.9143 | 0.9181 [0.9111, 0.9243] | 0.0948 [0.0877, 0.1034] | 0.7135 |
| unihan | 9,144 | 25 | 0.9270 | 0.9194 | 0.9232 [0.9175, 0.9285] | 0.0897 [0.0834, 0.0973] | 0.7338 |

## By script of the reference character (micro)

| Script | N ref | Detection recall | End-to-end recall [95% CI] | Recognition acc. on matched | Bag recall |
|---|---|---|---|---|---|
| Chinese characters | 1,232 | 0.9310 | 0.7135 [0.6850, 0.7377] | 0.7663 | 0.7224 |
| Hangul syllables (precomposed) | 2,908 | 1.0000 | 0.9935 [0.9906, 0.9960] | 0.9935 | 0.9935 |
| Archaic Hangul (conjoining jamo) | 775 | 1.0000 | 0.9368 [0.9219, 0.9501] | 0.9368 | 0.9368 |

## By script of the predicted character (micro)

| Script | N pred | End-to-end precision | Unmatched predictions (insertions) |
|---|---|---|---|
| Chinese characters | 1,082 | 0.8124 | 7 |
| Hangul syllables (precomposed) | 3,034 | 0.9522 | 33 |
| Archaic Hangul (conjoining jamo) | 758 | 0.9578 | 5 |
| Other | 1 | 0.0000 | 0 |

## Error budget (micro)

| | Count | Share of reference |
|---|---|---|
| Correct (box and label) | 4,494 | 0.9143 |
| Substitution (box matched, label wrong) | 336 | 0.0684 |
| Deletion (reference character not detected) | 85 | 0.0173 |
| Insertion (prediction without reference) | 45 | 0.0092 |

## Routing of matched characters (reference script > recognizer branch)

| Reference script > branch | Matched | Correct | Accuracy |
|---|---|---|---|
| hangul>old | 2,908 | 2,889 | 0.9935 |
| hanja>kuk | 1,077 | 879 | 0.8162 |
| hanja>old | 70 | 0 | 0.0000 |
| old_hangul>old | 775 | 726 | 0.9368 |

## Per volume (micro inside the volume)

| Volume | Pages | e2e_f1 | cer_aligned | bag_f1 | cer_seq |
|---|---|---|---|---|---|
| 001 | 10 | 0.9181 | 0.0948 | 0.9203 | 0.9721 |
