# Qwen3-VL-8B-Instruct p2 (w1680) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 54,292
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.0303 [0.0244, 0.0373] | 0.0318 | 0.0303 [0.0244, 0.0373] |
| bag_recall | 0.3349 [0.2822, 0.3876] | 0.3328 | 0.3349 [0.2822, 0.3876] |
| bag_f1 | 0.0556 [0.0449, 0.0678] | 0.0577 | 0.0556 [0.0449, 0.0678] |
| cer_seq | 10.8045 [9.4346, 11.8212] | 10.8431 | 10.8045 [9.4346, 11.8212] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.0303 | 0.3349 | 0.0556 [0.0449, 0.0678] | 0.8896 |
| unihan | 9,144 | 16 | 0.0306 | 0.3381 | 0.0561 [0.0455, 0.0683] | 0.9026 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.8896 [0.8341, 0.9244] | – | – |
| Hangul syllables (precomposed) | 2,908 | 0.1891 [0.1148, 0.2678] | – | – |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.0556 | 0.3349 | 10.8045 |
