# Qwen3-VL-8B-Instruct p3 (w4352) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 66,915
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.0845 [0.0602, 0.1282] | 0.3218 | 0.0772 [0.0580, 0.2201] |
| bag_recall | 0.4852 [0.4354, 0.5269] | 0.4853 | 0.4820 [0.4423, 0.5186] |
| bag_f1 | 0.1439 [0.1062, 0.2049] | 0.3164 | 0.1297 [0.1019, 0.2415] |
| cer_seq | 5.4134 [3.6544, 7.1955] | 5.4197 | 6.9530 [5.0970, 8.6764] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.0845 | 0.4852 | 0.1439 [0.1062, 0.2049] | 0.8346 |
| unihan | 9,144 | 54 | 0.0853 | 0.4898 | 0.1453 [0.1072, 0.2070] | 0.8527 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.8346 [0.7445, 0.9064] | – | – |
| Hangul syllables (precomposed) | 6,794 | 0.4660 [0.4138, 0.5141] | – | – |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2453 | 0.4962 | 2.7396 |
| 002 | 3 | 0.1167 | 0.4649 | 6.7009 |
| 003 | 3 | 0.1016 | 0.4283 | 7.0782 |
| 004 | 1 | 0.0816 | 0.4873 | 10.4990 |
| 005 | 3 | 0.1173 | 0.4974 | 7.1769 |
| 006 | 3 | 0.1155 | 0.5176 | 7.5237 |
