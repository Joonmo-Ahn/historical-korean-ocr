# Paired comparison: Deployed pipeline (ours) (A) vs PaddleOCR korean (w600) (B)

- pages scored by both: 10
- paired stratified bootstrap of the micro difference, B = 10,000; Wilcoxon signed-rank over pages

| Metric | A | B | A − B [95% CI] | bootstrap p | Wilcoxon p | pages A>B / A<B |
|---|---|---|---|---|---|---|
| bag_f1 | 0.9251 | 0.3519 | +0.5732 [0.5519, 0.5974] | 0.0000 | 0.0020 | 10 / 0 |
| bag_recall | 0.9217 | 0.2720 | +0.6496 [0.6231, 0.6783] | 0.0000 | 0.0020 | 10 / 0 |
| bag_precision | 0.9285 | 0.4981 | +0.4303 [0.4104, 0.4477] | 0.0000 | 0.0020 | 10 / 0 |
| bag_recall:hangul | 0.9935 | 0.4598 | +0.5337 [0.4893, 0.5806] | 0.0000 | 0.0020 | 10 / 0 |
| bag_precision:hangul | 0.9525 | 0.5225 | +0.4301 [0.4021, 0.4536] | 0.0000 | 0.0020 | 10 / 0 |
| bag_recall:hanja | 0.7427 | 0.0000 | +0.7427 [0.7101, 0.7723] | 0.0000 | 0.0020 | 10 / 0 |
