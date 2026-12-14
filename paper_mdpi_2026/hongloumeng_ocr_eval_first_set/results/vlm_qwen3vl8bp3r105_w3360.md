# Qwen3-VL-8B-Instruct p3 rp1.05 (w3360) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 9,869
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.2693 [0.1223, 0.5997] | 0.5246 | 0.2693 [0.1223, 0.5997] |
| bag_recall | 0.5408 [0.5018, 0.5691] | 0.5411 | 0.5408 [0.5018, 0.5691] |
| bag_f1 | 0.3596 [0.1969, 0.5781] | 0.5164 | 0.3596 [0.1969, 0.5781] |
| cer_seq | 1.6081 [0.5277, 3.7383] | 1.5954 | 1.6081 [0.5277, 3.7383] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.2693 | 0.5408 | 0.3596 [0.1969, 0.5781] | 0.9399 |
| unihan | 9,144 | 14 | 0.2707 | 0.5436 | 0.3615 [0.1979, 0.5815] | 0.9513 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.9399 [0.9289, 0.9506] | – | – |
| Hangul syllables (precomposed) | 2,908 | 0.5158 [0.4562, 0.5610] | – | – |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.3596 | 0.5408 | 1.6081 |
