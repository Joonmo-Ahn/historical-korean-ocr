# Control runs for the synthesis and for the equalization of the class sizes

Generated 2026-12-11 16:07 by `code/control_runs_table.py --eval-dir eval_vol1_10p_r2`. Every value is read from the result files named under each table (paths relative to the revision folder).

## B1. Detector trained without inserted Hangul

How to read: both detectors were trained with the same configuration, initial weights and source pages for one epoch (10,000 iterations of 2 pages); the control run saw the binarized pages without inserted Hangul. 'Alone' is the recall of the Kuk-Hanmun detector by itself (the pass that the pipeline kept), boxes matched to the reference at IoU >= 0.5; 'pipeline' is the complete pipeline with this detector in place of the deployed one.

- Training log of the control run: last logged iteration 10000 of 10000 in epoch 1; iterations whose update was skipped because the loss was not finite: 1 (iteration 9691); AP50 on the 4000 synthetic validation pages after epoch 1: 0.9760.

| Detector (epoch 1) | Boxes | Precision | Recall, all | Recall, Chinese | Recall, Hangul | Recall, archaic Hangul |
|---|---|---|---|---|---|---|
| Deployed run (Hangul inserted); alone, pass kept by the pipeline | 4,396 | 0.9766 | 0.8734 | 0.9464 | 0.8652 | 0.7884 |
| Deployed run (Hangul inserted); alone, page as scanned | 4,396 | 0.9766 | 0.8734 | 0.9464 | 0.8652 | 0.7884 |
| Deployed run (Hangul inserted); alone, binarized copy | 3,320 | 0.9696 | 0.6549 | 0.8661 | 0.6059 | 0.5032 |
| Control run (no Hangul inserted); alone, pass kept by the pipeline | 4,742 | 0.9483 | 0.9150 | 0.9278 | 0.9044 | 0.9342 |
| Control run (no Hangul inserted); alone, page as scanned | 4,467 | 0.9727 | 0.8840 | 0.9464 | 0.8521 | 0.9045 |
| Control run (no Hangul inserted); alone, binarized copy | 4,742 | 0.9483 | 0.9150 | 0.9278 | 0.9044 | 0.9342 |

| Pipeline with the detector (epoch 1) | End-to-end F1 [95% CI] | CER aligned | Detection recall, Chinese | End-to-end recall, Chinese | End-to-end recall, Hangul | End-to-end recall, archaic Hangul |
|---|---|---|---|---|---|---|
| Deployed run (Hangul inserted) | 0.9181 [0.9111, 0.9243] | 0.0948 | 0.9310 | 0.7135 | 0.9935 | 0.9368 |
| Control run (no Hangul inserted) | 0.9153 [0.9079, 0.9226] | 0.1013 | 0.9075 | 0.6948 | 0.9935 | 0.9368 |

- Difference of the end-to-end F1, control run minus deployed run at epoch 1: -0.0028.

Sources: `runs/ablation_train/det_noinsert_r3_train.log`, `runs/eval_vol1_10p_r2/detector_alone.json`, `runs/eval_vol1_10p_r2/abl/detkuk_e01.json`, `runs/eval_vol1_10p_r2/abl/detkuk_noinsert_e01.json`.

## B2. Recognizer trained with and without the copies of the printed-Hangul crops

How to read: both recognizers were trained with the same script, initial weights and seed for 106,250 steps of 64 crops (one pass over the deployed list of 6,800,000 files). 'With copies' is the deployed list; 'without copies' keeps one file of every distinct crop of the printed-Hangul folder. The input is normalized as in training.

| Training list | Files | Hangul: files; classes; files per class (min / median / max) | Chinese: files; classes; files per class | Other (digits, Latin letters, symbols): files; classes; files per class |
|---|---|---|---|---|
| With copies (deployed list) | 6,800,000 | 3,368,398; 2,350; 1,404 / 1,433 / 1,461 | 3,410,561; 10,416; 1 / 16 / 121,390 | 21,041; 14; 1,421 / 1,434 / 1,945 |
| Without copies | 4,248,589 | 829,876; 2,350; 46 / 278 / 680 | 3,410,561; 10,416; 1 / 16 / 121,390 | 8,152; 14; 1 / 679 / 680 |
- Training log, as_deployed: step 106,250, 4.29 h, accuracy on the training batches of the last logged interval 0.9778.
- Training log, no_copies: step 106,250, 4.69 h, accuracy on the training batches of the last logged interval 0.9656.

### after one pass (106,250 steps)

| Test material | Characters | Classes | Accuracy, with copies [95% CI] | Accuracy, without copies [95% CI] | Mean over classes, with copies | Mean over classes, without copies |
|---|---|---|---|---|---|---|
| Hangul syllables (printed documents, official Validation part) (characters of the class list) | 116,045 | 1,686 | 0.9993 [0.9991, 0.9994] | 0.9994 [0.9992, 0.9996] | 0.9993 | 0.9972 |
| Digits, Latin letters and symbols in the same documents (characters of the class list) | 25,579 | 14 | 0.9534 [0.9487, 0.9579] | 0.9411 [0.9360, 0.9459] | 0.8568 | 0.8449 |
| Chinese characters (regular-script pages not used for training) (characters of the class list) | 70,932 | 4,330 | 0.9602 [0.9580, 0.9626] | 0.9630 [0.9609, 0.9653] | 0.8279 | 0.8565 |

