# Honglou Meng (紅樓夢, K4-6864) — character-level OCR evaluation subset

Annotation, evaluation scripts and system outputs released with the article

> Ahn, J., et al. Development of Multilingual Mixed-Script OCR for Modern Documents in Korea in the 1900s and Its
> Application to Honglou Meng. *Publications* (MDPI), Special Issue "Digital Humanities and Ancient Manuscripts".
> (under review; the full reference is added on publication)

Package `hongloumeng_ocr_eval_first_set_v0.2`, built on 2026-12-14. Repository: https://github.com/Joonmo-Ahn/historical-korean-ocr

## 1. Purpose

The package serves two uses.

1. **Re-scoring.** The scores of Sections 4.3 to 4.5 of the article (evaluation of the pipeline, audit of the
   merge rule, color and grayscale input, comparison with other systems, variants of the pipeline) can be recomputed
   from the stored outputs. No model is needed. Three results of these sections rest on material that is not in
   the package and cannot be recomputed: the measurement on 50 pages with layout annotation (Section 4.4), the
   accuracy by the number of training files of a class (Section 4.5), and the counts over all 301 page images
   (Sections 3.4 and 4.3.1). The values of Sections 4.1 and 4.2 (validation data, and pages that are not in the
   training lists) and the processing times of Section 4.6 need the models and the training data and cannot be
   recomputed from this package either.
2. **Scoring another system.** Any OCR system can be scored on the same pages with the same protocol.

The package holds no page images, no model weights, no training data and no inference code of the deployed
pipeline. The weights of the four deployed models are to be deposited at https://doi.org/10.5281/zenodo.25085438
and the training and inference code added to the repository before the article is published; the training data
come from AI-Hub and may not be redistributed by us. The two algorithms of the article are given as pseudocode in
`doc/ALGORITHMS.md`.

## 2. Contents

| Path | Content |
|---|---|
| `annotation/` | 10 JSON files, one per page: boxes, transcriptions and reading order (Section 4) |
| `system_outputs/` | outputs of 51 runs on the annotated pages: one folder per system and input width, one JSON file per page, and `run_info.json` (Section 6) |
| `system_outputs/variant_<name>/` | outputs of 15 variants of the deployed pipeline, in which one model or the input normalization is replaced (Section 6) |
| `system_outputs/recognition_on_reference_boxes/` | per-character records of the two recognizers on the reference boxes, for color, grayscale and binarized crops (Section 6) |
| `results/` | scores recomputed from the two folders above: one `.md` and one `.json` per run, the paired comparisons (`compare_*`), the merge audit, the detectors before the merge, and the quality report of the annotation |
| `code/evaluate_hongloumeng.py` | the evaluation protocol; sub-commands `qa`, `char`, `text`, `compare`, `selftest` |
| `code/score_recognition_records.py` | counts the records of `system_outputs/recognition_on_reference_boxes/` |
| `code/merge_audit.py`, `code/detector_alone_recall.py` | analysis of the merge rule and of each detector before the merge; they read the `candidates` stored in `system_outputs/ours_deployed/` |
| `code/baselines/` | the scripts that ran the public systems; they need those systems installed and are not needed for re-scoring |
| `code/build_variant_table.py` | builds a variant table from its public source file |
| `resources/` | variant table used by the variant-tolerant scores |
| `doc/ALGORITHMS.md` | Algorithm 1 (synthesis of mixed-script pages) and Algorithm 2 (inference pipeline) as pseudocode |
| `doc/EVALUATION_PROTOCOL.md` | definition of every score |
| `doc/ANNOTATION.md` | how the reference was made and what that implies |
| `REPRODUCE.sh` | the commands that wrote `results/` |
| `SHA256SUMS.txt` | checksum of every file |

## 3. The annotated pages

The manuscript is a Korean translation of Honglou Meng, shelf mark K4-6864, held by the Jangseogak Archives of the
Academy of Korean Studies. The scan set used for the article has 301 page images from six
volumes of the manuscript (volume numbers 001 to 006 in the file names). A *page* in this package is one image of
that set, that is, one side of a folded leaf. A page has two registers. In the
upper register the Chinese original is written in red, and beside each of its columns the pronunciation of the
characters is written in Hangul in black. The lower register holds the Korean translation in black Hangul. All text
is written vertically, in columns that run from right to left.

