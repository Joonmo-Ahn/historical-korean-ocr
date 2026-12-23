# Derived from MMDetection 2.x, configs/_base_/default_runtime.py (https://github.com/open-mmlab/mmdetection),
# Copyright (c) OpenMMLab, Apache License 2.0 (see THIRD_PARTY_LICENSES.md at the root of the repository).
# Modified for the one-class character detectors of the article; the values are those of the deployed runs.
checkpoint_config = dict(interval=1)
# yapf:disable
log_config = dict(
    interval=50,
    hooks=[
        dict(type='TextLoggerHook'),
        # dict(type='TensorboardLoggerHook')
        dict(type = 'WandbLoggerHook', interval=1000,
             init_kwargs=dict(
                 project='Hanja hangser',
                 entity = 'Cascade rcnn hrnet w32',
                 name = 'Object detectionR'
             ))
    ])
# yapf:enable
custom_hooks = [dict(type='NumClassCheckHook')]

dist_params = dict(backend='nccl')
log_level = 'INFO'
load_from = None
resume_from = None
workflow = [('train', 1)]         # default     workflow = [('train', 1)]

# disable opencv multithreading to avoid system being overloaded
opencv_num_threads = 0
# set multi-process start method as `fork` to speed up the training
mp_start_method = 'fork'

# Default setting for scaling LR automatically
#   - `enable` means enable scaling LR automatically
#       or not by default.
#   - `base_batch_size` = (8 GPUs) x (2 samples per GPU).
auto_scale_lr = dict(enable=True, base_batch_size=2)  # enable=False
