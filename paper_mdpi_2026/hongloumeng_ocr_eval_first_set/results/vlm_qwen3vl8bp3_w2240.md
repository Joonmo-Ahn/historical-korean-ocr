# Qwen3-VL-8B-Instruct p3 (w2240) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 37,886
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.0522 [0.0326, 0.0949] | 0.2363 | 0.0522 [0.0326, 0.0949] |
| bag_recall | 0.4020 [0.3093, 0.4702] | 0.4035 | 0.4020 [0.3093, 0.4702] |
| bag_f1 | 0.0923 [0.0593, 0.1556] | 0.2113 | 0.0923 [0.0593, 0.1556] |
| cer_seq | 7.4505 [4.2961, 10.4862] | 7.5025 | 7.4505 [4.2961, 10.4862] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.0522 | 0.4020 | 0.0923 [0.0593, 0.1556] | 0.8320 |
| unihan | 9,144 | 10 | 0.0524 | 0.4041 | 0.0928 [0.0597, 0.1562] | 0.8401 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.8320 [0.6346, 0.9385] | – | – |
| Hangul syllables (precomposed) | 2,908 | 0.3270 [0.2483, 0.4027] | – | – |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.0923 | 0.4020 | 7.4505 |
