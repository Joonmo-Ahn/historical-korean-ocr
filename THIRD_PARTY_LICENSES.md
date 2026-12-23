# Third-party material

The MIT license of this repository (file `LICENSE`) covers the files written by the authors. The files below are
derived from other projects and keep the license of their source.

## MMDetection — Apache License 2.0

Copyright (c) OpenMMLab. Source: https://github.com/open-mmlab/mmdetection (version 2.x). The text of the license is in
`LICENSES/Apache-2.0.txt`.

| File in this repository | Derived from | Modification |
|---|---|---|
| `code/train_detector/configs/cascade_rcnn_hrnetv2p_w32_24e/cascade_rcnn_hrnetv2p_w32_20e_coco.py` | `configs/hrnet/cascade_rcnn_hrnetv2p_w32_20e_coco.py` | pretrained initialization commented out, schedule |
| `code/train_detector/configs/cascade_rcnn_hrnetv2p_w32_24e/cascade_rcnn_r50_fpn_1x_coco.py` | `configs/cascade_rcnn/cascade_rcnn_r50_fpn_1x_coco.py` | paths of the base files |
| `code/train_detector/configs/cascade_rcnn_hrnetv2p_w32_24e/cascade_rcnn_r50_fpn.py` | `configs/_base_/models/cascade_rcnn_r50_fpn.py` | one class, anchor scale, numbers of proposals, test settings |
| `code/train_detector/configs/cascade_rcnn_hrnetv2p_w32_24e/coco_detection.py` | `configs/_base_/datasets/coco_detection.py` | dataset type, input sizes, no flipping |
| `code/train_detector/configs/cascade_rcnn_hrnetv2p_w32_24e/default_runtime.py` | `configs/_base_/default_runtime.py` | logging hooks |
| `code/train_detector/configs/cascade_rcnn_hrnetv2p_w32_24e/schedule_1x.py` | `configs/_base_/schedules/schedule_1x.py` | learning rate, warm-up, epochs |
| `code/train_detector/hrnet.py`, `code/train_detector/train_hrnet.py` | the dataset class and the configuration steps follow the tutorial notebook of MMDetection 2.x (`demo/MMDet_Tutorial.ipynb`) | dataset of one-class character boxes, settings of the two runs |
| `paper_mdpi_2026/control_runs/train_detector_noinsert.py` | same configuration and steps as `code/train_detector/hrnet.py` | control run of the article |

The files of MMDetection carry no copyright line of their own; the notice above is added at the top of each
configuration file.

## Unicode Han Database — Unicode License

`paper_mdpi_2026/hongloumeng_ocr_eval/resources/variants_unihan18.tsv` (and its copies in the other evaluation
packages) is derived from the Unicode Han Database. Copyright © Unicode, Inc.; distributed under the Unicode license
(https://www.unicode.org/license.txt).

## Libraries that the code uses and that are not copied here

PyTorch and torchvision (BSD 3-Clause), MMCV (Apache 2.0), MMDetection (Apache 2.0), timm (Apache 2.0),
albumentations (MIT), OpenCV (Apache 2.0), NumPy (BSD 3-Clause). The ResNet-50 and DenseNet-121 classifiers are built
from the model definitions of torchvision and timm; no file of these libraries is included.

The initial weights of the detectors (a Cascade R-CNN with HRNetV2p-W32 trained on COCO) are not part of this
repository.

## Model weights

The weights of the four models are not part of this repository. They are deposited on Zenodo
(https://doi.org/10.5281/zenodo.25085438) under CC BY-NC 4.0.
