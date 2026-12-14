# PaddleOCR korean (w1120) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 1,730
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.5133 [0.4731, 0.5493] | 0.5133 | 0.5133 [0.4731, 0.5493] |
| bag_recall | 0.1807 [0.1625, 0.1967] | 0.1809 | 0.1807 [0.1625, 0.1967] |
| bag_f1 | 0.2673 [0.2434, 0.2870] | 0.2666 | 0.2673 [0.2434, 0.2870] |
| cer_seq | 0.9396 [0.9332, 0.9460] | 0.9394 | 0.9396 [0.9332, 0.9460] |
| char_coverage | 0.9951 [0.9883, 1.0000] | 0.9953 | 0.9951 [0.9883, 1.0000] |
| vocab_coverage | 0.5917 [0.5850, 0.5976] | 0.5917 | 0.5917 [0.5850, 0.5976] |
| bag_recall_invocab | 0.3054 [0.2739, 0.3340] | 0.3060 | 0.3054 [0.2739, 0.3340] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.5133 | 0.1807 | 0.2673 [0.2434, 0.2870] | 0.0000 |
| unihan | 9,144 | 0 | 0.5133 | 0.1807 | 0.2673 [0.2434, 0.2870] | 0.0000 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9886 |
| Hangul syllables (precomposed) | 2,908 | 0.3054 [0.2739, 0.3340] | 1.0000 | 0.9979 |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9948 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2673 | 0.1807 | 0.9396 |