A page is named `K4-6864_<volume>_…_<image number>`; the three-digit volume number is the stratum used by the
bootstrap.

| Page | Volume | Reference characters | Chinese | Hangul | Archaic Hangul | Other | Ignored records |
|---|---|---|---|---|---|---|---|
| K4-6864_001_紅樓夢_홍루몽(54)_(1)_0003 | 001 | 516 | 128 | 307 | 81 | 0 | 1 |
| K4-6864_001_紅樓夢_홍루몽(54)_(1)_0004 | 001 | 489 | 120 | 296 | 73 | 0 | 1 |
| K4-6864_001_紅樓夢_홍루몽(54)_(1)_0005 | 001 | 517 | 134 | 309 | 74 | 0 | 1 |
| K4-6864_001_紅樓夢_홍루몽(54)_(1)_0006 | 001 | 516 | 136 | 296 | 84 | 0 | 2 |
| K4-6864_001_紅樓夢_홍루몽(54)_(1)_0007 | 001 | 506 | 130 | 291 | 85 | 0 | 1 |
| K4-6864_001_紅樓夢_홍루몽(54)_(1)_0008 | 001 | 455 | 115 | 272 | 68 | 0 | 2 |
| K4-6864_001_紅樓夢_홍루몽(54)_(1)_0009 | 001 | 424 | 107 | 248 | 69 | 0 | 0 |
| K4-6864_001_紅樓夢_홍루몽(54)_(1)_0010 | 001 | 500 | 122 | 300 | 78 | 0 | 1 |
| K4-6864_001_紅樓夢_홍루몽(54)_(1)_0011 | 001 | 498 | 116 | 297 | 85 | 0 | 0 |
| K4-6864_001_紅樓夢_홍루몽(54)_(1)_0012 | 001 | 494 | 124 | 292 | 78 | 0 | 2 |
| **10 pages** | 1 volume | **4,915** | 1,232 | 2,908 | 775 | 0 | 11 |

*Reference characters* are the records that have a transcription. *Ignored* records have a box but no transcription,
or an illegibility mark; they are removed from the reference, and a prediction matched to one of them is not counted
as an error. *Archaic Hangul* is a syllable that needs conjoining jamo in Unicode (it has no precomposed code point).

The page images are not part of this package; the manuscript is held by the Jangseogak Archives of the Academy of Korean Studies (shelf mark K4-6864). The boxes of the annotation are in the pixel coordinates of the original scan; its width and height are in the `info` field of each file.

## 4. Annotation

One JSON file per page, written by the labeling tool:

```
{"info": {"width": W, "height": H},
 "labels": [{"id": "...", "index": "1", "comment": "所", "code": "所",
             "mark": {"x": 6377, "y": 447, "width": 105, "height": 123, "type": "RECT"}, "meta": {...}}, ...]}
```

- `comment` — the transcription of the character (the field read by the evaluation script). If `comment` is
  empty and `code` is not, the script takes the transcription from `code`; the quality report counts these records
  (`text_from_code`).
- `mark` — the box in pixels of the page image: left, top, width, height.
- `index` — the reading order of the character on the page, starting at 1.
- `code` — a field of the labeling tool; apart from the case above, the evaluation script uses it only for the
  quality report.

How the reference was made, and what that implies for the scores, is described in `doc/ANNOTATION.md`.

## 5. Evaluation protocol

The full protocol is in `doc/EVALUATION_PROTOCOL.md` and in the header of `code/evaluate_hongloumeng.py`. In short:

- A character is one extended grapheme cluster after Unicode NFC normalization.
- **Box-matched scores** (systems that output one box per character): predicted and reference boxes are matched one
  to one at IoU ≥ 0.5. Detection counts the matched boxes. End-to-end also requires the same character.
- **Bag-of-characters scores** (all systems, including those that output lines or plain text): on each page the
  multiset of output characters is intersected with the multiset of reference characters. Position and reading
  order are ignored, so this score can only overestimate a system.
- Two character error rates are written to the result files. The **box-aligned character error rate**
  (`cer_aligned`) counts substitutions, deletions and insertions from the box matching and does not depend on the
  reading order. The **character error rate of the serialized output** (`cer_seq`) is the edit distance between
  the output, read in the order in which the system returns it, and the reference text in reading order, divided
  by the number of reference characters; it can exceed 1.
