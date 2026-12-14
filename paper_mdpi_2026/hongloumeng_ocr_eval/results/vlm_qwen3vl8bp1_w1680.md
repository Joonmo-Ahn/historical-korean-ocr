# Qwen3-VL-8B-Instruct p1 (w1680) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 72,239
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.0592 [0.0452, 0.0827] | 0.3002 | 0.0627 [0.0477, 0.2635] |
| bag_recall | 0.3669 [0.3452, 0.3862] | 0.3670 | 0.3776 [0.3529, 0.3995] |
| bag_f1 | 0.1019 [0.0804, 0.1352] | 0.2318 | 0.1060 [0.0838, 0.2221] |
| cer_seq | 6.0812 [4.4026, 7.8730] | 5.9905 | 6.7204 [5.1400, 8.4158] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.0592 | 0.3669 | 0.1019 [0.0804, 0.1352] | 0.9081 |
| unihan | 9,144 | 63 | 0.0601 | 0.3723 | 0.1034 [0.0816, 0.1370] | 0.9292 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.9081 [0.8793, 0.9303] | – | – |
| Hangul syllables (precomposed) | 6,794 | 0.2309 [0.2026, 0.2578] | – | – |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.1080 | 0.3611 | 5.5994 |
| 002 | 3 | 0.0597 | 0.3237 | 9.5550 |
| 003 | 3 | 0.1504 | 0.3889 | 4.1570 |
| 004 | 1 | 0.0724 | 0.4364 | 10.6477 |
| 005 | 3 | 0.1357 | 0.3576 | 4.2224 |
| 006 | 3 | 0.1097 | 0.3976 | 6.1411 |
