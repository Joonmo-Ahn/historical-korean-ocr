# detkuk_e02 — char-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 4,862
- matching: one-to-one, IoU >= 0.5
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| det_precision | 0.9916 [0.9872, 0.9950] | 0.9915 | 0.9916 [0.9872, 0.9950] |
| det_recall | 0.9809 [0.9779, 0.9835] | 0.9809 | 0.9809 [0.9779, 0.9835] |
| det_f1 | 0.9862 [0.9835, 0.9885] | 0.9862 | 0.9862 [0.9835, 0.9885] |
| e2e_precision | 0.9239 [0.9161, 0.9313] | 0.9235 | 0.9239 [0.9161, 0.9313] |
| e2e_recall | 0.9139 [0.9068, 0.9207] | 0.9136 | 0.9139 [0.9068, 0.9207] |
| e2e_f1 | 0.9189 [0.9118, 0.9256] | 0.9185 | 0.9189 [0.9118, 0.9256] |
| rec_acc_matched | 0.9318 [0.9253, 0.9378] | 0.9314 | 0.9318 [0.9253, 0.9378] |
| cer_aligned | 0.0944 [0.0864, 0.1033] | 0.0948 | 0.0944 [0.0864, 0.1033] |
| bag_precision | 0.9249 [0.9171, 0.9322] | 0.9245 | 0.9249 [0.9171, 0.9322] |
| bag_recall | 0.9150 [0.9078, 0.9219] | 0.9146 | 0.9150 [0.9078, 0.9219] |
| bag_f1 | 0.9199 [0.9128, 0.9266] | 0.9195 | 0.9199 [0.9128, 0.9266] |
| cer_seq | 0.9695 [0.9644, 0.9740] | 0.9694 | 0.9695 [0.9644, 0.9740] |
| order_agreement | 0.2408 [0.2257, 0.2599] | 0.2412 | 0.2408 [0.2257, 0.2599] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | E2E precision | E2E recall | E2E F1 [95% CI] | CER aligned [95% CI] | Chinese-character e2e recall |
|---|---|---|---|---|---|---|---|
| strict | – | 0 | 0.9239 | 0.9139 | 0.9189 [0.9118, 0.9256] | 0.0944 [0.0864, 0.1033] | 0.7119 |
| unihan | 9,144 | 24 | 0.9288 | 0.9188 | 0.9238 [0.9177, 0.9298] | 0.0895 [0.0821, 0.0975] | 0.7313 |

## By script of the reference character (micro)

| Script | N ref | Detection recall | End-to-end recall [95% CI] | Recognition acc. on matched | Bag recall |
|---|---|---|---|---|---|
| Chinese characters | 1,232 | 0.9237 | 0.7119 [0.6845, 0.7394] | 0.7707 | 0.7159 |
| Hangul syllables (precomposed) | 2,908 | 1.0000 | 0.9935 [0.9906, 0.9960] | 0.9935 | 0.9935 |
| Archaic Hangul (conjoining jamo) | 775 | 1.0000 | 0.9368 [0.9219, 0.9501] | 0.9368 | 0.9368 |

## By script of the predicted character (micro)

| Script | N pred | End-to-end precision | Unmatched predictions (insertions) |
|---|---|---|---|
| Chinese characters | 1,069 | 0.8204 | 2 |
| Hangul syllables (precomposed) | 3,033 | 0.9525 | 33 |
| Archaic Hangul (conjoining jamo) | 758 | 0.9578 | 5 |
| Other | 2 | 0.0000 | 1 |

## Error budget (micro)

| | Count | Share of reference |
|---|---|---|
| Correct (box and label) | 4,492 | 0.9139 |
| Substitution (box matched, label wrong) | 329 | 0.0669 |
| Deletion (reference character not detected) | 94 | 0.0191 |
| Insertion (prediction without reference) | 41 | 0.0083 |

## Routing of matched characters (reference script > recognizer branch)

| Reference script > branch | Matched | Correct | Accuracy |
|---|---|---|---|
| hangul>old | 2,908 | 2,889 | 0.9935 |
| hanja>kuk | 1,068 | 877 | 0.8212 |
| hanja>old | 70 | 0 | 0.0000 |
| old_hangul>old | 775 | 726 | 0.9368 |

## Per volume (micro inside the volume)

| Volume | Pages | e2e_f1 | cer_aligned | bag_f1 | cer_seq |
|---|---|---|---|---|---|
| 001 | 10 | 0.9189 | 0.0944 | 0.9199 | 0.9695 |
