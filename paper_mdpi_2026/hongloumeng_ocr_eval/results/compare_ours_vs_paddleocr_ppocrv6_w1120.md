# Paired comparison: Deployed pipeline (ours) (A) vs PaddleOCR ppocrv6 (w1120) (B)

- pages scored by both: 23
- paired stratified bootstrap of the micro difference, B = 10,000; Wilcoxon signed-rank over pages

| Metric | A | B | A − B [95% CI] | bootstrap p | Wilcoxon p | pages A>B / A<B |
|---|---|---|---|---|---|---|
| bag_f1 | 0.9068 | 0.3007 | +0.6061 [0.5976, 0.6139] | 0.0000 | 0.0000 | 23 / 0 |
| bag_recall | 0.9081 | 0.2376 | +0.6705 [0.6641, 0.6769] | 0.0000 | 0.0000 | 23 / 0 |
| bag_precision | 0.9055 | 0.4096 | +0.4959 [0.4807, 0.5111] | 0.0000 | 0.0000 | 23 / 0 |
| bag_recall:hanja | 0.6980 | 0.9289 | -0.2309 [-0.2518, -0.2118] | 0.0000 | 0.0000 | 1 / 22 |
| bag_precision:hanja | 0.8795 | 0.4346 | +0.4449 [0.4300, 0.4598] | 0.0000 | 0.0000 | 23 / 0 |
| bag_recall:hangul | 0.9922 | 0.0000 | +0.9922 [0.9906, 0.9938] | 0.0000 | 0.0000 | 23 / 0 |
