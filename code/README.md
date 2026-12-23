# Training and inference code of the pipeline

Code of the four deployed models of the article (two character detectors, two character classifiers), of the
synthesis of their training pages, and of the inference pipeline. The files are the ones stored on the training
server next to the checkpoints, or in the code folders from which the service runs. They are released as they are, so
that a reader can compare them with the descriptions of the article.

| Folder | Content | In the article |
|---|---|---|
| `synthesis/` | Synthesis of mixed-script pages; pool of printed-Hangul character crops | Algorithm 1, Sections S1 and S2 of the supplement |
| `train_detector/` | Training scripts and configuration of the two detectors (Cascade R-CNN with HRNetV2p-W32, one class) | Section 3.3, Table S1 |
| `train_recognizer/` | Training code of the two classifiers (ResNet-50, DenseNet-121) | Section 3.3, Table S2 |
| `inference/` | Detection, removal of duplicate boxes, merge, recognition, reading order | Algorithm 2, Section S3 of the supplement |

The weights are not in this repository. They are deposited at https://doi.org/10.5281/zenodo.25085438 under
CC BY-NC 4.0, which is a license different from the MIT license of this code.

## What was changed, and what was not

Changed:

- Paths. The server paths are replaced by the environment variable `OCR_DATA_ROOT` (default `data`), and the lines that
  point to other code folders now point to folders of this repository. Every file names its origin and its changes in
  its first lines.
- Commented-out lines that held server paths (old settings that were not executed) are removed: 11 lines in
  `train_detector/hrnet.py`, 3 lines in `train_detector/train_hrnet.py`.
- From the code of the service, only what inference needs is kept. The web interface, the authentication and the tiled
  inference, which the article does not use, are left out. The bodies of the functions that are kept are unchanged.
- `synthesis/image_synthesis.py`: the stored copy ends in the state of a later run (`binary_activate = False`, output
  folder `images_rmclass`). The training set of the article is the binarized run of the same script, so the two values
  are read from the environment variables `SYNTH_BINARIZE` (default `1`) and `SYNTH_OUT_DIR` (default
  `train/images_binary_ori`).

Not changed: the behavior. In particular, two properties that the article describes are kept as they were deployed.

- Both classifiers were trained with a statement that creates a new one-cycle scheduler at every step
  (`cfg.train_scheduler(train_loader).step()` in `modules.py` and in `modules/trainer.py`). The learning rate therefore
  stays at the initial value of the schedule, 0.001 / 25 = 4 × 10⁻⁵, for the whole run (Table S2).
- At inference both classifiers receive the crop with the mean and standard deviation of ImageNet, although the
  Kuk-Hanmun classifier was trained with mean 0.5 and standard deviation 0.5 (Section 3.4). `inference/run_pipeline.py`
  does the same; the option `--kuk-norm train` exists only to measure the difference.

The comments inside the files are those of the original code and are partly in Korean.

## `synthesis/`

| File | Origin | Content |
|---|---|---|
| `image_synthesis.py` | script of the synthesis code folder | Algorithm 1: grayscale and threshold at 192; half of the character boxes of a regular-script page are vacated (`split_ratio = 0.5`); a printed-Hangul crop is scaled to the height of each vacated box, its width limited to 1.2 times the width of the box (`w_upper_limit = 1.2`), and written at the center of the box. One page gives two synthetic pages (`__haser_1__`, `__hangle_2__`). |
| `image_synthesis_validation_set.py` | one code cell of the notebook `image_synthesis_1.ipynb` | Earlier version of the same procedure. It produced the 40,000 color pages (`__split_1__`, `__split_2__`) from which the 4,000 validation pages of the Kuk-Hanmun detector were drawn: width limit 1.4, no binarization, no symbol classes excluded. |
| `hangul_pool_notebook_cells.py` | code cells of the notebook `image_synthesis_preprocess.ipynb` | Pool of printed-Hangul crops: cutting the characters out of the printed pages, copying the files until every class holds 1,490, addition of six symbol classes, removal of one symbol class. The copies are written without any transformation. The cells are given in the order of the notebook and depend on its state; the file documents the procedure and is not a script to run as it is. |

## `train_detector/`

