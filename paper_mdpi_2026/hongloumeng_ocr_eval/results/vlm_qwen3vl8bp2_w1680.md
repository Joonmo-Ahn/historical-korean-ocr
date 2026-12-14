# Qwen3-VL-8B-Instruct p2 (w1680) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 115,628
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.0354 [0.0299, 0.0424] | 0.0678 | 0.0382 [0.0316, 0.1495] |
| bag_recall | 0.3517 [0.3138, 0.3863] | 0.3511 | 0.3659 [0.3288, 0.3977] |
| bag_f1 | 0.0644 [0.0546, 0.0761] | 0.0857 | 0.0691 [0.0578, 0.1331] |
| cer_seq | 9.6722 [8.4420, 10.8073] | 9.7423 | 9.4563 [8.0412, 10.7788] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.0354 | 0.3517 | 0.0644 [0.0546, 0.0761] | 0.8772 |
| unihan | 9,144 | 61 | 0.0360 | 0.3570 | 0.0654 [0.0554, 0.0773] | 0.8977 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.8772 [0.8142, 0.9246] | – | – |
| Hangul syllables (precomposed) | 6,794 | 0.2184 [0.1746, 0.2625] | – | – |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.0556 | 0.3349 | 10.8045 |
| 002 | 3 | 0.0604 | 0.2973 | 8.5670 |
| 003 | 3 | 0.0879 | 0.3908 | 7.7093 |
| 004 | 1 | 0.0653 | 0.4149 | 11.3209 |
| 005 | 3 | 0.0701 | 0.3602 | 9.0039 |
| 006 | 3 | 0.0750 | 0.3976 | 9.3324 |
