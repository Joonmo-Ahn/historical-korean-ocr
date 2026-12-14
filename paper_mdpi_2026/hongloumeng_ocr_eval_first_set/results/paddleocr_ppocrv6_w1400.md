# PaddleOCR ppocrv6 (w1400) — text-level evaluation

- pages: 10 (per volume: 001: 10)
- reference characters: 4,915 (ignored records: 11); predicted characters: 2,651
- 95% intervals: stratified page-level bootstrap, B = 10,000

## Overall

| Metric | Micro [95% CI] | Macro (pages) | Macro (volumes) [95% CI] |
|---|---|---|---|
| bag_precision | 0.4168 [0.3871, 0.4472] | 0.4204 | 0.4168 [0.3871, 0.4472] |
| bag_recall | 0.2248 [0.2097, 0.2384] | 0.2251 | 0.2248 [0.2097, 0.2384] |
| bag_f1 | 0.2921 [0.2731, 0.3092] | 0.2928 | 0.2921 [0.2731, 0.3092] |
| cer_seq | 0.9648 [0.9579, 0.9709] | 0.9647 | 0.9648 [0.9579, 0.9709] |
| char_coverage | 0.9961 [0.9883, 1.0000] | 0.9962 | 0.9961 [0.9883, 1.0000] |
| vocab_coverage | 0.2498 [0.2444, 0.2550] | 0.2498 | 0.2498 [0.2444, 0.2550] |
| bag_recall_invocab | 0.8998 [0.8425, 0.9466] | 0.9009 | 0.8998 [0.8425, 0.9466] |

## Variant-tolerant scores (micro)

A mismatch is counted as correct when the variant table lists the two characters DIRECTLY as variants of each other (no transitive closure). The strict row counts exact matches after NFC only.

| Variant table | Pairs in table | Mismatches accepted | Bag precision | Bag recall | Bag F1 [95% CI] | Chinese-character bag recall |
|---|---|---|---|---|---|---|
| strict | – | 0 | 0.4168 | 0.2248 | 0.2921 [0.2731, 0.3092] | 0.8969 |
| unihan | 9,144 | 19 | 0.4240 | 0.2287 | 0.2971 [0.2796, 0.3126] | 0.9123 |

## By script of the reference character (micro)

| Script | N ref | Bag recall [95% CI] | Vocabulary coverage | Character coverage by regions |
|---|---|---|---|---|
| Chinese characters | 1,232 | 0.8969 [0.8397, 0.9434] | 0.9968 | 1.0000 |
| Hangul syllables (precomposed) | 2,908 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9945 |
| Archaic Hangul (conjoining jamo) | 775 | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.9961 |

## Per volume (micro inside the volume)

| Volume | Pages | bag_f1 | bag_recall | cer_seq |
|---|---|---|---|---|
| 001 | 10 | 0.2921 | 0.2248 | 0.9648 |
