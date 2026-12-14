# Paired comparison: Deployed pipeline (ours) (A) vs PaddleOCR-VL 1.5 (w2240) (B)

- pages scored by both: 10
- paired stratified bootstrap of the micro difference, B = 10,000; Wilcoxon signed-rank over pages

| Metric | A | B | A − B [95% CI] | bootstrap p | Wilcoxon p | pages A>B / A<B |
|---|---|---|---|---|---|---|
| bag_f1 | 0.9251 | 0.0450 | +0.8801 [0.8288, 0.9012] | 0.0000 | 0.0020 | 10 / 0 |
| bag_recall | 0.9217 | 0.1595 | +0.7622 [0.7173, 0.8066] | 0.0000 | 0.0020 | 10 / 0 |
| bag_precision | 0.9285 | 0.0262 | +0.9023 [0.8586, 0.9170] | 0.0000 | 0.0020 | 10 / 0 |
| bag_recall:hanja | 0.7427 | 0.6218 | +0.1209 [-0.0559, 0.2942] | 0.1862 | 0.3750 | 5 / 5 |
| bag_recall:hangul | 0.9935 | 0.0062 | +0.9873 [0.9778, 0.9952] | 0.0000 | 0.0020 | 10 / 0 |