- Scores are given for all characters and by script of the reference character.
- 95 % intervals come from a bootstrap over pages, stratified by volume (10,000 resamples, seed 20261214).

## 6. Systems

| Folder in `system_outputs/` | System | Output | Input widths (pixels) |
|---|---|---|---|
| `ours_deployed` | Deployed pipeline of the article: two character detectors, two character classifiers, merge rule, column ordering (Algorithm 2) | one box and one character per character | as scanned |
| `paddleocr_korean_ppocrv5_w<width>` | PaddleOCR 3.7.0: detection model `PP-OCRv5_server_det`, recognition model `korean_PP-OCRv5_mobile_rec` (11,945 output characters) | text lines with boxes | 0, 480, 600, 720, 840, 960, 1120, 1400, 1680, 2240, 3360, 4480 |
| `paddleocr_ppocrv6_w<width>` | PaddleOCR 3.7.0: detection model `PP-OCRv6_medium_det`, recognition model `PP-OCRv6_medium_rec` (18,708 output characters) | text lines with boxes | 0, 600, 720, 840, 960, 1120, 1400, 1680, 2240, 3360, 4480 |
| `paddleocr_vl15_w<width>` | PaddleOCR-VL, pipeline version v1.5 (PaddleOCR 3.7.0) | text blocks with boxes | 0, 1120, 1680, 2240 |
| `vlm_qwen3vl8bp1_w<width>` | Qwen3-VL-8B-Instruct, prompt `p1` (the prompt is in `run_info.json`); at most 6,000 output tokens, temperature 0 | plain text | 1120, 1680, 2240, 3360, 4352 |
| `vlm_qwen3vl8bp1r105_w<width>` | Qwen3-VL-8B-Instruct, prompt `p1` (the prompt is in `run_info.json`); at most 6,000 output tokens, temperature 0, repetition penalty 1.05 | plain text | 1680, 2240, 3360, 4352 |
| `vlm_qwen3vl8bp2_w<width>` | Qwen3-VL-8B-Instruct, prompt `p2` (the prompt is in `run_info.json`); at most 6,000 output tokens, temperature 0 | plain text | 1120, 1680, 2240, 3360, 4352 |
| `vlm_qwen3vl8bp2r105_w<width>` | Qwen3-VL-8B-Instruct, prompt `p2` (the prompt is in `run_info.json`); at most 6,000 output tokens, temperature 0, repetition penalty 1.05 | plain text | 3360, 4352 |
| `vlm_qwen3vl8bp3_w<width>` | Qwen3-VL-8B-Instruct, prompt `p3` (the prompt is in `run_info.json`); at most 6,000 output tokens, temperature 0 | plain text | 1120, 1680, 2240, 3360, 4352 |
| `vlm_qwen3vl8bp3r105_w<width>` | Qwen3-VL-8B-Instruct, prompt `p3` (the prompt is in `run_info.json`); at most 6,000 output tokens, temperature 0, repetition penalty 1.05 | plain text | 3360, 4352 |

Each folder of `system_outputs/` holds one JSON file per page and a `run_info.json` with the model names, the
software versions, the input width and, for the vision-language models, the prompt and the decoding settings.
*Input width* is the width in pixels to which the page image was reduced before it was given to the system; 0 means
the image as scanned. The other systems were run at several settings (input widths; for the general-purpose
vision-language model also several prompts and a repetition penalty) because their result depends strongly on
them. All settings are included, and the article reports, for each system, the setting with the highest
bag-of-characters recall on these pages (Section 8 names them).

### Variants of the deployed pipeline

Each variant is the deployed pipeline with one model replaced by another existing checkpoint, or with another input normalization; no model was trained for them. They were run on the same pages and are scored like the deployed pipeline (box-matched scores, IoU ≥ 0.5).

