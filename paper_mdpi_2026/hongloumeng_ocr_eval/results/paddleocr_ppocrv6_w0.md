# PaddleOCR ppocrv6 (w0) — text-level evaluation

- pages: 23 (per volume: 001: 10, 002: 3, 003: 3, 004: 1, 005: 3, 006: 3)
- reference characters: 11,651 (ignored records: 11); predicted characters: 4,556
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.3863 [0.3603, 0.4105] | 0.3792 | 0.3855 [0.3632, 0.4034] |
| bag_recall | 0.1511 [0.1348, 0.1671] | 0.1501 | 0.1586 [0.1423, 0.1744] |
| bag_f1 | 0.2172 [0.1965, 0.2372] | 0.2135 | 0.2242 [0.2042, 0.2422] |
| cer_seq | 0.9579 [0.9528, 0.9628] | 0.9579 | 0.9563 [0.9529, 0.9601] |
| char_coverage | 0.9916 [0.9869, 0.9961] | 0.9914 | 0.9896 [0.9877, 0.9913] |
| vocab_coverage | 0.2547 [0.2515, 0.2578] | 0.2543 | 0.2560 [0.2531, 0.2589] |
| bag_recall_invocab | 0.5932 [0.5298, 0.6565] | 0.5890 | 0.6189 [0.5559, 0.6825] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.3863 | 0.1511 | 0.2172 [0.1965, 0.2372] | 0.5906 |
| unihan | 9,144 | 51 | 0.3975 | 0.1554 | 0.2235 [0.2024, 0.2439] | 0.6077 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 2,980 | 0.5906 [0.5274, 0.6534] | 0.9956 | 0.9876 |
| Hangul syllables (precomposed) | 6,794 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9931 |
| Archaic Hangul (conjoining jamo) | 1,877 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9925 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.1905 | 0.1278 | 0.9595 |
| 002 | 3 | 0.2308 | 0.1646 | 0.9610 |
| 003 | 3 | 0.2612 | 0.1925 | 0.9606 |
| 004 | 1 | 0.2064 | 0.1448 | 0.9491 |
| 005 | 3 | 0.2520 | 0.1821 | 0.9499 |
| 006 | 3 | 0.2041 | 0.1398 | 0.9579 |
