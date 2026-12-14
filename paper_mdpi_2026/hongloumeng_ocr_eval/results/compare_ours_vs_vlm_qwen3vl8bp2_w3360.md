# Paired comparison: Deployed pipeline (ours) (A) vs Qwen3-VL-8B-Instruct p2 (w3360) (B)

- pages scored by both: 23
- paired stratified bootstrap of the micro difference, B = 10,000; Wilcoxon signed-rank over pages

| Metric | A | B | A − B [95% CI] | bootstrap p | Wilcoxon p | pages A>B / A<B |
|---|---|---|---|---|---|---|
| bag_f1 | 0.9068 | 0.2200 | +0.6868 [0.5722, 0.7474] | 0.0000 | 0.0000 | 23 / 0 |
| bag_recall | 0.9081 | 0.5297 | +0.3783 [0.3465, 0.4159] | 0.0000 | 0.0000 | 23 / 0 |
| bag_precision | 0.9055 | 0.1388 | +0.7667 [0.6671, 0.8106] | 0.0000 | 0.0000 | 23 / 0 |
| bag_recall:hanja | 0.6980 | 0.9117 | -0.2138 [-0.2466, -0.1714] | 0.0000 | 0.0000 | 2 / 21 |
| bag_recall:hangul | 0.9922 | 0.5085 | +0.4837 [0.4367, 0.5357] | 0.0000 | 0.0000 | 23 / 0 |
