# Extended reference: 23 annotated pages, and the upper register

Whole pages: result files of `hongloumeng_ocr_eval/results/`. Upper register: result files of `hongloumeng_ocr_eval_upper_register/results/`.

## Deployed pipeline

| Pages | Number of pages | Reference characters | Chinese | Hangul | Archaic Hangul | End-to-end F1 [95% CI] | Precision | Recall | Recall, Chinese | Recall, Hangul | Recall, archaic Hangul | Detection recall, Chinese | CER aligned | CER in sequence |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All annotated pages, whole page | 23 | 11,651 | 2,980 | 6,794 | 1,877 | 0.9061 [0.8993, 0.9121] | 0.9048 | 0.9074 | 0.6953 | 0.9922 | 0.9371 | 0.9376 | 0.1114 | 0.9772 |
| Volume 1, pages 0003-0012 (first annotation), whole page | 10 | 4,915 | 1,232 | 2,908 | 775 | 0.9244 [0.9169, 0.9312] | 0.9279 | 0.9211 | 0.7403 | 0.9935 | 0.9368 | 0.9391 | 0.0869 | 0.9715 |
| Volumes 2-6 (added), whole page | 13 | 6,736 | 1,748 | 3,886 | 1,102 | 0.8928 [0.8822, 0.9015] | 0.8883 | 0.8974 | 0.6636 | 0.9913 | 0.9374 | 0.9365 | 0.1293 | 0.9813 |
| Volumes 1-2 (dark background), whole page | 13 | 6,580 | 1,681 | 3,867 | 1,032 | 0.9317 [0.9253, 0.9375] | 0.9351 | 0.9283 | 0.7829 | 0.9904 | 0.9322 | 0.9459 | 0.0783 | 0.9714 |
| Volumes 3-6 (light background), whole page | 10 | 5,071 | 1,299 | 2,927 | 845 | 0.8733 [0.8595, 0.8837] | 0.8665 | 0.8803 | 0.5820 | 0.9945 | 0.9432 | 0.9269 | 0.1544 | 0.9846 |
| All annotated pages, upper register | 23 | 5,954 | 2,980 | 2,269 | 705 | 0.8165 [0.8033, 0.8288] | 0.8143 | 0.8188 | 0.6953 | 0.9766 | 0.8326 | 0.9376 | 0.2180 | 0.8886 |
| Volumes 1-2 (dark background), upper register | 13 | 3,365 | 1,681 | 1,337 | 347 | 0.8659 [0.8531, 0.8779] | 0.8722 | 0.8597 | 0.7829 | 0.9723 | 0.7983 | 0.9459 | 0.1530 | 0.8669 |
| Volumes 3-6 (light background), upper register | 10 | 2,589 | 1,299 | 932 | 358 | 0.7538 [0.7281, 0.7746] | 0.7423 | 0.7655 | 0.5820 | 0.9828 | 0.8659 | 0.9269 | 0.3024 | 0.9170 |

| Volume | Pages | End-to-end F1, whole page | Recall, Chinese | CER aligned | End-to-end F1, upper register |
|---|---|---|---|---|---|
| 1 | 10 | 0.9244 | 0.7403 | 0.0869 | 0.8488 |
| 2 | 3 | 0.9530 | 0.8998 | 0.0529 | 0.9128 |
| 3 | 3 | 0.9002 | 0.6927 | 0.1176 | 0.8053 |
| 4 | 1 | 0.8913 | 0.6202 | 0.1174 | 0.7836 |
| 5 | 3 | 0.8791 | 0.5884 | 0.1391 | 0.7650 |
| 6 | 3 | 0.8336 | 0.4456 | 0.2218 | 0.6803 |

## Public systems, whole page (setting with the highest recall over all characters among the settings run)

| System | Settings run | Setting | Pages | Recall, all | Recall, Chinese | Recall, Hangul | Recall, archaic Hangul | Precision, Chinese | F1 | CER in sequence |
|---|---|---|---|---|---|---|---|---|---|---|
| Deployed pipeline (ours), scored without boxes | 1 | as deployed | 23 | 0.9081 | 0.6980 | 0.9922 | - | 0.8795 | 0.9068 | 0.9772 |
| PP-OCRv6 (PaddleOCR) | 11 | width 1,120 | 23 | 0.2376 | 0.9289 | 0.0000 | 0.0000 | 0.4346 | 0.3007 | 0.9645 |
| Korean PP-OCRv5 (PaddleOCR) | 12 | width 600 | 23 | 0.2853 | 0.0000 | 0.4893 | 0.0000 | - | 0.3623 | 0.9282 |
| PaddleOCR-VL 1.5 | 4 | width 2,240 | 23 | 0.1578 | 0.5705 | 0.0205 | 0.0000 | 0.0339 | 0.0458 | 6.0542 |
| Qwen3-VL-8B | 23 | prompt 2, width 3,360 | 23 | 0.5297 | 0.9117 | 0.5085 | 0.0000 | 0.6122 | 0.2200 | 3.4099 |

## Public systems, upper register (setting with the highest recall over all characters among the settings run)

