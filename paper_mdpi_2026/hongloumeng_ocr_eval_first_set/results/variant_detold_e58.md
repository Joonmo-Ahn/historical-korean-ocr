# detold_e58 — char-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 4,895
- matching: one-to-one, IoU >= 0.5
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| det_precision | 0.9822 [0.9739, 0.9884] | 0.9822 | 0.9822 [0.9739, 0.9884] |
| det_recall | 0.9782 [0.9719, 0.9832] | 0.9781 | 0.9782 [0.9719, 0.9832] |
| det_f1 | 0.9802 [0.9731, 0.9856] | 0.9801 | 0.9802 [0.9731, 0.9856] |
| e2e_precision | 0.9091 [0.8978, 0.9187] | 0.9087 | 0.9091 [0.8978, 0.9187] |
| e2e_recall | 0.9054 [0.8946, 0.9151] | 0.9049 | 0.9054 [0.8946, 0.9151] |
| e2e_f1 | 0.9072 [0.8963, 0.9166] | 0.9068 | 0.9072 [0.8963, 0.9166] |
| rec_acc_matched | 0.9255 [0.9192, 0.9316] | 0.9252 | 0.9255 [0.9192, 0.9316] |
| cer_aligned | 0.1123 [0.0980, 0.1298] | 0.1128 | 0.1123 [0.0980, 0.1298] |
| bag_precision | 0.9101 [0.8988, 0.9196] | 0.9097 | 0.9101 [0.8988, 0.9196] |
| bag_recall | 0.9064 [0.8957, 0.9160] | 0.9059 | 0.9064 [0.8957, 0.9160] |
| bag_f1 | 0.9083 [0.8974, 0.9175] | 0.9078 | 0.9083 [0.8974, 0.9175] |
| cer_seq | 0.9740 [0.9696, 0.9778] | 0.9739 | 0.9740 [0.9696, 0.9778] |
| order_agreement | 0.2415 [0.2258, 0.2613] | 0.2417 | 0.2415 [0.2258, 0.2613] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | E2E precision | E2E recall | E2E F1 [95% CI] | CER aligned [95% CI] | Chinese-character e2e recall |
|---|---|---|---|---|---|---|---|
| strict | – | 0 | 0.9091 | 0.9054 | 0.9072 [0.8963, 0.9166] | 0.1123 [0.0980, 0.1298] | 0.6924 |
| unihan | 9,144 | 21 | 0.9134 | 0.9097 | 0.9115 [0.9006, 0.9210] | 0.1080 [0.0936, 0.1257] | 0.7094 |

## By script of the reference character (micro)

| Script | N ref | Detection recall | End-to-end recall [95% CI] | Recognition acc. on matched | Bag recall |
|---|---|---|---|---|---|
| Chinese characters | 1,232 | 0.9156 | 0.6924 [0.6485, 0.7341] | 0.7562 | 0.6956 |
| Hangul syllables (precomposed) | 2,908 | 0.9993 | 0.9887 [0.9848, 0.9922] | 0.9893 | 0.9890 |
| Archaic Hangul (conjoining jamo) | 775 | 0.9987 | 0.9316 [0.9120, 0.9483] | 0.9328 | 0.9316 |

## By script of the predicted character (micro)

| Script | N pred | End-to-end precision | Unmatched predictions (insertions) |
|---|---|---|---|
| Chinese characters | 1,014 | 0.8412 | 1 |
| Hangul syllables (precomposed) | 3,095 | 0.9289 | 66 |
| Archaic Hangul (conjoining jamo) | 784 | 0.9209 | 19 |
| Other | 2 | 0.0000 | 1 |

## Error budget (micro)

| | Count | Share of reference |
|---|---|---|
| Correct (box and label) | 4,450 | 0.9054 |
| Substitution (box matched, label wrong) | 358 | 0.0728 |
| Deletion (reference character not detected) | 107 | 0.0218 |
| Insertion (prediction without reference) | 87 | 0.0177 |

## Routing of matched characters (reference script > recognizer branch)

| Reference script > branch | Matched | Correct | Accuracy |
|---|---|---|---|
| hangul>old | 2,906 | 2,875 | 0.9893 |
| hanja>kuk | 1,014 | 853 | 0.8412 |
| hanja>old | 114 | 0 | 0.0000 |
| old_hangul>old | 774 | 722 | 0.9328 |

## Per volume (micro inside the volume)

| Volume | Pages | e2e_f1 | cer_aligned | bag_f1 | cer_seq |
|---|---|---|---|---|---|
| 001 | 10 | 0.9072 | 0.1123 | 0.9083 | 0.9740 |
