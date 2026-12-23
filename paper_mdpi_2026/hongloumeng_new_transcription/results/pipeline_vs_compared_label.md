# Deployed pipeline vs. compared label — char-level evaluation

- pages: 2 (per volume: 002: 1, 004: 1)
- reference characters: 593 (ignored records: 0); predicted characters: 588
- matching: one-to-one, IoU >= 0.5
- 95% intervals: stratified page-level bootstrap, B = 0

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| det_precision | 0.9864 | 0.9864 | 0.9864 |
| det_recall | 0.9781 | 0.9781 | 0.9781 |
| det_f1 | 0.9822 | 0.9822 | 0.9822 |
| e2e_precision | 0.8776 | 0.8778 | 0.8778 |
| e2e_recall | 0.8702 | 0.8699 | 0.8699 |
| e2e_f1 | 0.8738 | 0.8738 | 0.8738 |
| rec_acc_matched | 0.8897 | 0.8895 | 0.8895 |
| cer_aligned | 0.1433 | 0.1436 | 0.1436 |
| bag_precision | 0.8793 | 0.8795 | 0.8795 |
| bag_recall | 0.8718 | 0.8716 | 0.8716 |
| bag_f1 | 0.8755 | 0.8755 | 0.8755 |
| cer_seq | 0.8685 | 0.8685 | 0.8685 |
| order_agreement | 0.3328 | 0.3329 | 0.3329 |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | E2E precision | E2E recall | E2E F1 [95% CI] | CER aligned [95% CI] | Chinese-character e2e recall |
|---|---|---|---|---|---|---|---|
| strict | – | 0 | 0.8776 | 0.8702 | 0.8738 | 0.1433 | 0.7432 |
| unihan | 9,144 | 7 | 0.8895 | 0.8820 | 0.8857 | 0.1315 | 0.7669 |

## By script of the reference character (micro)

| Script | N ref | Detection recall | End-to-end recall [95% CI] | Recognition acc. on matched | Bag recall |
|---|---|---|---|---|---|
| Chinese characters | 296 | 0.9595 | 0.7432 | 0.7746 | 0.7432 |
| Hangul syllables (precomposed) | 221 | 0.9955 | 0.9955 | 1.0000 | 1.0000 |
| Archaic Hangul (conjoining jamo) | 76 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |

## By script of the predicted character (micro)

| Script | N pred | End-to-end precision | Unmatched predictions (insertions) |
|---|---|---|---|
| Chinese characters | 241 | 0.9129 | 0 |
| Hangul syllables (precomposed) | 260 | 0.8462 | 6 |
| Archaic Hangul (conjoining jamo) | 87 | 0.8736 | 2 |

## Error budget (micro)

| | Count | Share of reference |
|---|---|---|
| Correct (box and label) | 516 | 0.8702 |
| Substitution (box matched, label wrong) | 64 | 0.1079 |
| Deletion (reference character not detected) | 13 | 0.0219 |
| Insertion (prediction without reference) | 8 | 0.0135 |

## Routing of matched characters (reference script > recognizer branch)

| Reference script > branch | Matched | Correct | Accuracy |
|---|---|---|---|
| hangul>old | 220 | 220 | 1.0000 |
| hanja>kuk | 241 | 220 | 0.9129 |
| hanja>old | 43 | 0 | 0.0000 |
| old_hangul>old | 76 | 76 | 1.0000 |

## Per volume (micro inside the volume)

| Volume | Pages | e2e_f1 | cer_aligned | bag_f1 | cer_seq |
|---|---|---|---|---|---|
| 002 | 1 | 0.9306 | 0.0839 | 0.9306 | 0.8691 |
| 004 | 1 | 0.8169 | 0.2034 | 0.8203 | 0.8678 |
