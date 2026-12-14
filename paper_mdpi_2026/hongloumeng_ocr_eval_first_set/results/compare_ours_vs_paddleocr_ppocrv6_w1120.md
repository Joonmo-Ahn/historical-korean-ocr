# Paired comparison: Deployed pipeline (ours) (A) vs PaddleOCR ppocrv6 (w1120) (B)

- pages scored by both: 10
- paired stratified bootstrap of the micro difference, B = 10,000; Wilcoxon signed-rank over pages

| Metric | A | B | A − B [95% CI] | bootstrap p | Wilcoxon p | pages A>B / A<B |
|---|---|---|---|---|---|---|
| bag_f1 | 0.9251 | 0.2903 | +0.6348 [0.6221, 0.6457] | 0.0000 | 0.0020 | 10 / 0 |
| bag_recall | 0.9217 | 0.2299 | +0.6918 [0.6824, 0.7002] | 0.0000 | 0.0020 | 10 / 0 |
| bag_precision | 0.9285 | 0.3937 | +0.5347 [0.5119, 0.5535] | 0.0000 | 0.0020 | 10 / 0 |
| bag_recall:hanja | 0.7427 | 0.9172 | -0.1745 [-0.2091, -0.1462] | 0.0000 | 0.0020 | 0 / 10 |
| bag_precision:hanja | 0.8418 | 0.4239 | +0.4179 [0.3902, 0.4446] | 0.0000 | 0.0020 | 10 / 0 |
| bag_recall:hangul | 0.9935 | 0.0000 | +0.9935 [0.9906, 0.9960] | 0.0000 | 0.0020 | 10 / 0 |
