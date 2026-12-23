# Derived from MMDetection 2.x, configs/cascade_rcnn/cascade_rcnn_r50_fpn_1x_coco.py (https://github.com/open-mmlab/mmdetection),
# Copyright (c) OpenMMLab, Apache License 2.0 (see THIRD_PARTY_LICENSES.md at the root of the repository).
# Modified for the one-class character detectors of the article; the values are those of the deployed runs.
_base_ = [
    './cascade_rcnn_r50_fpn.py',
    './coco_detection.py',
    './schedule_1x.py',
    './default_runtime.py'
]
