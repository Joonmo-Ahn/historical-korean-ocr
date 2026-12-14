# reckuk_e24 — char-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 4,879
- matching: one-to-one, IoU >= 0.5
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| det_precision | 0.9920 [0.9876, 0.9953] | 0.9920 | 0.9920 [0.9876, 0.9953] |
| det_recall | 0.9847 [0.9816, 0.9877] | 0.9846 | 0.9847 [0.9816, 0.9877] |
| det_f1 | 0.9884 [0.9848, 0.9911] | 0.9883 | 0.9884 [0.9848, 0.9911] |
| e2e_precision | 0.9291 [0.9213, 0.9359] | 0.9287 | 0.9291 [0.9213, 0.9359] |
| e2e_recall | 0.9223 [0.9143, 0.9295] | 0.9219 | 0.9223 [0.9143, 0.9295] |
| e2e_f1 | 0.9257 [0.9180, 0.9326] | 0.9253 | 0.9257 [0.9180, 0.9326] |
| rec_acc_matched | 0.9366 [0.9300, 0.9425] | 0.9362 | 0.9366 [0.9300, 0.9425] |
| cer_aligned | 0.0857 [0.0771, 0.0960] | 0.0861 | 0.0857 [0.0771, 0.0960] |
| bag_precision | 0.9299 [0.9221, 0.9367] | 0.9295 | 0.9299 [0.9221, 0.9367] |
| bag_recall | 0.9231 [0.9150, 0.9303] | 0.9227 | 0.9231 [0.9150, 0.9303] |
| bag_f1 | 0.9265 [0.9187, 0.9333] | 0.9261 | 0.9265 [0.9187, 0.9333] |
| cer_seq | 0.9715 [0.9665, 0.9760] | 0.9714 | 0.9715 [0.9665, 0.9760] |
| order_agreement | 0.2386 [0.2237, 0.2573] | 0.2390 | 0.2386 [0.2237, 0.2573] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | E2E precision | E2E recall | E2E F1 [95% CI] | CER aligned [95% CI] | Chinese-character e2e recall |
|---|---|---|---|---|---|---|---|
| strict | – | 0 | 0.9291 | 0.9223 | 0.9257 [0.9180, 0.9326] | 0.0857 [0.0771, 0.0960] | 0.7451 |
| unihan | 9,144 | 30 | 0.9352 | 0.9284 | 0.9318 [0.9242, 0.9389] | 0.0796 [0.0708, 0.0899] | 0.7695 |

## By script of the reference character (micro)

| Script | N ref | Detection recall | End-to-end recall [95% CI] | Recognition acc. on matched | Bag recall |
|---|---|---|---|---|---|
| Chinese characters | 1,232 | 0.9391 | 0.7451 [0.7132, 0.7730] | 0.7934 | 0.7484 |
| Hangul syllables (precomposed) | 2,908 | 1.0000 | 0.9935 [0.9906, 0.9960] | 0.9935 | 0.9935 |
| Archaic Hangul (conjoining jamo) | 775 | 1.0000 | 0.9368 [0.9219, 0.9501] | 0.9368 | 0.9368 |

## By script of the predicted character (micro)

| Script | N pred | End-to-end precision | Unmatched predictions (insertions) |
|---|---|---|---|
| Chinese characters | 1,087 | 0.8445 | 1 |
| Hangul syllables (precomposed) | 3,033 | 0.9525 | 33 |
| Archaic Hangul (conjoining jamo) | 758 | 0.9578 | 5 |
| Other | 1 | 0.0000 | 0 |

## Error budget (micro)

| | Count | Share of reference |
|---|---|---|
| Correct (box and label) | 4,533 | 0.9223 |
| Substitution (box matched, label wrong) | 307 | 0.0625 |
| Deletion (reference character not detected) | 75 | 0.0153 |
| Insertion (prediction without reference) | 39 | 0.0079 |

## Routing of matched characters (reference script > recognizer branch)

| Reference script > branch | Matched | Correct | Accuracy |
|---|---|---|---|
| hangul>old | 2,908 | 2,889 | 0.9935 |
| hanja>kuk | 1,087 | 918 | 0.8445 |
| hanja>old | 70 | 0 | 0.0000 |
| old_hangul>old | 775 | 726 | 0.9368 |

## Per volume (micro inside the volume)

| Volume | Pages | e2e_f1 | cer_aligned | bag_f1 | cer_seq |
|---|---|---|---|---|---|
| 001 | 10 | 0.9257 | 0.0857 | 0.9265 | 0.9715 |
