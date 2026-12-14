# Qwen3-VL-8B-Instruct p2 (w4352) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 15,264
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.1666 [0.0777, 0.5243] | 0.4185 | 0.1666 [0.0777, 0.5243] |
| bag_recall | 0.5174 [0.4289, 0.5748] | 0.5186 | 0.5174 [0.4289, 0.5748] |
| bag_f1 | 0.2520 [0.1324, 0.5373] | 0.4349 | 0.2520 [0.1324, 0.5373] |
| cer_seq | 2.7093 [0.6252, 5.7254] | 2.7560 | 2.7093 [0.6252, 5.7254] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.1666 | 0.5174 | 0.2520 [0.1324, 0.5373] | 0.8531 |
| unihan | 9,144 | 11 | 0.1673 | 0.5196 | 0.2531 [0.1330, 0.5397] | 0.8620 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.8531 [0.7088, 0.9339] | – | – |
| Hangul syllables (precomposed) | 2,908 | 0.5131 [0.4241, 0.5778] | – | – |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2520 | 0.5174 | 2.7093 |
