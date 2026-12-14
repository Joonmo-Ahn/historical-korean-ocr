# Qwen3-VL-8B-Instruct p1 rp1.05 (w4352) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 5,954 (ignored records: 11); predicted characters: 11,638
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.3656 [0.1797, 0.7417] | 0.7003 | 0.6228 [0.6059, 0.7410] |
| bag_recall | 0.7146 [0.6901, 0.7366] | 0.7132 | 0.7168 [0.6900, 0.7388] |
| bag_f1 | 0.4837 [0.2857, 0.7381] | 0.6970 | 0.6325 [0.6109, 0.7397] |
| cer_seq | 1.3151 [0.2910, 3.2746] | 1.3162 | 1.5438 [0.2849, 4.0875] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.3656 | 0.7146 | 0.4837 [0.2857, 0.7381] | 0.9369 |
| unihan | 9,144 | 67 | 0.3714 | 0.7259 | 0.4914 [0.2905, 0.7497] | 0.9594 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.9369 [0.9284, 0.9444] | – | – |
| Hangul syllables (precomposed) | 2,269 | 0.6448 [0.5836, 0.6967] | – | – |
| Archaic Hangul (conjoining jamo) | 705 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.7195 | 0.7103 | 0.3785 |
| 002 | 3 | 0.7370 | 0.7378 | 0.2656 |
| 003 | 3 | 0.1406 | 0.6498 | 7.7547 |
| 004 | 1 | 0.7251 | 0.7237 | 0.2763 |
| 005 | 3 | 0.7385 | 0.7427 | 0.2940 |
| 006 | 3 | 0.7343 | 0.7367 | 0.2939 |
