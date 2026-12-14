# PaddleOCR ppocrv6 (w4480) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 1,920
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.4031 [0.3459, 0.4528] | 0.3939 | 0.4031 [0.3459, 0.4528] |
| bag_recall | 0.1575 [0.1225, 0.1920] | 0.1588 | 0.1575 [0.1225, 0.1920] |
| bag_f1 | 0.2265 [0.1819, 0.2681] | 0.2246 | 0.2265 [0.1819, 0.2681] |
| cer_seq | 0.9577 [0.9491, 0.9650] | 0.9572 | 0.9577 [0.9491, 0.9650] |
| char_coverage | 0.9821 [0.9678, 0.9952] | 0.9824 | 0.9821 [0.9678, 0.9952] |
| vocab_coverage | 0.2498 [0.2444, 0.2550] | 0.2498 | 0.2498 [0.2444, 0.2550] |
| bag_recall_invocab | 0.6303 [0.4992, 0.7570] | 0.6302 | 0.6303 [0.4992, 0.7570] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.4031 | 0.1575 | 0.2265 [0.1819, 0.2681] | 0.6282 |
| unihan | 9,144 | 8 | 0.4073 | 0.1591 | 0.2288 [0.1847, 0.2700] | 0.6347 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.6282 [0.4979, 0.7543] | 0.9968 | 0.9870 |
| Hangul syllables (precomposed) | 2,908 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9801 |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9819 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2265 | 0.1575 | 0.9577 |
