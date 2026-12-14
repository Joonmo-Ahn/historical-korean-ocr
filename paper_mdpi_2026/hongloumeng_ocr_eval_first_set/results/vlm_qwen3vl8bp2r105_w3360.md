# Qwen3-VL-8B-Instruct p2 rp1.05 (w3360) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 12,952
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.1957 [0.0900, 0.5468] | 0.4372 | 0.1957 [0.0900, 0.5468] |
| bag_recall | 0.5158 [0.4243, 0.5823] | 0.5153 | 0.5158 [0.4243, 0.5823] |
| bag_f1 | 0.2838 [0.1481, 0.5586] | 0.4517 | 0.2838 [0.1481, 0.5586] |
| cer_seq | 2.2867 [0.6575, 4.7445] | 2.2653 | 2.2867 [0.6575, 4.7445] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.1957 | 0.5158 | 0.2838 [0.1481, 0.5586] | 0.8880 |
| unihan | 9,144 | 15 | 0.1969 | 0.5188 | 0.2854 [0.1488, 0.5621] | 0.9002 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.8880 [0.7870, 0.9440] | – | – |
| Hangul syllables (precomposed) | 2,908 | 0.4955 [0.3827, 0.5828] | – | – |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2838 | 0.5158 | 2.2867 |
