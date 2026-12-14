# Paired comparison: Deployed pipeline (ours) (A) vs PaddleOCR-VL 1.5 (w2240) (B)

- pages scored by both: 23
- paired stratified bootstrap of the micro difference, B = 10,000; Wilcoxon signed-rank over pages

| Metric | A | B | A − B [95% CI] | bootstrap p | Wilcoxon p | pages A>B / A<B |
|---|---|---|---|---|---|---|
| bag_f1 | 0.9068 | 0.0458 | +0.8610 [0.8399, 0.8755] | 0.0000 | 0.0000 | 23 / 0 |
| bag_recall | 0.9081 | 0.1578 | +0.7502 [0.7283, 0.7726] | 0.0000 | 0.0000 | 23 / 0 |
| bag_precision | 0.9055 | 0.0268 | +0.8787 [0.8616, 0.8904] | 0.0000 | 0.0000 | 23 / 0 |
| bag_recall:hanja | 0.6980 | 0.5705 | +0.1275 [0.0433, 0.2127] | 0.0032 | 0.1886 | 13 / 9 |
| bag_recall:hangul | 0.9922 | 0.0205 | +0.9717 [0.9649, 0.9782] | 0.0000 | 0.0000 | 23 / 0 |
