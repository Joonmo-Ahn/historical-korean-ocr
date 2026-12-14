# Detection recall of each detector taken alone (before the merge rule)

One-to-one matching at IoU >= 0.5. Recall by script divides by the reference characters of that script. 'Kuk-Hanmun detector' = the pass that the pipeline kept (page as scanned or binarized copy).

Reference characters: Chinese 1,232, Hangul 2,908, archaic Hangul 775 (10 pages).

| Run | Detector | Boxes | Precision | Recall, all | Recall, Chinese | Recall, Hangul | Recall, archaic Hangul |
|---|---|---|---|---|---|---|---|
| deployed | Old Hangul detector alone | 3,791 | 0.9892 | 0.7630 | 0.0544 | 1.0000 | 1.0000 |
| deployed | Kuk-Hanmun detector alone | 4,832 | 0.9389 | 0.9231 | 0.9570 | 0.9147 | 0.9006 |
| deployed | Kuk-Hanmun detector, page as scanned | 4,832 | 0.9389 | 0.9231 | 0.9570 | 0.9147 | 0.9006 |
| deployed | Kuk-Hanmun detector, binarized copy | 1,522 | 0.9823 | 0.3042 | 0.3425 | 0.3002 | 0.2581 |
| haser2023 | Old Hangul detector alone | 3,791 | 0.9892 | 0.7630 | 0.0544 | 1.0000 | 1.0000 |
| haser2023 | Kuk-Hanmun detector alone | 3,128 | 0.9357 | 0.5955 | 0.5755 | 0.5932 | 0.6361 |
| haser2023 | Kuk-Hanmun detector, page as scanned | 3,128 | 0.9357 | 0.5955 | 0.5755 | 0.5932 | 0.6361 |
| haser2023 | Kuk-Hanmun detector, binarized copy | 1,032 | 0.8779 | 0.1843 | 0.3231 | 0.1389 | 0.1342 |
| kuk_e01 | Old Hangul detector alone | 3,791 | 0.9892 | 0.7630 | 0.0544 | 1.0000 | 1.0000 |
| kuk_e01 | Kuk-Hanmun detector alone | 4,396 | 0.9766 | 0.8734 | 0.9464 | 0.8652 | 0.7884 |
| kuk_e01 | Kuk-Hanmun detector, page as scanned | 4,396 | 0.9766 | 0.8734 | 0.9464 | 0.8652 | 0.7884 |
| kuk_e01 | Kuk-Hanmun detector, binarized copy | 3,320 | 0.9696 | 0.6549 | 0.8661 | 0.6059 | 0.5032 |
| kuk_noinsert_e01 | Old Hangul detector alone | 3,791 | 0.9892 | 0.7630 | 0.0544 | 1.0000 | 1.0000 |
| kuk_noinsert_e01 | Kuk-Hanmun detector alone | 4,742 | 0.9483 | 0.9150 | 0.9278 | 0.9044 | 0.9342 |
| kuk_noinsert_e01 | Kuk-Hanmun detector, page as scanned | 4,467 | 0.9727 | 0.8840 | 0.9464 | 0.8521 | 0.9045 |
| kuk_noinsert_e01 | Kuk-Hanmun detector, binarized copy | 4,742 | 0.9483 | 0.9150 | 0.9278 | 0.9044 | 0.9342 |
| kuk_e02 | Old Hangul detector alone | 3,791 | 0.9892 | 0.7630 | 0.0544 | 1.0000 | 1.0000 |
| kuk_e02 | Kuk-Hanmun detector alone | 4,545 | 0.9754 | 0.9019 | 0.9416 | 0.8986 | 0.8516 |
| kuk_e02 | Kuk-Hanmun detector, page as scanned | 4,545 | 0.9754 | 0.9019 | 0.9416 | 0.8986 | 0.8516 |
| kuk_e02 | Kuk-Hanmun detector, binarized copy | 2,989 | 0.9729 | 0.5917 | 0.6794 | 0.5870 | 0.4697 |
| kuk_e08 | Old Hangul detector alone | 3,791 | 0.9892 | 0.7630 | 0.0544 | 1.0000 | 1.0000 |
| kuk_e08 | Kuk-Hanmun detector alone | 4,362 | 0.9473 | 0.8407 | 0.7346 | 0.8838 | 0.8477 |
| kuk_e08 | Kuk-Hanmun detector, page as scanned | 4,362 | 0.9473 | 0.8407 | 0.7346 | 0.8838 | 0.8477 |
| kuk_e08 | Kuk-Hanmun detector, binarized copy | 625 | 0.9728 | 0.1237 | 0.0479 | 0.1437 | 0.1690 |
| kuk_1000p_e17 | Old Hangul detector alone | 3,791 | 0.9892 | 0.7630 | 0.0544 | 1.0000 | 1.0000 |
| kuk_1000p_e17 | Kuk-Hanmun detector alone | 3,771 | 0.9690 | 0.7434 | 0.6867 | 0.7761 | 0.7110 |
| kuk_1000p_e17 | Kuk-Hanmun detector, page as scanned | 3,755 | 0.9718 | 0.7424 | 0.6615 | 0.7816 | 0.7239 |
| kuk_1000p_e17 | Kuk-Hanmun detector, binarized copy | 3,647 | 0.9490 | 0.7042 | 0.6542 | 0.7356 | 0.6658 |
| kuk_lr625_e01 | Old Hangul detector alone | 3,791 | 0.9892 | 0.7630 | 0.0544 | 1.0000 | 1.0000 |
| kuk_lr625_e01 | Kuk-Hanmun detector alone | 4,804 | 0.9575 | 0.9359 | 0.9067 | 0.9494 | 0.9316 |
| kuk_lr625_e01 | Kuk-Hanmun detector, page as scanned | 4,771 | 0.9631 | 0.9349 | 0.8782 | 0.9587 | 0.9355 |
| kuk_lr625_e01 | Kuk-Hanmun detector, binarized copy | 4,782 | 0.9521 | 0.9263 | 0.9002 | 0.9384 | 0.9226 |
| kuk_lr625_e20 | Old Hangul detector alone | 3,791 | 0.9892 | 0.7630 | 0.0544 | 1.0000 | 1.0000 |
| kuk_lr625_e20 | Kuk-Hanmun detector alone | 4,915 | 0.9587 | 0.9587 | 0.9545 | 0.9625 | 0.9510 |
| kuk_lr625_e20 | Kuk-Hanmun detector, page as scanned | 4,915 | 0.9587 | 0.9587 | 0.9545 | 0.9625 | 0.9510 |
| kuk_lr625_e20 | Kuk-Hanmun detector, binarized copy | 2,024 | 0.9728 | 0.4006 | 0.4781 | 0.3903 | 0.3161 |
| kuk_color_e01 | Old Hangul detector alone | 3,791 | 0.9892 | 0.7630 | 0.0544 | 1.0000 | 1.0000 |
| kuk_color_e01 | Kuk-Hanmun detector alone | 4,053 | 0.9798 | 0.8079 | 0.8336 | 0.8167 | 0.7342 |
| kuk_color_e01 | Kuk-Hanmun detector, page as scanned | 4,053 | 0.9798 | 0.8079 | 0.8336 | 0.8167 | 0.7342 |
| kuk_color_e01 | Kuk-Hanmun detector, binarized copy | 2,399 | 0.9908 | 0.4836 | 0.7549 | 0.4133 | 0.3161 |
| old_e08 | Old Hangul detector alone | 3,789 | 0.9918 | 0.7646 | 0.0641 | 0.9990 | 0.9987 |
| old_e08 | Kuk-Hanmun detector alone | 4,832 | 0.9389 | 0.9231 | 0.9570 | 0.9147 | 0.9006 |
| old_e08 | Kuk-Hanmun detector, page as scanned | 4,832 | 0.9389 | 0.9231 | 0.9570 | 0.9147 | 0.9006 |
| old_e08 | Kuk-Hanmun detector, binarized copy | 1,522 | 0.9823 | 0.3042 | 0.3425 | 0.3002 | 0.2581 |
| old_e58 | Old Hangul detector alone | 3,880 | 0.9776 | 0.7717 | 0.0917 | 0.9993 | 0.9987 |
| old_e58 | Kuk-Hanmun detector alone | 4,832 | 0.9389 | 0.9231 | 0.9570 | 0.9147 | 0.9006 |
| old_e58 | Kuk-Hanmun detector, page as scanned | 4,832 | 0.9389 | 0.9231 | 0.9570 | 0.9147 | 0.9006 |
| old_e58 | Kuk-Hanmun detector, binarized copy | 1,522 | 0.9823 | 0.3042 | 0.3425 | 0.3002 | 0.2581 |
