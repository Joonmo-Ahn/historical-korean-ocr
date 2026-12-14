# Paired comparison: Deployed pipeline (ours) (A) vs Qwen3-VL-8B-Instruct p2 rp1.05 (w4352) (B)

- pages scored by both: 10
- paired stratified bootstrap of the micro difference, B = 10,000; Wilcoxon signed-rank over pages

| Metric | A | B | A − B [95% CI] | bootstrap p | Wilcoxon p | pages A>B / A<B |
|---|---|---|---|---|---|---|
| bag_f1 | 0.9251 | 0.3091 | +0.6160 [0.3651, 0.7509] | 0.0000 | 0.0020 | 10 / 0 |
| bag_recall | 0.9217 | 0.5479 | +0.3738 [0.3462, 0.4067] | 0.0000 | 0.0020 | 10 / 0 |
| bag_precision | 0.9285 | 0.2153 | +0.7132 [0.3751, 0.8211] | 0.0000 | 0.0020 | 10 / 0 |
| bag_recall:hanja | 0.7427 | 0.9294 | -0.1867 [-0.2200, -0.1552] | 0.0000 | 0.0020 | 0 / 10 |
| bag_recall:hangul | 0.9935 | 0.5323 | +0.4611 [0.4185, 0.5108] | 0.0000 | 0.0020 | 10 / 0 |
