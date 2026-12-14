# Qwen3-VL-8B-Instruct p1 (w4352) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 14,769
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.1642 [0.0722, 0.5978] | 0.4809 | 0.1642 [0.0722, 0.5978] |
| bag_recall | 0.4934 [0.4057, 0.5459] | 0.4940 | 0.4934 [0.4057, 0.5459] |
| bag_f1 | 0.2464 [0.1229, 0.5660] | 0.4611 | 0.2464 [0.1229, 0.5660] |
| cer_seq | 2.6649 [0.5400, 5.7396] | 2.6012 | 2.6649 [0.5400, 5.7396] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.1642 | 0.4934 | 0.2464 [0.1229, 0.5660] | 0.8466 |
| unihan | 9,144 | 12 | 0.1650 | 0.4958 | 0.2476 [0.1235, 0.5692] | 0.8563 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.8466 [0.6740, 0.9401] | – | – |
| Hangul syllables (precomposed) | 2,908 | 0.4752 [0.4015, 0.5270] | – | – |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | – | – |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2464 | 0.4934 | 2.6649 |
