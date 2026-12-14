# Qwen3-VL-8B-Instruct p3 (w3360) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 15,654
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.1670 [0.0761, 0.5564] | 0.4444 | 0.1670 [0.0761, 0.5564] |
| bag_recall | 0.5318 [0.4887, 0.5649] | 0.5309 | 0.5318 [0.4887, 0.5649] |
| bag_f1 | 0.2542 [0.1317, 0.5583] | 0.4545 | 0.2542 [0.1317, 0.5583] |
| cer_seq | 2.7390 [0.5444, 6.0138] | 2.8157 | 2.7390 [0.5444, 6.0138] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.1670 | 0.5318 | 0.2542 [0.1317, 0.5583] | 0.9407 |
| unihan | 9,144 | 16 | 0.1680 | 0.5351 | 0.2557 [0.1325, 0.5619] | 0.9537 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.9407 [0.9281, 0.9540] | – | – |
| Hangul syllables (precomposed) | 2,908 | 0.5003 [0.4333, 0.5535] | – | – |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2542 | 0.5318 | 2.7390 |
