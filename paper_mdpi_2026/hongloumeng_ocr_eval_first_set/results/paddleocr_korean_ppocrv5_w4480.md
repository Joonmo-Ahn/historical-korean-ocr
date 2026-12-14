# PaddleOCR korean (w4480) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 1,344
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.4874 [0.4617, 0.5140] | 0.4817 | 0.4874 [0.4617, 0.5140] |
| bag_recall | 0.1333 [0.1131, 0.1553] | 0.1333 | 0.1333 [0.1131, 0.1553] |
| bag_f1 | 0.2093 [0.1821, 0.2379] | 0.2076 | 0.2093 [0.1821, 0.2379] |
| cer_seq | 0.9420 [0.9314, 0.9518] | 0.9418 | 0.9420 [0.9314, 0.9518] |
| char_coverage | 0.9965 [0.9922, 1.0000] | 0.9965 | 0.9965 [0.9922, 1.0000] |
| vocab_coverage | 0.5917 [0.5850, 0.5976] | 0.5917 | 0.5917 [0.5850, 0.5976] |
| bag_recall_invocab | 0.2252 [0.1906, 0.2625] | 0.2256 | 0.2252 [0.1906, 0.2625] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.4874 | 0.1333 | 0.2093 [0.1821, 0.2379] | 0.0000 |
| unihan | 9,144 | 0 | 0.4874 | 0.1333 | 0.2093 [0.1821, 0.2379] | 0.0000 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9951 |
| Hangul syllables (precomposed) | 2,908 | 0.2252 [0.1906, 0.2625] | 1.0000 | 0.9972 |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9961 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2093 | 0.1333 | 0.9420 |