| File | Origin | Content |
|---|---|---|
| `hrnet.py` | stored next to the checkpoints of the Kuk-Hanmun detector | dataset class (every box is one class), configuration overrides, training call; 36 epochs, 1,000 proposals in training |
| `train_hrnet.py` | stored next to the checkpoints of the old Hangul detector | same script for the old Hangul detector; 60 epochs, 1,500 proposals in training |
| `configs/cascade_rcnn_hrnetv2p_w32_24e/` | configuration folder of both runs; identical to the configuration with which the service loads the detectors | model, data pipeline, schedule. Test settings: five input sizes, score threshold 0.05, NMS with IoU 0.5, at most 3,000 boxes per page |
| `functions/bbox.py` | code folder of the service | label parsers that `train_hrnet.py` imports |

Both scripts start from `default_checkpoints/cascade_rcnn_hrnetv2p_w32.pth`, a Cascade R-CNN with HRNetV2p-W32 trained
on COCO, which is not part of this repository.

## `train_recognizer/`

| File | Origin | Content |
|---|---|---|
| `kukhanmun_resnet50/config_resnet50.py` | stored next to the checkpoints of the Kuk-Hanmun classifier | configuration: ResNet-50 without pretrained weights, input 128 × 128, mean 0.5 and standard deviation 0.5, AdamW, batch 64, 36 epochs |
| `kukhanmun_resnet50/modules.py` | same folder | training and validation loops (`trainerCNN`, `validCNN`) |
| `kukhanmun_resnet50/readme_of_the_training_folder.md` | same folder | number of files of the three lists and the augmentation of the run |
| `oldhangul_densenet121/character_project/configs_train.py` | stored next to the checkpoints of the old Hangul classifier | configuration: DenseNet-121 without pretrained weights, input 128 × 128, AdamW, batch 128 |
| `oldhangul_densenet121/functions/dataset.py` | same folder | augmentation, dataset, data loader |
| `oldhangul_densenet121/modules/trainer.py` | same folder | training and validation loops |
| `oldhangul_densenet121/character_project/train.py`, `character_project/configs.py`, `models/cnn.py` | code folder of the service, copy of 19 February 2025 (the run started on 4 February 2025) | entry script, field list of the configuration, wrapper of the backbone. In that copy `modules/trainer.py` and `functions/dataset.py` are byte-identical to the two files stored next to the checkpoints. |

## `inference/`