| Folder in `system_outputs/` | What differs from the deployed pipeline | Detection recall | End-to-end F1 [95 % interval] | Box-aligned character error rate | Chinese: detection recall | Chinese: end-to-end recall | Hangul: end-to-end recall | Archaic Hangul: end-to-end recall |
|---|---|---|---|---|---|---|---|---|
| `ours_deployed` | nothing (the deployed pipeline) | 0.9847 | 0.9244 [0.9169, 0.9312] | 0.0869 | 0.9391 | 0.7403 | 0.9935 | 0.9368 |
| `variant_norm_train` | Kuk-Hanmun recognizer input normalized as in training (mean 0.5, std 0.5) | 0.9847 | 0.9273 [0.9202, 0.9337] | 0.0840 | 0.9391 | 0.7516 | 0.9935 | 0.9368 |
| `variant_detkuk_e08` | Kuk-Hanmun detector, epoch 8 (best on validation) instead of 36 | 0.9347 | 0.9034 [0.8925, 0.9130] | 0.1304 | 0.7394 | 0.5666 | 0.9935 | 0.9368 |
| `variant_detkuk_e02` | Kuk-Hanmun detector, epoch 2 (20,000 iterations) | 0.9809 | 0.9189 [0.9118, 0.9256] | 0.0944 | 0.9237 | 0.7119 | 0.9935 | 0.9368 |
| `variant_detkuk_e01` | Kuk-Hanmun detector, epoch 1 (10,000 iterations) | 0.9827 | 0.9181 [0.9111, 0.9243] | 0.0948 | 0.9310 | 0.7135 | 0.9935 | 0.9368 |
| `variant_detkuk_lr625_e20` | Kuk-Hanmun detector trained with learning rate 0.000625, 20,000 synthetic pages, epoch 20 | 0.9847 | 0.9201 [0.9138, 0.9255] | 0.0914 | 0.9391 | 0.7232 | 0.9935 | 0.9368 |
| `variant_detkuk_lr625_e01` | same run, epoch 1 (10,000 iterations) | 0.9731 | 0.9145 [0.9053, 0.9230] | 0.1036 | 0.8929 | 0.6843 | 0.9935 | 0.9368 |
| `variant_detkuk_1000p_e17` | Kuk-Hanmun detector trained on 1,000 synthetic pages, learning rate 0.000625, epoch 17 (8,500 iterations) | 0.9198 | 0.8947 [0.8887, 0.9007] | 0.1463 | 0.6802 | 0.5089 | 0.9935 | 0.9368 |
| `variant_detkuk_color_e01` | Kuk-Hanmun detector trained on non-binarized synthetic pages, epoch 1 (18,000 iterations; the run diverged afterwards) | 0.9554 | 0.9041 [0.8980, 0.9103] | 0.1213 | 0.8222 | 0.6096 | 0.9935 | 0.9368 |
| `variant_detkuk_haser2023` | Detector trained in 2023 on regular-script pages without inserted Hangul (12,641-class head, used class-agnostically) in the Kuk-Hanmun slot | 0.8966 | 0.8814 [0.8753, 0.8874] | 0.1731 | 0.5877 | 0.4286 | 0.9935 | 0.9368 |
| `variant_detkuk_noinsert_e01` | Control run of the synthesis ablation in the Kuk-Hanmun slot: deployed configuration and the same source pages, no Hangul inserted, epoch 1 (10,000 iterations; compare with the deployed run at epoch 1) | 0.9768 | 0.9153 [0.9079, 0.9226] | 0.1013 | 0.9075 | 0.6948 | 0.9935 | 0.9368 |
| `variant_detold_e08` | Old Hangul detector, epoch 8 (best on validation) instead of 15 | 0.9864 | 0.9170 [0.9113, 0.9221] | 0.0928 | 0.9489 | 0.7443 | 0.9818 | 0.9277 |
| `variant_detold_e58` | Old Hangul detector, epoch 58 (final) instead of 15 | 0.9782 | 0.9072 [0.8963, 0.9166] | 0.1123 | 0.9156 | 0.6924 | 0.9887 | 0.9316 |
| `variant_reckuk_e24` | Kuk-Hanmun recognizer, epoch 24 (best on validation) instead of 36 | 0.9847 | 0.9257 [0.9180, 0.9326] | 0.0857 | 0.9391 | 0.7451 | 0.9935 | 0.9368 |
| `variant_recold_e38` | Old Hangul recognizer, epoch 38 (best on validation) instead of 8 | 0.9847 | 0.9034 [0.8946, 0.9121] | 0.1078 | 0.9391 | 0.7403 | 0.9742 | 0.8761 |
| `variant_recold_e100` | Old Hangul recognizer, epoch 100 (final) instead of 8 | 0.9847 | 0.9020 [0.8906, 0.9123] | 0.1093 | 0.9391 | 0.7403 | 0.9694 | 0.8852 |

The recall of every detector before the merge rule, for the deployed pipeline and for the variants that replace a detector, is in `results/detectors_before_merge.md`.

