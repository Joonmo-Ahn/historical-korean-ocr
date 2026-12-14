# PaddleOCR ppocrv6 (w3360) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 2,079
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.4045 [0.3607, 0.4476] | 0.4015 | 0.4045 [0.3607, 0.4476] |
| bag_recall | 0.1711 [0.1455, 0.1959] | 0.1715 | 0.1711 [0.1455, 0.1959] |
| bag_f1 | 0.2405 [0.2077, 0.2723] | 0.2398 | 0.2405 [0.2077, 0.2723] |
| cer_seq | 0.9567 [0.9499, 0.9633] | 0.9567 | 0.9567 [0.9499, 0.9633] |
| char_coverage | 0.9939 [0.9852, 1.0000] | 0.9941 | 0.9939 [0.9852, 1.0000] |
| vocab_coverage | 0.2498 [0.2444, 0.2550] | 0.2498 | 0.2498 [0.2444, 0.2550] |
| bag_recall_invocab | 0.6849 [0.5849, 0.7797] | 0.6856 | 0.6849 [0.5849, 0.7797] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.4045 | 0.1711 | 0.2405 [0.2077, 0.2723] | 0.6826 |
| unihan | 9,144 | 17 | 0.4127 | 0.1746 | 0.2454 [0.2135, 0.2756] | 0.6964 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.6826 [0.5834, 0.7769] | 0.9968 | 0.9943 |
| Hangul syllables (precomposed) | 2,908 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9935 |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9948 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2405 | 0.1711 | 0.9567 |
