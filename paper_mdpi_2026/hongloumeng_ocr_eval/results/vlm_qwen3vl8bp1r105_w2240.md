# Qwen3-VL-8B-Instruct p1 rp1.05 (w2240) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 100,001
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.0496 [0.0412, 0.0629] | 0.1741 | 0.0505 [0.0434, 0.1696] |
| bag_recall | 0.4256 [0.4018, 0.4494] | 0.4245 | 0.4349 [0.4159, 0.4556] |
| bag_f1 | 0.0888 [0.0750, 0.1096] | 0.1676 | 0.0900 [0.0788, 0.1588] |
| cer_seq | 8.3000 [6.5887, 9.9403] | 8.2779 | 8.7327 [7.2860, 10.0583] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.0496 | 0.4256 | 0.0888 [0.0750, 0.1096] | 0.9185 |
| unihan | 9,144 | 60 | 0.0502 | 0.4308 | 0.0899 [0.0760, 0.1108] | 0.9386 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.9185 [0.9044, 0.9315] | – | – |
| Hangul syllables (precomposed) | 6,794 | 0.3271 [0.2864, 0.3667] | – | – |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.0976 | 0.4281 | 7.4863 |
| 002 | 3 | 0.0821 | 0.4643 | 9.8901 |
| 003 | 3 | 0.0916 | 0.4063 | 7.6970 |
| 004 | 1 | 0.0961 | 0.5225 | 9.4599 |
| 005 | 3 | 0.1129 | 0.3817 | 5.6554 |
| 006 | 3 | 0.0599 | 0.4064 | 12.2076 |
