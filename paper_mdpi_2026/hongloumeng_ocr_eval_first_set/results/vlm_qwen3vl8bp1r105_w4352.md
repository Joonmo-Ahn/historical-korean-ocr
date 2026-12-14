# Qwen3-VL-8B-Instruct p1 rp1.05 (w4352) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 4,411
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.5922 [0.5625, 0.6324] | 0.6009 | 0.5922 [0.5625, 0.6324] |
| bag_recall | 0.5314 [0.5045, 0.5543] | 0.5318 | 0.5314 [0.5045, 0.5543] |
| bag_f1 | 0.5602 [0.5440, 0.5749] | 0.5605 | 0.5602 [0.5440, 0.5749] |
| cer_seq | 0.5666 [0.5239, 0.6228] | 0.5660 | 0.5666 [0.5239, 0.6228] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.5922 | 0.5314 | 0.5602 [0.5440, 0.5749] | 0.9318 |
| unihan | 9,144 | 13 | 0.5951 | 0.5341 | 0.5629 [0.5469, 0.5777] | 0.9424 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.9318 [0.9151, 0.9476] | – | – |
| Hangul syllables (precomposed) | 2,908 | 0.5034 [0.4570, 0.5423] | – | – |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.5602 | 0.5314 | 0.5666 |
