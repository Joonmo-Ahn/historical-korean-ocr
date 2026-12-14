# PaddleOCR korean (w2240) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 1,518
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.4710 [0.4220, 0.5121] | 0.4688 | 0.4710 [0.4220, 0.5121] |
| bag_recall | 0.1455 [0.1280, 0.1618] | 0.1452 | 0.1455 [0.1280, 0.1618] |
| bag_f1 | 0.2223 [0.1971, 0.2448] | 0.2212 | 0.2223 [0.1971, 0.2448] |
| cer_seq | 0.9443 [0.9401, 0.9486] | 0.9444 | 0.9443 [0.9401, 0.9486] |
| char_coverage | 1.0000 [1.0000, 1.0000] | 1.0000 | 1.0000 [1.0000, 1.0000] |
| vocab_coverage | 0.5917 [0.5850, 0.5976] | 0.5917 | 0.5917 [0.5850, 0.5976] |
| bag_recall_invocab | 0.2459 [0.2157, 0.2743] | 0.2456 | 0.2459 [0.2157, 0.2743] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.4710 | 0.1455 | 0.2223 [0.1971, 0.2448] | 0.0000 |
| unihan | 9,144 | 0 | 0.4710 | 0.1455 | 0.2223 [0.1971, 0.2448] | 0.0000 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |
| Hangul syllables (precomposed) | 2,908 | 0.2459 [0.2157, 0.2743] | 1.0000 | 1.0000 |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2223 | 0.1455 | 0.9443 |