| File | Origin | Content |
|---|---|---|
| `run_pipeline.py` | written for the evaluation of the article; follows the function of the service that processes one page, statement by statement | the six steps of Algorithm 2; writes the files of `system_outputs/ours_deployed/` |
| `functions/bbox_detect.py` | code folder of the service | `detect_only_bbox`, `max_prob_bbox_fn` (duplicate boxes of one detector: centers closer than 0.1 of the width and height of a box, the highest score is kept), `remove_bbox_duplicate` (merge: old Hangul boxes have priority) |
| `functions/image_utils.py` | code folder of the service | `img2binary` (Otsu's threshold) |
| `functions/dataset.py` | code folder of the service; identical to the file of the old Hangul classifier | `ImageTransform`: resize to 128 × 128 and normalization, no color conversion (the crop stays in BGR order) |
| `functions/bbox.py` | code folder of the service | `decode_old_hangul` |
| `assign_order_utils.py` | module that the service imports | reading order by columns, tolerance 0.5 of the mean character size |

```bash
cd code/inference
python run_pipeline.py --images <folder or list.txt> --out <folder> --weights <folder with the four checkpoints>
```

`--weights` is the folder with the four files of the deposit
(`old_hangul_detector_hrnetv2p_w32_epoch15.pth`, `kuk_hanmun_detector_hrnetv2p_w32_epoch36.pth`,
`old_hangul_recognizer_densenet121_epoch8.pth`, `kuk_hanmun_recognizer_resnet50_epoch36.pth`).
Environment of the runs of the article: Python 3.8, torch 1.11.0, mmdet 2.28.2, mmcv 1.6.1, albumentations, OpenCV.

## Before running the training and synthesis scripts

- **They delete their output folder before they write.** `synthesis/image_synthesis.py` and
  `synthesis/image_synthesis_validation_set.py` remove the output folders of images and labels (`rm -r`),
  `train_detector/hrnet.py` and `train_detector/train_hrnet.py` remove the work directory, and
  `train_recognizer/oldhangul_densenet121/character_project/train.py` removes the checkpoint folder. This is the
  behavior of the original code and is not changed.
- Several scripts derive the path of a label file by replacing `image` with `label` (and `jpg` with `json`) in the
  whole path. `OCR_DATA_ROOT` must not contain these strings.
- The scripts expect the following layout under `OCR_DATA_ROOT`. The material itself was built from datasets of AI-Hub
  and cannot be redistributed (see the README at the root of the repository).

| Path under `OCR_DATA_ROOT` | Used by |
|---|---|
| `data/hanza_haser/hanza_sum/images_20000`, `labels_20000` | synthesis: regular-script pages and their labels |
| `data/hangle_many_OCR/Training/train_images`, `train_labels` | pool: printed-Hangul pages |
| `data/haser_hangle_combine/hangle_chars_per_class_from_docs/images_1490`, `labels_1490` | synthesis: pool of printed-Hangul crops |
| `data/haser_hangle_combine/total_haser_hangle_printed/train/images_binary_ori`, `train/train_images_binary_ori20000.txt`, `valid/images`, `valid/valid.txt` | Kuk-Hanmun detector |
| `data/experiment/bbox/haser_hangser_choser_old/train_old_hangul.txt`, `valid_old_hangul.txt` | old Hangul detector |
| `data/haser_hangle_combine/total_haser_hangle_printed/combined_haser_hangle_classes.p`, `selected_imgpaths_from_classes.p` | Kuk-Hanmun classifier |
| `data/old_hangul/class_2022.json`, `train2022.txt`, `valid2022.txt` | old Hangul classifier |
| `train/default_checkpoints/cascade_rcnn_hrnetv2p_w32.pth` | both detectors: initial weights |

## Not preserved

The following code no longer exists in the state in which it was used, and it is not reconstructed here.

| What | Consequence |
|---|---|
| Kuk-Hanmun classifier: the code folder of 2024 that `config_resnet50.py` and `modules.py` import (`config.py`, `dataset.py` with the data loader, `models.py`, `utils.py`), the entry script, and the code that split the file list into the training, validation and test lists | `config_resnet50.py` and `modules.py` cannot be run as they are. The augmentation of the run is recorded in `readme_of_the_training_folder.md`. A data loader rewritten from these records is in `paper_mdpi_2026/control_runs/train_recognizer_balance.py`. |
| Old Hangul classifier: the entry script in the state of the run, and the code that wrote `train2022.txt` and `valid2022.txt` | The entry script given here is a copy made two weeks after the start of the run. |
| Pool of printed-Hangul crops: the code that selected 680 files per class | `hangul_pool_notebook_cells.py` starts from the folder that this step wrote. |
| Detectors: the code that drew the 20,000 training pages and the 4,000 validation pages of the Kuk-Hanmun detector and that split the old Hangul pages. The notebooks that remain draw such lists at random without a fixed seed | The lists cannot be drawn again; the lists themselves are derived from AI-Hub material and are not redistributed. |
| The copy of the service code on the deployment server could not be compared byte by byte with the copy used here | `run_pipeline.py` was checked against the stored outputs instead (below). |

## Checks made on this release

- **Constants.** The values in the files agree with the article. Synthesis: share of the characters that is kept 0.5,
  width limit 1.2 (validation pages 1.4), binarization threshold 192 (validation pages: none). Inference: score
  threshold 0.05, NMS IoU 0.5, at most 3,000 boxes, duplicate removal 0.1, tolerance of the reading order 0.5, five
  input sizes, crop resized to 128 × 128 without margin, BGR order.
- **Inference.** `run_pipeline.py` was run from this folder, with the four checkpoints of the deposit, on two of the
  annotated pages (page 0003 of volume 1 and page 0004 of volume 3). Both output files are identical to the files in
  `paper_mdpi_2026/hongloumeng_ocr_eval/system_outputs/ours_deployed/` (511 and 514 characters; boxes, characters,
  scores, order and candidates).
- The training and synthesis scripts were not run again in this layout; only their syntax was checked.
