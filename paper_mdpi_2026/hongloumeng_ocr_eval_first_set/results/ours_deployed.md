# Deployed pipeline (ours) — char-level evaluation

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
| e2e_precision | 0.9279 [0.9204, 0.9346] | 0.9275 | 0.9279 [0.9204, 0.9346] |
| e2e_recall | 0.9211 [0.9132, 0.9284] | 0.9206 | 0.9211 [0.9132, 0.9284] |
| e2e_f1 | 0.9244 [0.9169, 0.9312] | 0.9240 | 0.9244 [0.9169, 0.9312] |
| rec_acc_matched | 0.9353 [0.9289, 0.9409] | 0.9350 | 0.9353 [0.9289, 0.9409] |
| cer_aligned | 0.0869 [0.0781, 0.0969] | 0.0874 | 0.0869 [0.0781, 0.0969] |
| bag_precision | 0.9285 [0.9211, 0.9350] | 0.9280 | 0.9285 [0.9211, 0.9350] |
| bag_recall | 0.9217 [0.9139, 0.9288] | 0.9212 | 0.9217 [0.9139, 0.9288] |
| bag_f1 | 0.9251 [0.9176, 0.9317] | 0.9246 | 0.9251 [0.9176, 0.9317] |
| cer_seq | 0.9715 [0.9665, 0.9760] | 0.9714 | 0.9715 [0.9665, 0.9760] |
| order_agreement | 0.2386 [0.2237, 0.2573] | 0.2390 | 0.2386 [0.2237, 0.2573] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | E2E precision | E2E recall | E2E F1 [95% CI] | CER aligned [95% CI] | Chinese-character e2e recall |
|---|---|---|---|---|---|---|---|
| strict | – | 0 | 0.9279 | 0.9211 | 0.9244 [0.9169, 0.9312] | 0.0869 [0.0781, 0.0969] | 0.7403 |
| unihan | 9,144 | 26 | 0.9332 | 0.9263 | 0.9298 [0.9235, 0.9358] | 0.0816 [0.0736, 0.0907] | 0.7614 |

## By script of the reference character (micro)

| Script | N ref | Detection recall | End-to-end recall [95% CI] | Recognition acc. on matched | Bag recall |
|---|---|---|---|---|---|
| Chinese characters | 1,232 | 0.9391 | 0.7403 [0.7076, 0.7708] | 0.7882 | 0.7427 |
| Hangul syllables (precomposed) | 2,908 | 1.0000 | 0.9935 [0.9906, 0.9960] | 0.9935 | 0.9935 |
| Archaic Hangul (conjoining jamo) | 775 | 1.0000 | 0.9368 [0.9219, 0.9501] | 0.9368 | 0.9368 |

## By script of the predicted character (micro)

| Script | N pred | End-to-end precision | Unmatched predictions (insertions) |
|---|---|---|---|
| Chinese characters | 1,087 | 0.8390 | 1 |
| Hangul syllables (precomposed) | 3,033 | 0.9525 | 33 |
| Archaic Hangul (conjoining jamo) | 758 | 0.9578 | 5 |
| Other | 1 | 0.0000 | 0 |

## Error budget (micro)

| | Count | Share of reference |
|---|---|---|
| Correct (box and label) | 4,527 | 0.9211 |
| Substitution (box matched, label wrong) | 313 | 0.0637 |
| Deletion (reference character not detected) | 75 | 0.0153 |
| Insertion (prediction without reference) | 39 | 0.0079 |

## Routing of matched characters (reference script > recognizer branch)

| Reference script > branch | Matched | Correct | Accuracy |
|---|---|---|---|
| hangul>old | 2,908 | 2,889 | 0.9935 |
| hanja>kuk | 1,087 | 912 | 0.8390 |
| hanja>old | 70 | 0 | 0.0000 |
| old_hangul>old | 775 | 726 | 0.9368 |

## Per volume (micro inside the volume)

| Volume | Pages | e2e_f1 | cer_aligned | bag_f1 | cer_seq |
|---|---|---|---|---|---|
| 001 | 10 | 0.9244 | 0.0869 | 0.9251 | 0.9715 |
