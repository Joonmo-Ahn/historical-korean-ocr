# Preparation of the character crop for both recognizers (ImageTransform, phase 'test').
# Origin: functions/dataset.py of the code folder of the service (copy of 2025-02-19; identical to dataset.py stored next to the checkpoints of the old Hangul recognizer)
# Changes with respect to the origin: none.
#
import torch
from torch.utils.data.dataloader import DataLoader
import albumentations as A
from albumentations.pytorch import ToTensorV2
import cv2
import mmcv
import os



class ImageTransform:
    def __init__(self, cfg):            
        if cfg.mean != None:
            Normalize = A.Normalize(mean = cfg.mean, std = cfg.std)
        else:
            Normalize = A.Normalize()
            
        train = A.Compose([A.ToGray(p = 0.5),
                           A.Resize(height = 128, width = 128),
                           # A.Rotate(limit=(-15, 15), border_mode=cv2.BORDER_CONSTANT, value=(255,255,255), p = 0.8),
                           # A.RandomBrightnessContrast(brightness_limit=(0.2), contrast_limit=(-0.3), p=1),
                           A.GaussNoise(var_limit=(10.0, 50.0), p = 0.5),
                           A.ShiftScaleRotate(shift_limit = (-0.05, 0.05),
                                              scale_limit = (-0.2, 0.02),
                                              rotate_limit = (-15, 15),
                                              border_mode = cv2.BORDER_CONSTANT, value=(255, 255, 255),
                                              p = 0.8),
                           A.HueSaturationValue(hue_shift_limit=30, sat_shift_limit=50, p=0.8), # 색조, 채도, 명도 조정
                           Normalize,
                           ToTensorV2()])
        valid = A.Compose([A.Resize(height = cfg.resize[0], width = cfg.resize[1]), Normalize, ToTensorV2()])
    
        if cfg.nChannels == 1:
            test = A.Compose([A.ToGray(p = 1),
                              A.Resize(height = cfg.resize[0], width = cfg.resize[1]),
                              Normalize,
                              ToTensorV2()])
        elif cfg.nChannels == 3:
            test = A.Compose([A.Resize(height = cfg.resize[0], width = cfg.resize[1]),
                              Normalize,
                              ToTensorV2()])
        self.data_transform = {'train': train, 'valid': valid, 'test': test}
    
    def __call__(self, input_image, phase):
        return self.data_transform[phase](image = input_image)['image']
    
    
    
class Dataset(torch.nn.Module):
    def __init__(self, cfg, img_paths, transform, phase):
        super().__init__()
        if isinstance(img_paths, str):
            img_paths = [img_paths]                                                                                                                                                             
        elif isinstance(img_paths, list):
            img_paths = img_paths
        else:
            print(f'Should input the correct type of img_paths')
        self.img_paths = img_paths
        self.phase = phase
        self.nSamples = len(img_paths)
        self.transform = transform(cfg)
        self.classes = cfg.classes
        
    def __len__(self):
        return self.nSamples
    
    def __getitem__(self, index):
        img_path = self.img_paths[index]
        label = int(os.path.basename(img_path).split('_')[0])
        img_ = cv2.imread(img_path)
        img = self.transform(img_, self.phase)
        return {'img': img, 'label': label}
    
        
        
def dataloader(cfg):
    train_name_path, valid_name_path = cfg.train_name_path, cfg.valid_name_path
    train_paths = mmcv.list_from_file(train_name_path)
    valid_paths = mmcv.list_from_file(valid_name_path)
    
    if cfg.use_partial_data == True:
        train_img_paths = train_paths[: cfg.n_train]
        valid_img_paths = valid_paths[: cfg.n_valid]
        print(f'Use partial data : {len(train_img_paths):,}, {len(valid_img_paths):,}')
    else:
        train_img_paths = train_paths
        valid_img_paths = valid_paths
        print(f'Use all data : {len(train_img_paths):,}, {len(valid_img_paths):,}')
    
    train_dataset = Dataset(cfg, train_img_paths, ImageTransform, phase = 'train')
    valid_dataset = Dataset(cfg, valid_img_paths, ImageTransform, phase = 'valid')
    train_dataloader = DataLoader(train_dataset, batch_size = cfg.train_batch_size, num_workers = cfg.num_workers, shuffle = True)
    valid_dataloader = DataLoader(valid_dataset, batch_size = cfg.valid_batch_size, num_workers = cfg.num_workers, shuffle = False)
    print(f'train dataloader : {len(train_dataloader):,} | valid dataloader : {len(valid_dataloader):,}')
    
    return train_dataloader, valid_dataloader



def train_valid_test_split(total_paths, train_rate, valid_rate):
    train = []
    valid = []
    test = []
    total_size = len(total_paths)
    train_size = int(np.round(total_size * train_rate))
    train_index = np.random.choice(int(len(total_paths)), train_size, replace = False)
    
    valid_test_index = list(set(np.arange(int(total_size))) - set(train_index))
    valid_test_size = len(valid_test_index)
    
    valid_size = int(np.round(valid_test_size * (valid_rate/(1 - train_rate))))
    valid_index_ = np.random.choice(valid_test_size, valid_size, replace = False)
    valid_index = [valid_test_index[t] for t in valid_index_]
    
    test_index = list(set(valid_test_index) - set(valid_index))
    
    train_dataset = [total_paths[p] for p in tqdm(train_index, total=len(train_index))]
    valid_dataset = [total_paths[p] for p in tqdm(valid_index, total=len(valid_index))]
    test_dataset = [total_paths[p] for p in tqdm(test_index, total=len(test_index))]
    return {'train': train_dataset, 'valid': valid_dataset, 'test': test_dataset}
