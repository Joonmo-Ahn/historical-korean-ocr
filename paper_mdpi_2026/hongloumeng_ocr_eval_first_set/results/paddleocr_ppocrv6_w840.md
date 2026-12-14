# PaddleOCR ppocrv6 (w840) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 2,770
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.3877 [0.3708, 0.4057] | 0.3895 | 0.3877 [0.3708, 0.4057] |
| bag_recall | 0.2185 [0.2115, 0.2253] | 0.2184 | 0.2185 [0.2115, 0.2253] |
| bag_f1 | 0.2795 [0.2702, 0.2879] | 0.2796 | 0.2795 [0.2702, 0.2879] |
| cer_seq | 0.9664 [0.9616, 0.9710] | 0.9666 | 0.9664 [0.9616, 0.9710] |
| char_coverage | 1.0000 [1.0000, 1.0000] | 1.0000 | 1.0000 [1.0000, 1.0000] |
| vocab_coverage | 0.2498 [0.2444, 0.2550] | 0.2498 | 0.2498 [0.2444, 0.2550] |
| bag_recall_invocab | 0.8746 [0.8600, 0.8881] | 0.8741 | 0.8746 [0.8600, 0.8881] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.3877 | 0.2185 | 0.2795 [0.2702, 0.2879] | 0.8718 |
| unihan | 9,144 | 32 | 0.3993 | 0.2250 | 0.2878 [0.2788, 0.2964] | 0.8977 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.8718 [0.8568, 0.8852] | 0.9968 | 1.0000 |
| Hangul syllables (precomposed) | 2,908 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2795 | 0.2185 | 0.9664 |
