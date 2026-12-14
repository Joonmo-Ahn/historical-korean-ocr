# detkuk_color_e01 — char-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 4,743
- matching: one-to-one, IoU >= 0.5
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| det_precision | 0.9901 [0.9856, 0.9936] | 0.9901 | 0.9901 [0.9856, 0.9936] |
| det_recall | 0.9554 [0.9400, 0.9684] | 0.9558 | 0.9554 [0.9400, 0.9684] |
| det_f1 | 0.9725 [0.9646, 0.9790] | 0.9725 | 0.9725 [0.9646, 0.9790] |
| e2e_precision | 0.9205 [0.9122, 0.9284] | 0.9205 | 0.9205 [0.9122, 0.9284] |
| e2e_recall | 0.8883 [0.8774, 0.8988] | 0.8884 | 0.8883 [0.8774, 0.8988] |
| e2e_f1 | 0.9041 [0.8980, 0.9103] | 0.9040 | 0.9041 [0.8980, 0.9103] |
| rec_acc_matched | 0.9297 [0.9227, 0.9366] | 0.9297 | 0.9297 [0.9227, 0.9366] |
| cer_aligned | 0.1213 [0.1107, 0.1315] | 0.1212 | 0.1213 [0.1107, 0.1315] |
| bag_precision | 0.9241 [0.9150, 0.9330] | 0.9241 | 0.9241 [0.9150, 0.9330] |
| bag_recall | 0.8918 [0.8808, 0.9023] | 0.8919 | 0.8918 [0.8808, 0.9023] |
| bag_f1 | 0.9076 [0.9011, 0.9142] | 0.9075 | 0.9076 [0.9011, 0.9142] |
| cer_seq | 0.9632 [0.9579, 0.9686] | 0.9631 | 0.9632 [0.9579, 0.9686] |
| order_agreement | 0.2440 [0.2280, 0.2635] | 0.2444 | 0.2440 [0.2280, 0.2635] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | E2E precision | E2E recall | E2E F1 [95% CI] | CER aligned [95% CI] | Chinese-character e2e recall |
|---|---|---|---|---|---|---|---|
| strict | – | 0 | 0.9205 | 0.8883 | 0.9041 [0.8980, 0.9103] | 0.1213 [0.1107, 0.1315] | 0.6096 |
| unihan | 9,144 | 26 | 0.9260 | 0.8936 | 0.9095 [0.9041, 0.9152] | 0.1160 [0.1056, 0.1263] | 0.6307 |

## By script of the reference character (micro)

| Script | N ref | Detection recall | End-to-end recall [95% CI] | Recognition acc. on matched | Bag recall |
|---|---|---|---|---|---|
| Chinese characters | 1,232 | 0.8222 | 0.6096 [0.5672, 0.6528] | 0.7414 | 0.6234 |
| Hangul syllables (precomposed) | 2,908 | 1.0000 | 0.9935 [0.9906, 0.9960] | 0.9935 | 0.9935 |
| Archaic Hangul (conjoining jamo) | 775 | 1.0000 | 0.9368 [0.9219, 0.9501] | 0.9368 | 0.9368 |

## By script of the predicted character (micro)

| Script | N pred | End-to-end precision | Unmatched predictions (insertions) |
|---|---|---|---|
| Chinese characters | 952 | 0.7889 | 9 |
| Hangul syllables (precomposed) | 3,033 | 0.9525 | 33 |
| Archaic Hangul (conjoining jamo) | 758 | 0.9578 | 5 |

## Error budget (micro)

| | Count | Share of reference |
|---|---|---|
| Correct (box and label) | 4,366 | 0.8883 |
| Substitution (box matched, label wrong) | 330 | 0.0671 |
| Deletion (reference character not detected) | 219 | 0.0446 |
| Insertion (prediction without reference) | 47 | 0.0096 |

## Routing of matched characters (reference script > recognizer branch)

| Reference script > branch | Matched | Correct | Accuracy |
|---|---|---|---|
| hangul>old | 2,908 | 2,889 | 0.9935 |
| hanja>kuk | 943 | 751 | 0.7964 |
| hanja>old | 70 | 0 | 0.0000 |
| old_hangul>old | 775 | 726 | 0.9368 |

## Per volume (micro inside the volume)

| Volume | Pages | e2e_f1 | cer_aligned | bag_f1 | cer_seq |
|---|---|---|---|---|---|
| 001 | 10 | 0.9041 | 0.1213 | 0.9076 | 0.9632 |
