# Deployed pipeline vs. compared label, without the eight shifted records — char-level evaluation

- pages: 2 (per volume: 002: 1, 004: 1)
- reference characters: 585 (ignored records: 8); predicted characters: 580
- matching: one-to-one, IoU >= 0.5
- 95% intervals: stratified page-level bootstrap, B = 0

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| det_precision | 0.9862 | 0.9861 | 0.9861 |
| det_recall | 0.9778 | 0.9778 | 0.9778 |
| det_f1 | 0.9820 | 0.9819 | 0.9819 |
| e2e_precision | 0.8776 | 0.8769 | 0.8769 |
| e2e_recall | 0.8701 | 0.8691 | 0.8691 |
| e2e_f1 | 0.8738 | 0.8730 | 0.8730 |
| rec_acc_matched | 0.8899 | 0.8889 | 0.8889 |
| cer_aligned | 0.1436 | 0.1447 | 0.1447 |
| bag_precision | 0.8793 | 0.8787 | 0.8787 |
| bag_recall | 0.8718 | 0.8708 | 0.8708 |
| bag_f1 | 0.8755 | 0.8747 | 0.8747 |
| cer_seq | 0.8701 | 0.8701 | 0.8701 |
| order_agreement | 0.3374 | 0.3382 | 0.3382 |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | E2E precision | E2E recall | E2E F1 [95% CI] | CER aligned [95% CI] | Chinese-character e2e recall |
|---|---|---|---|---|---|---|---|
| strict | – | 0 | 0.8776 | 0.8701 | 0.8738 | 0.1436 | 0.7396 |
| unihan | 9,144 | 7 | 0.8897 | 0.8821 | 0.8858 | 0.1316 | 0.7639 |

## By script of the reference character (micro)

| Script | N ref | Detection recall | End-to-end recall [95% CI] | Recognition acc. on matched | Bag recall |
|---|---|---|---|---|---|
| Chinese characters | 288 | 0.9583 | 0.7396 | 0.7717 | 0.7396 |
| Hangul syllables (precomposed) | 221 | 0.9955 | 0.9955 | 1.0000 | 1.0000 |
| Archaic Hangul (conjoining jamo) | 76 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |

## By script of the predicted character (micro)

| Script | N pred | End-to-end precision | Unmatched predictions (insertions) |
|---|---|---|---|
| Chinese characters | 234 | 0.9103 | 0 |
| Hangul syllables (precomposed) | 259 | 0.8494 | 6 |
| Archaic Hangul (conjoining jamo) | 87 | 0.8736 | 2 |

## Error budget (micro)

| | Count | Share of reference |
|---|---|---|
| Correct (box and label) | 509 | 0.8701 |
| Substitution (box matched, label wrong) | 63 | 0.1077 |
| Deletion (reference character not detected) | 13 | 0.0222 |
| Insertion (prediction without reference) | 8 | 0.0137 |

## Routing of matched characters (reference script > recognizer branch)

| Reference script > branch | Matched | Correct | Accuracy |
|---|---|---|---|
| hangul>old | 220 | 220 | 1.0000 |
| hanja>kuk | 234 | 213 | 0.9103 |
| hanja>old | 42 | 0 | 0.0000 |
| old_hangul>old | 76 | 76 | 1.0000 |

## Per volume (micro inside the volume)

| Volume | Pages | e2e_f1 | cer_aligned | bag_f1 | cer_seq |
|---|---|---|---|---|---|
| 002 | 1 | 0.9306 | 0.0839 | 0.9306 | 0.8691 |
| 004 | 1 | 0.8153 | 0.2056 | 0.8188 | 0.8711 |