| System | Settings run | Setting | Pages | Recall, all | Recall, Chinese | Recall, Hangul | Recall, archaic Hangul | Precision, Chinese | F1 | CER in sequence |
|---|---|---|---|---|---|---|---|---|---|---|
| Deployed pipeline (ours), scored without boxes | 1 | as deployed | 23 | 0.8201 | 0.6980 | 0.9766 | - | 0.8795 | 0.8179 | 0.8886 |
| PP-OCRv6 (PaddleOCR) | 11 | width 1,120 | 23 | 0.4666 | 0.9322 | 0.0000 | 0.0000 | 0.4997 | 0.4798 | 0.9610 |
| Korean PP-OCRv5 (PaddleOCR) | 12 | width 1,120 | 23 | 0.2944 | 0.0000 | 0.7726 | 0.0000 | - | 0.3781 | 0.9291 |
| PaddleOCR-VL 1.5 | 4 | width 1,680 | 23 | 0.4605 | 0.8091 | 0.1459 | 0.0000 | 0.0445 | 0.0723 | 11.4169 |
| Qwen3-VL-8B | 3 | prompt 3, width 3,360 | 23 | 0.7319 | 0.9386 | 0.6880 | 0.0000 | 0.9370 | 0.7387 | 0.2852 |

### Qwen3-VL-8B, all settings on whole pages

| Setting | Recall, all | Recall, Chinese | Recall, Hangul | Precision, Chinese | F1 | CER in sequence |
|---|---|---|---|---|---|---|
| prompt 2, width 3,360 | 0.5297 | 0.9117 | 0.5085 | 0.6122 | 0.2200 | 3.4099 |
| prompt 2, repetition penalty 1.05, width 3,360 | 0.5233 | 0.8943 | 0.5052 | 0.8901 | 0.2375 | 3.0174 |
| prompt 3, repetition penalty 1.05, width 4,352 | 0.5200 | 0.8973 | 0.4981 | 0.5061 | 0.1515 | 5.4943 |
| prompt 3, repetition penalty 1.05, width 3,360 | 0.5186 | 0.9171 | 0.4870 | 0.8737 | 0.3204 | 1.9078 |
| prompt 1, repetition penalty 1.05, width 4,352 | 0.5094 | 0.9107 | 0.4741 | 0.9135 | 0.2830 | 2.3377 |
| prompt 3, width 3,360 | 0.5064 | 0.9174 | 0.4660 | 0.8715 | 0.2212 | 3.2289 |
| prompt 1, repetition penalty 1.05, width 3,360 | 0.5061 | 0.9141 | 0.4670 | 0.6104 | 0.2496 | 2.7537 |
| prompt 1, width 3,360 | 0.4989 | 0.9282 | 0.4485 | 0.2726 | 0.2197 | 3.2523 |
| prompt 2, repetition penalty 1.05, width 4,352 | 0.4960 | 0.8436 | 0.4806 | 0.2234 | 0.1597 | 4.8292 |
| prompt 3, width 4,352 | 0.4852 | 0.8346 | 0.4660 | 0.5553 | 0.1439 | 5.4134 |
| prompt 2, width 4,352 | 0.4750 | 0.8067 | 0.4607 | 0.2123 | 0.1498 | 4.9765 |
| prompt 1, width 4,352 | 0.4667 | 0.8490 | 0.4280 | 0.4102 | 0.1613 | 4.5280 |
| prompt 1, repetition penalty 1.05, width 2,240 | 0.4256 | 0.9185 | 0.3271 | 0.9030 | 0.0888 | 8.3000 |
| prompt 2, width 2,240 | 0.4237 | 0.9215 | 0.3225 | 0.9277 | 0.0777 | 9.5629 |
| prompt 3, width 2,240 | 0.4213 | 0.8872 | 0.3332 | 0.9320 | 0.1050 | 6.7951 |
| prompt 1, width 2,240 | 0.4071 | 0.8987 | 0.3039 | 0.2971 | 0.0891 | 7.8913 |
| prompt 1, repetition penalty 1.05, width 1,680 | 0.3753 | 0.9081 | 0.2454 | 0.2480 | 0.1029 | 6.1831 |
| prompt 1, width 1,680 | 0.3669 | 0.9081 | 0.2309 | 0.2480 | 0.1019 | 6.0812 |
| prompt 3, width 1,680 | 0.3612 | 0.8883 | 0.2298 | 0.3217 | 0.0906 | 6.8742 |
| prompt 2, width 1,680 | 0.3517 | 0.8772 | 0.2184 | 0.1625 | 0.0644 | 9.6722 |
| prompt 2, width 1,120 | 0.3044 | 0.8339 | 0.1563 | 0.0623 | 0.0568 | 9.4970 |
| prompt 3, width 1,120 | 0.2965 | 0.7916 | 0.1613 | 0.0678 | 0.0849 | 5.9532 |
| prompt 1, width 1,120 | 0.2885 | 0.8023 | 0.1428 | 0.0505 | 0.0824 | 5.9886 |

### Qwen3-VL-8B, all settings on the upper register

| Setting | Recall, all | Recall, Chinese | Recall, Hangul | Precision, Chinese | F1 | CER in sequence |
|---|---|---|---|---|---|---|
| prompt 3, width 3,360 | 0.7319 | 0.9386 | 0.6880 | 0.9370 | 0.7387 | 0.2852 |
| prompt 2, width 3,360 | 0.7202 | 0.9366 | 0.6598 | 0.9400 | 0.3271 | 2.7462 |
| prompt 1, repetition penalty 1.05, width 4,352 | 0.7146 | 0.9369 | 0.6448 | 0.3152 | 0.4837 | 1.3151 |
