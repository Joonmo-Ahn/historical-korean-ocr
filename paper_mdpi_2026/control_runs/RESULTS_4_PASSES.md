# Control run for the equalization of the Hangul classes, four passes

Both recognizers were trained anew from random initialization for 425,000 steps of 64 crops (four passes over the deployed list of 6,800,000 files); a checkpoint was written after every 106,250 steps. 'With copies' is the deployed training list, 'without copies' the same list in which every crop occurs once. All values with the input normalized as in training. The deployed recognizer was trained for 36 epochs; these runs are compared with each other, not with it.

- Training log, as_deployed: step 425,000, 11.29 h, accuracy on the training batches of the last logged interval 0.9819.
- Training log, no_copies: step 425,000, 11.30 h, accuracy on the training batches of the last logged interval 0.9772.

How to read: one row per pass and test set; 'with / without' are the two recognizers. The last table is the paired difference on the Chinese reference characters of the Honglou Meng pages (without minus with).

| Pass (steps) | Test material | Characters | Accuracy, with copies | Accuracy, without copies | Mean over classes, with copies | Mean over classes, without copies |
|---|---|---|---|---|---|---|
| 1 (106,250) | Hangul syllables (printed documents, official Validation part) | 116,045 | 0.9997 | 0.9997 | 0.9999 | 0.9993 |
| 1 (106,250) | Digits, Latin letters and symbols in the same documents | 25,579 | 0.9519 | 0.9520 | 0.8562 | 0.8559 |
| 1 (106,250) | Chinese characters (regular-script pages not used for training) | 70,932 | 0.9602 | 0.9636 | 0.8317 | 0.8583 |
| 2 (212,500) | Hangul syllables (printed documents, official Validation part) | 116,045 | 0.9997 | 0.9997 | 0.9988 | 0.9988 |
| 2 (212,500) | Digits, Latin letters and symbols in the same documents | 25,579 | 0.9536 | 0.9521 | 0.8570 | 0.8561 |
| 2 (212,500) | Chinese characters (regular-script pages not used for training) | 70,932 | 0.9677 | 0.9675 | 0.8610 | 0.8817 |
| 3 (318,750) | Hangul syllables (printed documents, official Validation part) | 116,045 | 0.9997 | 0.9996 | 0.9991 | 0.9997 |
| 3 (318,750) | Digits, Latin letters and symbols in the same documents | 25,579 | 0.9533 | 0.9536 | 0.8568 | 0.8570 |
| 3 (318,750) | Chinese characters (regular-script pages not used for training) | 70,932 | 0.9690 | 0.9712 | 0.8714 | 0.8923 |
| 4 (425,000) | Hangul syllables (printed documents, official Validation part) | 116,045 | 0.9996 | 0.9998 | 0.9999 | 1.0000 |
| 4 (425,000) | Digits, Latin letters and symbols in the same documents | 25,579 | 0.9460 | 0.9532 | 0.8492 | 0.8569 |
| 4 (425,000) | Chinese characters (regular-script pages not used for training) | 70,932 | 0.9703 | 0.9712 | 0.8770 | 0.8920 |

| Pass (steps) | Chinese characters of the regular-script pages, training files of the class | Classes | Characters | Accuracy, with copies | Accuracy, without copies |
|---|---|---|---|---|---|
| 1 (106,250) | 1-9 | 260 | 294 | 0.1020 | 0.2313 |
| 1 (106,250) | 10-99 | 1,445 | 2,414 | 0.7726 | 0.8289 |
| 1 (106,250) | 100-999 | 1,961 | 14,226 | 0.9430 | 0.9460 |
| 1 (106,250) | >= 1000 | 664 | 53,998 | 0.9778 | 0.9783 |
| 2 (212,500) | 1-9 | 260 | 294 | 0.1156 | 0.2891 |
| 2 (212,500) | 10-99 | 1,445 | 2,414 | 0.8463 | 0.8683 |
| 2 (212,500) | 100-999 | 1,961 | 14,226 | 0.9528 | 0.9538 |
| 2 (212,500) | >= 1000 | 664 | 53,998 | 0.9818 | 0.9792 |
| 3 (318,750) | 1-9 | 260 | 294 | 0.1565 | 0.2857 |
| 3 (318,750) | 10-99 | 1,445 | 2,414 | 0.8604 | 0.8857 |
| 3 (318,750) | 100-999 | 1,961 | 14,226 | 0.9570 | 0.9582 |
| 3 (318,750) | >= 1000 | 664 | 53,998 | 0.9815 | 0.9821 |
| 4 (425,000) | 1-9 | 260 | 294 | 0.1701 | 0.3197 |
| 4 (425,000) | 10-99 | 1,445 | 2,414 | 0.8695 | 0.8857 |
| 4 (425,000) | 100-999 | 1,961 | 14,226 | 0.9563 | 0.9572 |
| 4 (425,000) | >= 1000 | 664 | 53,998 | 0.9828 | 0.9822 |

| Pass (steps) | Chinese reference characters of the Honglou Meng pages | Accuracy, with copies | Accuracy, without copies | Difference [95% interval, pages resampled 10,000 times] | Hangul of these pages read by this recognizer, with copies | without copies |
|---|---|---|---|---|---|---|
| 1 (106,250) | 1,232 | 0.7979 | 0.8198 | +0.0219 [+0.0095, +0.0346] | 0.2029 | 0.2187 |
| 2 (212,500) | 1,232 | 0.8547 | 0.8531 | -0.0016 [-0.0191, +0.0167] | 0.2191 | 0.1572 |
| 3 (318,750) | 1,232 | 0.8588 | 0.8506 | -0.0081 [-0.0155, -0.0016] | 0.2607 | 0.2693 |
| 4 (425,000) | 1,232 | 0.8628 | 0.8596 | -0.0032 [-0.0160, +0.0082] | 0.2435 | 0.2218 |

Sources: the result files of the evaluation of each pass (held-out crops and the reference boxes of the first set); the training scripts are in this folder.
