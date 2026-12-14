# PaddleOCR-VL 1.5 (w1120) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 87,257
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.0184 [0.0142, 0.0256] | 0.1057 | 0.0324 [0.0240, 0.1436] |
| bag_recall | 0.1375 [0.1188, 0.1555] | 0.1380 | 0.1504 [0.1358, 0.1646] |
| bag_f1 | 0.0324 [0.0256, 0.0433] | 0.0708 | 0.0500 [0.0394, 0.0931] |
| cer_seq | 7.5556 [5.3747, 9.8595] | 7.4971 | 8.0328 [6.1154, 10.1248] |
| char_coverage | 0.8275 [0.7765, 0.8749] | 0.8295 | 0.8360 [0.7910, 0.8760] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.0184 | 0.1375 | 0.0324 [0.0256, 0.0433] | 0.4983 |
| unihan | 9,144 | 41 | 0.0188 | 0.1410 | 0.0332 [0.0263, 0.0444] | 0.5121 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.4983 [0.4307, 0.5639] | – | 0.6792 |
| Hangul syllables (precomposed) | 6,794 | 0.0172 [0.0082, 0.0281] | – | 0.8837 |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | – | 0.8594 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.0236 | 0.1213 | 9.2486 |
| 002 | 3 | 0.0469 | 0.1640 | 6.3502 |
| 003 | 3 | 0.0063 | 0.0304 | 8.8404 |
| 004 | 1 | 0.0212 | 0.1977 | 17.6008 |
| 005 | 3 | 0.0750 | 0.1847 | 3.8446 |
| 006 | 3 | 0.1270 | 0.2042 | 2.3121 |