| Chinese characters of the regular-script pages, by training files of the class | Classes | Characters | Accuracy, with copies | Accuracy, without copies |
|---|---|---|---|---|
| 1-9 | 260 | 294 | 0.0918 | 0.2177 |
| 10-99 | 1,445 | 2,414 | 0.7643 | 0.8277 |
| 100-999 | 1,961 | 14,226 | 0.9415 | 0.9457 |
| >= 1000 | 664 | 53,998 | 0.9786 | 0.9777 |

| Reference boxes of the Honglou Meng pages (crops from the page as scanned) | Characters | Kuk-Hanmun recognizer, with copies | Kuk-Hanmun recognizer, without copies | Both recognizers as routed in the pipeline, with copies | as routed, without copies |
|---|---|---|---|---|---|
| Chinese | 1,232 | 0.7979 | 0.8174 | 0.7979 | 0.8174 |
| Hangul | 2,908 | 0.2029 | 0.2166 | 0.9935 | 0.9935 |
| archaic Hangul | 775 | 0.0000 | 0.0000 | 0.9355 | 0.9355 |
| all | 4,915 | 0.3200 | 0.3331 | 0.9353 | 0.9402 |

- Chinese characters of the reference boxes, paired on the same 1,232 characters: with copies 0.7979, without copies 0.8174, difference +0.0195 (95% interval [-0.0025, +0.0403], 10 pages resampled 10,000 times); read correctly by both 922, only with copies 61, only without copies 85; without copies is higher on 7 of 10 pages.

Sources: `runs/ablation_train/rec_eval/recog_heldout.json`, `runs/ablation_train/rec_eval_gt/recog_gt_boxes_*.json` and `recog_gt_boxes_rows_*.jsonl`.

### after half a pass (53,125 steps)

| Test material | Characters | Classes | Accuracy, with copies [95% CI] | Accuracy, without copies [95% CI] | Mean over classes, with copies | Mean over classes, without copies |
|---|---|---|---|---|---|---|
| Hangul syllables (printed documents, official Validation part) (characters of the class list) | 116,045 | 1,686 | 0.9989 [0.9986, 0.9991] | 0.9916 [0.9906, 0.9925] | 0.9983 | 0.9968 |
| Digits, Latin letters and symbols in the same documents (characters of the class list) | 25,579 | 14 | 0.9533 [0.9486, 0.9578] | 0.9400 [0.9349, 0.9451] | 0.8568 | 0.8461 |
| Chinese characters (regular-script pages not used for training) (characters of the class list) | 70,932 | 4,330 | 0.9479 [0.9450, 0.9510] | 0.9548 [0.9523, 0.9574] | 0.7672 | 0.8119 |

| Chinese characters of the regular-script pages, by training files of the class | Classes | Characters | Accuracy, with copies | Accuracy, without copies |
|---|---|---|---|---|
| 1-9 | 260 | 294 | 0.0136 | 0.0986 |
| 10-99 | 1,445 | 2,414 | 0.6649 | 0.7543 |
| 100-999 | 1,961 | 14,226 | 0.9185 | 0.9310 |
| >= 1000 | 664 | 53,998 | 0.9733 | 0.9747 |

| Reference boxes of the Honglou Meng pages (crops from the page as scanned) | Characters | Kuk-Hanmun recognizer, with copies | Kuk-Hanmun recognizer, without copies | Both recognizers as routed in the pipeline, with copies | as routed, without copies |
|---|---|---|---|---|---|
| Chinese | 1,232 | 0.7500 | 0.7662 | 0.7500 | 0.7662 |
| Hangul | 2,908 | 0.1657 | 0.1867 | 0.9935 | 0.9935 |
| archaic Hangul | 775 | 0.0000 | 0.0000 | 0.9355 | 0.9355 |
| all | 4,915 | 0.2861 | 0.3025 | 0.9233 | 0.9274 |

- Chinese characters of the reference boxes, paired on the same 1,232 characters: with copies 0.7500, without copies 0.7662, difference +0.0162 (95% interval [-0.0097, +0.0452], 10 pages resampled 10,000 times); read correctly by both 840, only with copies 84, only without copies 104; without copies is higher on 5 of 10 pages.

Sources: `runs/ablation_train/rec_eval_half/recog_heldout.json`, `runs/ablation_train/rec_eval_gt_half/recog_gt_boxes_*.json` and `recog_gt_boxes_rows_*.jsonl`.

Sources of the list sizes and the training logs: `runs/ablation_train/rec_as_deployed/lists_summary.json`, `runs/ablation_train/rec_*/train_log.jsonl`.