### Recognition on the reference boxes

To separate recognition from detection, every reference box was cropped from the page image as scanned (color), from its grayscale version and from its binarized version, and each crop was read by both recognizers. One record per reference character and input condition is stored; `code/score_recognition_records.py` counts them and its header describes the fields.

| File in `system_outputs/recognition_on_reference_boxes/` | Input normalization of the Kuk-Hanmun recognizer | Result file |
|---|---|---|
| `records_service_normalization.jsonl` | as deployed (the condition of all results of the article) | `results/recognition_on_reference_boxes_service_normalization.md` |
| `records_training_normalization.jsonl` | as in the training of that recognizer | `results/recognition_on_reference_boxes_training_normalization.md` |

## 7. Reproducing the results

Requirements: Python 3.8 or later, numpy and scipy. The files of `results/` were written with Python 3.10.12, numpy 2.2.6 and scipy 1.15.3.
Without scipy the script still runs, but it matches the boxes greedily, which can change the box-matched scores,
and it leaves out the Wilcoxon test. Characters are split with a rule that is part of the script (extended grapheme
clusters for Chinese characters, Hangul syllables and sequences of conjoining jamo), so that the scores do not
depend on other modules. For scripts that do not occur in the manuscript, the rule can differ from a full
implementation of Unicode Standard Annex #29; in this package this concerns one string in an Indic script in the
output of one vision-language model.

```
python3 code/evaluate_hongloumeng.py selftest      # checks the metric code on hand-computed cases
bash REPRODUCE.sh                                  # rewrites every file of results/
```

`results/` already holds the files written by these commands on 2026-12-14.

To score another system, write one JSON file per page, named like the annotation file, in one of two forms:

```
{"final": [{"text": "所", "box": [x1, y1, x2, y2]}, ...]}     # one box per character  -> sub-command `char`
{"text": "..."}   or   {"regions": [{"text": "...", "box": [x1, y1, x2, y2]}, ...]}   # lines or plain text -> `text`
```

Write a file for every page of `annotation/`. A page without a file in the prediction folder is left out of the
scores, and the script prints a note; for a page on which the system returned nothing, write a file with an empty
output (`{"text": ""}` or `{"final": []}`). Then run, for example,

```
python3 code/evaluate_hongloumeng.py char --gt annotation --pred <your folder> --name <label> \
    --variants unihan=resources/variants_unihan18.tsv --out-md <label>.md --out-json <label>.json
python3 code/evaluate_hongloumeng.py compare --a results/ours_deployed.json --b <label>.json \
    --metrics bag_f1,bag_recall,bag_precision --out-md compare.md --out-json compare.json
```

## 8. Results on these pages

Bag-of-characters scores on the 10 pages (4,915 reference characters), all characters pooled.

| System | Input width | Characters output | Precision | Recall | F1 [95 % interval] | Recall, Chinese | Recall, Hangul | Recall, archaic Hangul |
|---|---|---|---|---|---|---|---|---|
| Deployed pipeline of the article | as scanned | 4,879 | 0.9285 | 0.9217 | 0.9251 [0.9176, 0.9317] | 0.7427 | 0.9935 | 0.9368 |
| PaddleOCR, Korean PP-OCRv5 | 600 | 2,684 | 0.4981 | 0.2720 | 0.3519 [0.3283, 0.3731] | 0.0000 | 0.4598 | 0.0000 |
| PaddleOCR, PP-OCRv6 | 1,120 | 2,870 | 0.3937 | 0.2299 | 0.2903 [0.2812, 0.2987] | 0.9172 | 0.0000 | 0.0000 |
| PaddleOCR-VL 1.5 | 2,240 | 29,954 | 0.0262 | 0.1595 | 0.0450 [0.0261, 0.0934] | 0.6218 | 0.0062 | 0.0000 |
| Qwen3-VL-8B-Instruct (prompt p2, repetition penalty 1.05) | 4,352 | 12,511 | 0.2153 | 0.5479 | 0.3091 [0.1719, 0.5610] | 0.9294 | 0.5323 | 0.0000 |

Box-matched scores of the deployed pipeline (IoU ≥ 0.5): detection precision 0.9920, recall 0.9847, F1 0.9884; end-to-end precision 0.9279, recall 0.9211, F1 0.9244 [0.9169, 0.9312]; box-aligned character error rate 0.0869; character error rate of the output read in the order given by the pipeline 0.9715 (the pipeline does not reproduce the reading order of these pages).

