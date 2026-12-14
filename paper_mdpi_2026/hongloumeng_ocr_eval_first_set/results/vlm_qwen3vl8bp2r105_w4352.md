# Qwen3-VL-8B-Instruct p2 rp1.05 (w4352) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 12,511
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.2153 [0.1030, 0.5560] | 0.4515 | 0.2153 [0.1030, 0.5560] |
| bag_recall | 0.5479 [0.5148, 0.5763] | 0.5482 | 0.5479 [0.5148, 0.5763] |
| bag_f1 | 0.3091 [0.1719, 0.5610] | 0.4673 | 0.3091 [0.1719, 0.5610] |
| cer_seq | 2.1318 [0.5761, 4.6031] | 2.1150 | 2.1318 [0.5761, 4.6031] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.2153 | 0.5479 | 0.3091 [0.1719, 0.5610] | 0.9294 |
| unihan | 9,144 | 11 | 0.2161 | 0.5502 | 0.3103 [0.1724, 0.5639] | 0.9383 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.9294 [0.9156, 0.9420] | – | – |
| Hangul syllables (precomposed) | 2,908 | 0.5323 [0.4825, 0.5746] | – | – |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.3091 | 0.5479 | 2.1318 |
