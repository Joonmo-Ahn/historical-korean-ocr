# Derived from MMDetection 2.x, configs/_base_/schedules/schedule_1x.py (https://github.com/open-mmlab/mmdetection),
# Copyright (c) OpenMMLab, Apache License 2.0 (see THIRD_PARTY_LICENSES.md at the root of the repository).
# Modified for the one-class character detectors of the article; the values are those of the deployed runs.
# optimizer
# optimizer = dict(type='SGD', lr=0.015, momentum=0.9, weight_decay=0.0001)    # lr=0.02
optimizer = dict(type='SGD', lr=0.015, momentum=0.9, weight_decay=0.0001)    # lr=0.02

optimizer_config = dict(grad_clip=dict(max_norm=35, norm_type=2)) #dict(grad_clip=None)  # AdamW 은 momentum
# learning policy
lr_config = dict(
    policy='step',
    warmup='linear',
    warmup_iters=500,
    warmup_ratio=1.0/3, #0.001,
    step=[8, 11])
runner = dict(type='EpochBasedRunner', max_epochs=36) 


"""Default"""
# max_epochs=12
