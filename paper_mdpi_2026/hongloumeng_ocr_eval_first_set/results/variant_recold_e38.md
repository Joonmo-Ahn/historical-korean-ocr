# recold_e38 — char-level evaluation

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
| e2e_precision | 0.9067 [0.8980, 0.9151] | 0.9065 | 0.9067 [0.8980, 0.9151] |
| e2e_recall | 0.9001 [0.8910, 0.9092] | 0.8998 | 0.9001 [0.8910, 0.9092] |
| e2e_f1 | 0.9034 [0.8946, 0.9121] | 0.9031 | 0.9034 [0.8946, 0.9121] |
| rec_acc_matched | 0.9140 [0.9062, 0.9219] | 0.9138 | 0.9140 [0.9062, 0.9219] |
| cer_aligned | 0.1078 [0.0977, 0.1190] | 0.1082 | 0.1078 [0.0977, 0.1190] |
| bag_precision | 0.9082 [0.9000, 0.9157] | 0.9079 | 0.9082 [0.9000, 0.9157] |
| bag_recall | 0.9015 [0.8930, 0.9099] | 0.9012 | 0.9015 [0.8930, 0.9099] |
| bag_f1 | 0.9048 [0.8967, 0.9127] | 0.9045 | 0.9048 [0.8967, 0.9127] |
| cer_seq | 0.9725 [0.9674, 0.9769] | 0.9724 | 0.9725 [0.9674, 0.9769] |
| order_agreement | 0.2386 [0.2237, 0.2573] | 0.2390 | 0.2386 [0.2237, 0.2573] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | E2E precision | E2E recall | E2E F1 [95% CI] | CER aligned [95% CI] | Chinese-character e2e recall |
|---|---|---|---|---|---|---|---|
| strict | – | 0 | 0.9067 | 0.9001 | 0.9034 [0.8946, 0.9121] | 0.1078 [0.0977, 0.1190] | 0.7403 |
| unihan | 9,144 | 26 | 0.9121 | 0.9054 | 0.9087 [0.9007, 0.9167] | 0.1025 [0.0930, 0.1131] | 0.7614 |

## By script of the reference character (micro)

| Script | N ref | Detection recall | End-to-end recall [95% CI] | Recognition acc. on matched | Bag recall |
|---|---|---|---|---|---|
| Chinese characters | 1,232 | 0.9391 | 0.7403 [0.7076, 0.7708] | 0.7882 | 0.7427 |
| Hangul syllables (precomposed) | 2,908 | 1.0000 | 0.9742 [0.9691, 0.9793] | 0.9742 | 0.9756 |
| Archaic Hangul (conjoining jamo) | 775 | 1.0000 | 0.8761 [0.8566, 0.8956] | 0.8761 | 0.8761 |

## By script of the predicted character (micro)

| Script | N pred | End-to-end precision | Unmatched predictions (insertions) |
|---|---|---|---|
| Chinese characters | 1,087 | 0.8390 | 1 |
| Hangul syllables (precomposed) | 3,057 | 0.9267 | 31 |
| Archaic Hangul (conjoining jamo) | 733 | 0.9263 | 7 |
| Other | 2 | 0.0000 | 0 |

## Error budget (micro)

| | Count | Share of reference |
|---|---|---|
| Correct (box and label) | 4,424 | 0.9001 |
| Substitution (box matched, label wrong) | 416 | 0.0846 |
| Deletion (reference character not detected) | 75 | 0.0153 |
| Insertion (prediction without reference) | 39 | 0.0079 |

## Routing of matched characters (reference script > recognizer branch)

| Reference script > branch | Matched | Correct | Accuracy |
|---|---|---|---|
| hangul>old | 2,908 | 2,833 | 0.9742 |
| hanja>kuk | 1,087 | 912 | 0.8390 |
| hanja>old | 70 | 0 | 0.0000 |
| old_hangul>old | 775 | 679 | 0.8761 |

## Per volume (micro inside the volume)

| Volume | Pages | e2e_f1 | cer_aligned | bag_f1 | cer_seq |
|---|---|---|---|---|---|
| 001 | 10 | 0.9034 | 0.1078 | 0.9048 | 0.9725 |