How to read the table. The rows are the systems. A system that was run at several settings is shown at the
setting that gave its highest bag-of-characters recall on these pages; the other settings are in `results/`. *Characters
output* shows how much text a system returned; compare it with the number of reference characters above. Precision,
recall and F1 are the bag-of-characters scores, the only ones defined for every system. The last three columns are
the bag-of-characters recall by script. The box-matched scores of the deployed pipeline, the merge audit and the
paired comparisons are in `results/`.

### Other IoU thresholds of the matching

The box-matched scores of the deployed pipeline with other IoU thresholds (Supplementary Table S11 of the article). Most reference boxes are boxes of the pipeline that the annotators left unchanged (`doc/ANNOTATION.md`), so the small effect of the threshold describes how the reference was made and is not evidence for the accuracy of the boxes.

| IoU threshold of the matching | Matched boxes | Detection F1 | End-to-end F1 | Box-aligned character error rate | Result file |
|---|---|---|---|---|---|
| 0.3 | 4,862 | 0.9929 | 0.9244 | 0.0824 | `results/ours_deployed_iou_0.3.json` |
| 0.5 (article) | 4,840 | 0.9884 | 0.9244 | 0.0869 | `results/ours_deployed.json` |
| 0.7 | 4,810 | 0.9822 | 0.9244 | 0.0930 | `results/ours_deployed_iou_0.7.json` |
| 0.9 | 4,777 | 0.9755 | 0.9222 | 0.1019 | `results/ours_deployed_iou_0.9.json` |

## 9. What is not included

| Item | Reason |
|---|---|
| Page images of the manuscript | not redistributed by us; the manuscript is held by the Jangseogak Archives of the Academy of Korean Studies (shelf mark K4-6864) |
| Model weights of the detectors and recognizers | to be deposited at https://doi.org/10.5281/zenodo.25085438 before the article is published |
| Training data and synthetic pages | the source data sets come from AI-Hub, whose terms of use do not allow redistribution; they are named in the article |
| Training and inference code of the deployed pipeline | not in this package: it is in the folder `code/` at the root of the repository; the procedure is given as Algorithm 2 in `doc/ALGORITHMS.md` |
| Variant table derived from the Dictionary of Chinese Character Variants (Ministry of Education, Taiwan) | not redistributed here; `code/build_variant_table.py` rebuilds it from the public source file named in that script. The variant-tolerant recall that the article gives for this second table (Section 4.3.2) cannot be recomputed without it. |

## 10. Limitations of this subset

- **Size.** This version holds 10 pages (volume 1: 10) of the 301 page images of the manuscript. They are pages of a single volume. The intervals therefore describe the variation between these pages only, not between volumes.
- **Imaging condition.** 94 of the 301 page images of the manuscript show the book on a dark background and 207 on a light one. Of the 10 pages of this version, 10 are of the first kind and 0 of the second.
- **Origin of the reference.** The reference was made by correcting the output of the pipeline of the article. The scores of that pipeline, and its detection scores in particular, are therefore upper bounds (`doc/ANNOTATION.md`).
- **Settings of the other systems.** The other systems were run at several settings (input width; prompt and repetition penalty for the general-purpose vision-language model), and the setting with the highest bag-of-characters recall is reported. The setting was chosen on these same pages, which favors those systems.
- **Order-free comparison.** The comparison between systems uses the bag-of-characters scores. They do not test whether a system returns the characters in reading order; the character error rate of the serialized output (`cer_seq` in the result files) does. Its lowest value over all runs of this package is 0.567 (`results/vlm_qwen3vl8bp1r105_w4352.json`); no run yields a transcription of these pages in reading order.

## 11. License and permissions

- Scripts in `code/`, annotation, system outputs and result files: MIT license (file `LICENSE` of the repository).
- Page images: not part of this package.
- `resources/variants_unihan18.tsv` is derived from the Unicode Han Database (file `Unihan_Variants.txt`) and is
  distributed under the Unicode license that applies to the Unicode data files. `code/build_variant_table.py`
  rebuilds the table from that file.

## 12. Citation

The full reference of the article is added on publication. Until then, please cite the repository:
https://github.com/Joonmo-Ahn/historical-korean-ocr
