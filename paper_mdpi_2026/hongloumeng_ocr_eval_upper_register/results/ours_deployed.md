# Deployed pipeline (ours), upper register — char-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 5,954 (ignored records: 11); predicted characters: 5,987
- matching: one-to-one, IoU >= 0.5
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| det_precision | 0.9634 [0.9530, 0.9724] | 0.9640 | 0.9585 [0.9467, 0.9686] |
| det_recall | 0.9688 [0.9651, 0.9724] | 0.9682 | 0.9693 [0.9661, 0.9725] |
| det_f1 | 0.9661 [0.9597, 0.9718] | 0.9658 | 0.9636 [0.9561, 0.9699] |
| e2e_precision | 0.8143 [0.7980, 0.8288] | 0.8141 | 0.7957 [0.7781, 0.8113] |
| e2e_recall | 0.8188 [0.8080, 0.8291] | 0.8162 | 0.8033 [0.7914, 0.8135] |
| e2e_f1 | 0.8165 [0.8033, 0.8288] | 0.8149 | 0.7993 [0.7843, 0.8122] |
| rec_acc_matched | 0.8452 [0.8351, 0.8550] | 0.8424 | 0.8283 [0.8163, 0.8391] |
| cer_aligned | 0.2180 [0.2009, 0.2377] | 0.2218 | 0.2401 [0.2204, 0.2659] |
| bag_precision | 0.8156 [0.8000, 0.8297] | 0.8155 | 0.7969 [0.7799, 0.8121] |
| bag_recall | 0.8201 [0.8097, 0.8302] | 0.8176 | 0.8046 [0.7933, 0.8146] |
| bag_f1 | 0.8179 [0.8050, 0.8297] | 0.8163 | 0.8005 [0.7862, 0.8131] |
| cer_seq | 0.8886 [0.8771, 0.8994] | 0.8887 | 0.8958 [0.8865, 0.9058] |
| order_agreement | 0.3145 [0.3004, 0.3298] | 0.3156 | 0.3075 [0.2969, 0.3182] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | E2E precision | E2E recall | E2E F1 [95% CI] | CER aligned [95% CI] | Chinese-character e2e recall |
|---|---|---|---|---|---|---|---|
| strict | – | 0 | 0.8143 | 0.8188 | 0.8165 [0.8033, 0.8288] | 0.2180 [0.2009, 0.2377] | 0.6953 |
| unihan | 9,144 | 69 | 0.8258 | 0.8304 | 0.8281 [0.8156, 0.8396] | 0.2064 [0.1902, 0.2252] | 0.7185 |

## By script of the reference character (micro)

| Script | N ref | Detection recall | End-to-end recall [95% CI] | Recognition acc. on matched | Bag recall |
|---|---|---|---|---|---|
| Chinese characters | 2,980 | 0.9376 | 0.6953 [0.6763, 0.7135] | 0.7416 | 0.6980 |
| Hangul syllables (precomposed) | 2,269 | 1.0000 | 0.9766 [0.9716, 0.9816] | 0.9766 | 0.9766 |
| Archaic Hangul (conjoining jamo) | 705 | 1.0000 | 0.8326 [0.8000, 0.8641] | 0.8326 | 0.8326 |

## By script of the predicted character (micro)

| Script | N pred | End-to-end precision | Unmatched predictions (insertions) |
|---|---|---|---|
| Chinese characters | 2,365 | 0.8761 | 2 |
| Hangul syllables (precomposed) | 2,851 | 0.7773 | 171 |
| Archaic Hangul (conjoining jamo) | 769 | 0.7633 | 46 |
| Other | 2 | 0.0000 | 0 |

## Error budget (micro)

| | Count | Share of reference |
|---|---|---|
| Correct (box and label) | 4,875 | 0.8188 |
| Substitution (box matched, label wrong) | 893 | 0.1500 |
| Deletion (reference character not detected) | 186 | 0.0312 |
| Insertion (prediction without reference) | 219 | 0.0368 |

## Routing of matched characters (reference script > recognizer branch)

| Reference script > branch | Matched | Correct | Accuracy |
|---|---|---|---|
| hangul>old | 2,269 | 2,216 | 0.9766 |
| hanja>kuk | 2,365 | 2,072 | 0.8761 |
| hanja>old | 429 | 0 | 0.0000 |
| old_hangul>old | 705 | 587 | 0.8326 |

## Per volume (micro inside the volume)

| Volume | Pages | e2e_f1 | cer_aligned | bag_f1 | cer_seq |
|---|---|---|---|---|---|
| 001 | 10 | 0.8488 | 0.1732 | 0.8500 | 0.8686 |
| 002 | 3 | 0.9128 | 0.0978 | 0.9128 | 0.8622 |
| 003 | 3 | 0.8053 | 0.2301 | 0.8053 | 0.9166 |
| 004 | 1 | 0.7836 | 0.2335 | 0.7836 | 0.8794 |
| 005 | 3 | 0.7650 | 0.2712 | 0.7687 | 0.9024 |
| 006 | 3 | 0.6803 | 0.4348 | 0.6828 | 0.9455 |
