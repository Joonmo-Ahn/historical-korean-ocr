# Qwen3-VL-8B-Instruct p3 (w3360) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 5,954 (ignored records: 11); predicted characters: 5,845
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.7456 [0.7340, 0.7565] | 0.7455 | 0.7465 [0.7365, 0.7560] |
| bag_recall | 0.7319 [0.7189, 0.7452] | 0.7313 | 0.7368 [0.7276, 0.7454] |
| bag_f1 | 0.7387 [0.7278, 0.7498] | 0.7380 | 0.7416 [0.7325, 0.7499] |
| cer_seq | 0.2852 [0.2683, 0.3053] | 0.2866 | 0.2734 [0.2631, 0.2848] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.7456 | 0.7319 | 0.7387 [0.7278, 0.7498] | 0.9386 |
| unihan | 9,144 | 64 | 0.7565 | 0.7427 | 0.7496 [0.7377, 0.7612] | 0.9601 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.9386 [0.9293, 0.9472] | – | – |
| Hangul syllables (precomposed) | 2,269 | 0.6880 [0.6588, 0.7168] | – | – |
| Archaic Hangul (conjoining jamo) | 705 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.7282 | 0.7172 | 0.3148 |
| 002 | 3 | 0.7321 | 0.7333 | 0.2722 |
| 003 | 3 | 0.7436 | 0.7332 | 0.2731 |
| 004 | 1 | 0.7290 | 0.7276 | 0.2724 |
| 005 | 3 | 0.7645 | 0.7592 | 0.2471 |
| 006 | 3 | 0.7520 | 0.7500 | 0.2606 |
