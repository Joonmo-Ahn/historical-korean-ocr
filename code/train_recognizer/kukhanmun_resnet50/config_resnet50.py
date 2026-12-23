# Configuration of the Kuk-Hanmun recognizer (ResNet-50; Section 3.3, Table S2).
# Origin: config_resnet50.py stored next to the checkpoints of the deployed Kuk-Hanmun recognizer
# Changes with respect to the origin: server paths -> OCR_DATA_ROOT; the folder of the 2024 training code -> a placeholder name.
#
import os
OCR_DATA_ROOT = os.environ.get("OCR_DATA_ROOT", "data")   # root of the training material and of the checkpoints (not part of this repository)
import torch
from torchvision import models
import sys
import pickle
import os

from config import CFG as cfg
sys.path.append('intergrate_v1.0')   # folder of the 2024 training code (config.py, dataset.py, models.py): not preserved, see code/README.md
from dataset import Collator, dataloader
from models import ResnetCNN



cfg.class_paths = OCR_DATA_ROOT + '/data/haser_hangle_combine/total_haser_hangle_printed/combined_haser_hangle_classes.p'
with open(cfg.class_paths, 'rb') as f:
    classes = pickle.load(f)
print(f'Length of class : {len(classes):,}')
classes_list = [v for k, v in classes.items()]

data_root = OCR_DATA_ROOT + '/data/haser_hangle_combine/total_haser_hangle_printed'
cfg.data_root_path = os.path.join(data_root, 'selected_imgpaths_from_classes.p')
cfg.alphabet = classes_list
cfg.classes = classes
cfg.nClasses = len(cfg.classes)
cfg.train_paths = ''
cfg.valid_paths = ''
cfg.test_paths = ''
cfg.use_partial_data = False   # == True 이면 파일의 부분을 안쓰고 전체사용
cfg.n_train = 1000
cfg.n_valid = 1000
cfg.added_n_valid = 100
cfg.save_root = OCR_DATA_ROOT + '/train/chars_OCR/resnet/resnet50_selected_data_from_classes'
cfg.check_save_path = lambda epoch: f'{cfg.save_root}/{epoch}.pth'

if os.path.isdir(cfg.save_root):
    print(f'There is alreay {cfg.save_root}')
else:
    os.makedirs(cfg.save_root)

cfg.save_log_name = ''
cfg.imgH = 128  # 128
cfg.imgW = 128  # 128
cfg.resize = (cfg.imgH, cfg.imgW)
cfg.mean = (0.5, )
cfg.std = (0.5, )
cfg.num_workers = 4

cfg.epochs = 36
cfg.batch_size = 64
cfg.batch_size_valid = 250
cfg.lr = 0.001
cfg.nChannels = 3
cfg.device = 'cuda:0'
cfg.collate_fn = Collator()

cfg.backbone = models.resnet50()
cfg.model = ResnetCNN(cfg)
cfg.loss_fn = torch.nn.CrossEntropyLoss()
cfg.optimizer = torch.optim.AdamW(params = cfg.model.parameters(), lr = cfg.lr)

valid_scheduler = torch.optim.lr_scheduler.ReduceLROnPlateau(cfg.optimizer,
                                                             mode='min', factor=0.5, patience=2,
                                                             threshold_mode='abs', min_lr=1e-8, verbose=True)

def train_scheduler(x):
    return torch.optim.lr_scheduler.OneCycleLR(cfg.optimizer,
                                               max_lr=cfg.lr, 
                                               steps_per_epoch=len(x), 
                                               epochs=cfg.epochs)
     
cfg.train_scheduler = train_scheduler
cfg.valid_scheduler = valid_scheduler

if __name__ == "__main__":
    train_loader, valid_loaderds = dataloader(cfg)
