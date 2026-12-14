# Detection recall of each detector taken alone (before the merge rule)

One-to-one matching at IoU >= 0.5. Recall by script divides by the reference characters of that script. 'Kuk-Hanmun detector' = the pass that the pipeline kept (page as scanned or binarized copy).

Reference characters: Chinese 2,980, Hangul 6,794, archaic Hangul 1,877 (23 pages).

| Run | Detector | Boxes | Precision | Recall, all | Recall, Chinese | Recall, Hangul | Recall, archaic Hangul |
|---|---|---|---|---|---|---|---|
| deployed | Old Hangul detector alone | 9,317 | 0.9757 | 0.7803 | 0.1409 | 1.0000 | 1.0000 |
| deployed | Kuk-Hanmun detector alone | 11,750 | 0.9409 | 0.9488 | 0.9705 | 0.9429 | 0.9361 |
| deployed | Kuk-Hanmun detector, page as scanned | 11,750 | 0.9409 | 0.9488 | 0.9705 | 0.9429 | 0.9361 |
| deployed | Kuk-Hanmun detector, binarized copy | 4,705 | 0.9804 | 0.3959 | 0.4993 | 0.3586 | 0.3671 |
