# Configuration of the old Hangul recognizer (DenseNet-121; Section 3.3, Table S2).
# Origin: configs_train.py stored next to the checkpoints of the deployed old Hangul recognizer
# Changes with respect to the origin: server paths -> OCR_DATA_ROOT; the folder of cnn.py -> ../models.
#
import os
OCR_DATA_ROOT = os.environ.get("OCR_DATA_ROOT", "data")   # root of the training material and of the checkpoints (not part of this repository)
import torch
import timm
import json
import mmcv
from configs import Config as cfg
import sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'models'))
from cnn import CNN_Model, CNN_Resnet



cfg.device = 1
cfg.nChannels = 3
cfg.mean = None
cfg.std = None
cfg.epochs = 100
resize = 128
cfg.resize = [resize, resize]
cfg.num_workers = 8
cfg.lr = 0.001
cfg.train_batch_size = 128
cfg.valid_batch_size = 512
cfg.train_scheduler_ON = True
cfg.valid_scheduler_ON = False

model_names = ['resnet50', 'hrnet32w', 'densenet121', 'densenet264d', 'efficientnet_b3', 'efficientnet_b4',
                   'efficientnet_b5', 'efficientnetv2_s', 'efficientnetv2_m', 'efficientnetv2_l']
model_name = 'densenet121'
cfg.checkpoint_save_path = f'{OCR_DATA_ROOT}/train/old_hangul/logs/char_recog/old_hangul2022_250204_{model_name}'
cfg.save_root = lambda epoch: f'{cfg.checkpoint_save_path}/{epoch}.pth'

cfg.class_path = OCR_DATA_ROOT + '/data/old_hangul/class_2022.json'
cfg.train_name_path = OCR_DATA_ROOT + '/data/old_hangul/train2022.txt'
cfg.valid_name_path = OCR_DATA_ROOT + '/data/old_hangul/valid2022.txt'
cfg.classes = mmcv.load(cfg.class_path)
cfg.nClasses = len(cfg.classes)

backbone = timm.create_model(model_name)
if model_name.find('resnet') != -1:
    cfg.model = CNN_Resnet(backbone, cfg.nClasses)
else:    
    cfg.model = CNN_Model(backbone, cfg.nClasses)
cfg.loss_fn = torch.nn.CrossEntropyLoss()
cfg.optimizer = torch.optim.AdamW(params = cfg.model.parameters(), lr = cfg.lr)
cfg.train_scheduler = lambda x: torch.optim.lr_scheduler.OneCycleLR(cfg.optimizer,
                                                                    max_lr=cfg.lr,
                                                                    steps_per_epoch=len(x),
                                                                    epochs=cfg.epochs)
cfg.valid_scheduler = torch.optim.lr_scheduler.ReduceLROnPlateau(cfg.optimizer,
                                                                 mode='min', 
                                                                 factor=0.5, 
                                                                 patience=2,
                                                                 threshold_mode='abs', 
                                                                 min_lr=1e-8, 
                                                                 verbose=True)

cfg.use_partial_data = False
cfg.n_train = 128*100
cfg.n_valid = 128*100
