# Paired comparison: Deployed pipeline (ours) (A) vs PaddleOCR korean (w600) (B)

- pages scored by both: 23
- paired stratified bootstrap of the micro difference, B = 10,000; Wilcoxon signed-rank over pages

| Metric | A | B | A − B [95% CI] | bootstrap p | Wilcoxon p | pages A>B / A<B |
|---|---|---|---|---|---|---|
| bag_f1 | 0.9068 | 0.3623 | +0.5445 [0.5310, 0.5587] | 0.0000 | 0.0000 | 23 / 0 |
| bag_recall | 0.9081 | 0.2853 | +0.6228 [0.6080, 0.6385] | 0.0000 | 0.0000 | 23 / 0 |
| bag_precision | 0.9055 | 0.4961 | +0.4094 [0.3937, 0.4246] | 0.0000 | 0.0000 | 23 / 0 |
| bag_recall:hangul | 0.9922 | 0.4893 | +0.5029 [0.4778, 0.5295] | 0.0000 | 0.0000 | 23 / 0 |
| bag_precision:hangul | 0.9139 | 0.5153 | +0.3986 [0.3802, 0.4162] | 0.0000 | 0.0000 | 23 / 0 |
| bag_recall:hanja | 0.6980 | 0.0000 | +0.6980 [0.6795, 0.7159] | 0.0000 | 0.0000 | 23 / 0 |
