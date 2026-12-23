# Derived from MMDetection 2.x, configs/hrnet/cascade_rcnn_hrnetv2p_w32_20e_coco.py (https://github.com/open-mmlab/mmdetection),
# Copyright (c) OpenMMLab, Apache License 2.0 (see THIRD_PARTY_LICENSES.md at the root of the repository).
# Modified for the one-class character detectors of the article; the values are those of the deployed runs.
_base_ = './cascade_rcnn_r50_fpn_1x_coco.py'
model = dict(
    backbone=dict(
        _delete_=True,
        type='HRNet',
        extra=dict(
            stage1=dict(
                num_modules=1,
                num_branches=1,
                block='BOTTLENECK',
                num_blocks=(4, ),
                num_channels=(64, )),
            stage2=dict(
                num_modules=1,
                num_branches=2,
                block='BASIC',
                num_blocks=(4, 4),
                num_channels=(32, 64)),
            stage3=dict(
                num_modules=4,
                num_branches=3,
                block='BASIC',
                num_blocks=(4, 4, 4),
                num_channels=(32, 64, 128)),
            stage4=dict(
                num_modules=3,
                num_branches=4,
                block='BASIC',
                num_blocks=(4, 4, 4, 4),
                num_channels=(32, 64, 128, 256)))
        # init_cfg=dict(
        #     type='Pretrained', checkpoint='open-mmlab://msra/hrnetv2_w32')
        ),
    neck=dict(
        # _delete_=True,
        type='HRFPN',
        in_channels=[32, 64, 128, 256],
        out_channels=256))
# learning policy
# lr_config = dict(step=[8, 11])  # default
lr_config = dict(step=[8, 11])

runner = dict(type='EpochBasedRunner', max_epochs=24)
