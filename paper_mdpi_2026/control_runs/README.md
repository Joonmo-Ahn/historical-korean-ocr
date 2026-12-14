# Control runs (Section 4.5 of the article; Supplementary Tables S12 and S13)

Two training scripts, as they were run for the revision of the article, and the table of their results.

- `train_detector_noinsert.py` — trains the Kuk-Hanmun detector with the deployed configuration on the same source
  pages, binarized, without inserting Hangul (one epoch, 10,000 iterations). An update whose loss is not finite is
  skipped (`--nan-guard`); this happened once.
- `train_recognizer_balance.py` — trains the Kuk-Hanmun recognizer from random initialization on the deployed
  training list (`--arm as_deployed`) or on the same list without the copies that equalize the Hangul classes
  (`--arm no_copies`), for the same number of steps.
- `RESULTS.md` — the measured values, with the files they were read from.

The scripts need the training material (AI-Hub datasets, see the article) under `$OCR_DATA_ROOT`, MMDetection 2.x for
the detector and PyTorch for the recognizer. The training material is not part of this repository: the terms of use
of AI-Hub do not allow us to redistribute it. The scripts are published so that the procedure can be inspected.
