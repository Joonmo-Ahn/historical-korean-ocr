# Qwen3-VL-8B-Instruct p1 rp1.05 (w4352) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 30,289
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.1959 [0.1291, 0.3108] | 0.5246 | 0.2786 [0.2529, 0.5001] |
| bag_recall | 0.5094 [0.4882, 0.5289] | 0.5108 | 0.5060 [0.4828, 0.5276] |
| bag_f1 | 0.2830 [0.2054, 0.3905] | 0.4771 | 0.2976 [0.2655, 0.4319] |
| cer_seq | 2.3377 [1.4217, 3.5928] | 2.2750 | 3.9271 [2.7624, 5.4803] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.1959 | 0.5094 | 0.2830 [0.2054, 0.3905] | 0.9107 |
| unihan | 9,144 | 62 | 0.1980 | 0.5147 | 0.2860 [0.2079, 0.3928] | 0.9315 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.9107 [0.8808, 0.9363] | – | – |
| Hangul syllables (precomposed) | 6,794 | 0.4741 [0.4408, 0.5059] | – | – |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.5602 | 0.5314 | 0.5666 |
| 002 | 3 | 0.5666 | 0.4865 | 0.7231 |
| 003 | 3 | 0.1968 | 0.5026 | 3.8333 |
| 004 | 1 | 0.0916 | 0.5499 | 10.5108 |
| 005 | 3 | 0.1853 | 0.4746 | 3.9993 |
| 006 | 3 | 0.1849 | 0.4912 | 3.9294 |
