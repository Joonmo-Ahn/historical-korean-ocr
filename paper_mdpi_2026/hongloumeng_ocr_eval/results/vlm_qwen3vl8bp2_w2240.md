# Qwen3-VL-8B-Instruct p2 (w2240) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 115,356
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.0428 [0.0380, 0.0496] | 0.0678 | 0.0434 [0.0394, 0.0550] |
| bag_recall | 0.4237 [0.3982, 0.4482] | 0.4220 | 0.4428 [0.4217, 0.4635] |
| bag_f1 | 0.0777 [0.0695, 0.0890] | 0.0975 | 0.0791 [0.0720, 0.0966] |
| cer_seq | 9.5629 [8.3372, 10.6400] | 9.6072 | 9.8605 [8.9808, 10.6510] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.0428 | 0.4237 | 0.0777 [0.0695, 0.0890] | 0.9215 |
| unihan | 9,144 | 60 | 0.0433 | 0.4289 | 0.0787 [0.0704, 0.0901] | 0.9416 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.9215 [0.9103, 0.9325] | – | – |
| Hangul syllables (precomposed) | 6,794 | 0.3225 [0.2797, 0.3630] | – | – |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.0772 | 0.3921 | 8.8743 |
| 002 | 3 | 0.0853 | 0.4817 | 9.8577 |
| 003 | 3 | 0.0666 | 0.4076 | 10.9057 |
| 004 | 1 | 0.0866 | 0.4971 | 10.0450 |
| 005 | 3 | 0.0747 | 0.4363 | 10.2867 |
| 006 | 3 | 0.0842 | 0.4423 | 9.1934 |
