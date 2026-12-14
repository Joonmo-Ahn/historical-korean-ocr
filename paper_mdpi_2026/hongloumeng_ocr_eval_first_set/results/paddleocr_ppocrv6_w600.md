# PaddleOCR ppocrv6 (w600) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 2,609
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.3147 [0.2958, 0.3359] | 0.3162 | 0.3147 [0.2958, 0.3359] |
| bag_recall | 0.1670 [0.1609, 0.1732] | 0.1670 | 0.1670 [0.1609, 0.1732] |
| bag_f1 | 0.2182 [0.2090, 0.2275] | 0.2184 | 0.2182 [0.2090, 0.2275] |
| cer_seq | 0.9731 [0.9702, 0.9762] | 0.9732 | 0.9731 [0.9702, 0.9762] |
| char_coverage | 0.9998 [0.9994, 1.0000] | 0.9998 | 0.9998 [0.9994, 1.0000] |
| vocab_coverage | 0.2498 [0.2444, 0.2550] | 0.2498 | 0.2498 [0.2444, 0.2550] |
| bag_recall_invocab | 0.6686 [0.6486, 0.6895] | 0.6688 | 0.6686 [0.6486, 0.6895] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.3147 | 0.1670 | 0.2182 [0.2090, 0.2275] | 0.6664 |
| unihan | 9,144 | 57 | 0.3365 | 0.1786 | 0.2334 [0.2229, 0.2446] | 0.7127 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.6664 [0.6462, 0.6872] | 0.9968 | 1.0000 |
| Hangul syllables (precomposed) | 2,908 | 0.0000 [0.0000, 0.0000] | 0.0000 | 1.0000 |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9987 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2182 | 0.1670 | 0.9731 |
