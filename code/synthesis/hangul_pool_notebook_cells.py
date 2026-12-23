# Pool of printed-Hangul character crops (Section S2 of the supplement): cutting the characters out of the printed pages (cell 38), copying up to 1,490 files per class (cells 42-45), removal of one symbol class (cell 47), addition of six symbol classes (cell 64).
# Origin: image_synthesis_preprocess.ipynb of the synthesis code folder, code cells 0, 38, 42-45, 47, 64
# Changes with respect to the origin: server paths -> OCR_DATA_ROOT. The cells are given in the order of the notebook and rely on its state (for example the variable n of cell 38); this file documents the procedure and is not a script to run as it is. The code that selected 680 files per class before cell 42 is not preserved.
#
import os
OCR_DATA_ROOT = os.environ.get("OCR_DATA_ROOT", "data")   # root of the training material and of the checkpoints (not part of this repository)
# ----- code cell 0 of the notebook (execution count 1) -----
import os, sys, pdb
import random, lmdb
from PIL import Image, ImageFont, ImageDraw
import numpy as np
import math
from collections import OrderedDict
import collections
from itertools import chain
import mmcv 
import matplotlib.pyplot as plt
from pprint import pprint
import json
from PIL import Image
from pprint import pprint
import cv2

import logging
import torch
import torch.nn.functional as F
import torchvision.transforms as transforms
from torch.nn.utils.clip_grad import clip_grad_norm_
from torch.optim.lr_scheduler import CosineAnnealingLR, StepLR
from textdistance import levenshtein
import shutil

import argparse
import random
import torch
import torch.backends.cudnn as cudnn
import torch.optim as optim
import torch.utils.data
import numpy as np
import os
import matplotlib.pyplot as plt
from tqdm import tqdm
from glob import glob
import pickle


# ----- code cell 38 of the notebook (execution count 19) -----
def bbox_docs(path):
    """
        return file_name, bbox_char, bboxes
        bbox = [x1, y1, x2, y2]
    """
    ann_ = mmcv.load(path)
    file_name = ann_['image']['file_name']
    ann = ann_['text']['word']
    chars = [c['value'] for w in ann for c in w['letter']]
        
    bboxes = [[round(c['charbox'][0]),
            round(c['charbox'][1]),
            round(c['charbox'][2]),
            round(c['charbox'][3])] 
            for w in ann for c in w['letter']]
    
    return file_name, chars, bboxes



img_dir = OCR_DATA_ROOT + '/data/hangle_many_OCR/Training/train_images'
imgs_ = glob(os.path.join(img_dir, '*.jpg'))
dest = OCR_DATA_ROOT + '/data/haser_hangle_combine/hangle_chars_from_docs/images'

n_of_imgs = 0
for img_ in tqdm(imgs_, total = len(imgs_)):
    if n == 1: break
    lab_ = img_.replace('image', 'label').replace('jpg', 'json')
    img = mmcv.imread(img_)
    
    name, char, bbox = bbox_docs(lab_)
    
    for idx, c in enumerate(zip(char, bbox)):
        ch = c[0]
        bx = c[1]
        
        """
        조각 이미지, 라벨 파일 이름, 저장 경로
        """
        unicode = str(ord(ch))
        prefix = unicode
        middle = ch + '_' + os.path.basename(img_).split('.')[0]
        suffix = str(idx)
        
        filename = prefix + '_' + middle +'_' + suffix
        out_img_path = os.path.join(dest, filename + '.jpg')
        out_lab_path = out_img_path.replace('image', 'label').replace('jpg', 'json')
        
        """
        새로운 조각 이미지, 라벨 파일
        """
        x1, y1, x2, y2 = bx[0],bx[1],bx[2],bx[3]
        new_img = img[y1: y2, x1: x2]
        new_ann = [dict(
            unicode=unicode,
            chr=ch,
            bbox=[x1, y1, x2, y2]
            )]  
        
        """
        조각 이미지, 라벨 저장 하기
        """        
        mmcv.imwrite(new_img, out_img_path)   # save image
        with open(out_lab_path, 'w', encoding = 'UTF-8') as f:
            json.dump(new_ann, f, indent = 4, ensure_ascii = False)
        n_of_imgs += 1



print(f'Save {n_of_imgs}')
imgs = glob(os.path.join(dest, '*.jpg'))
labs = glob(os.path.join(dest.replace('image', 'label'), '*.json'))
print(f'{len(imgs):,}, {len(labs):,}')


# ----- code cell 42 of the notebook (execution count 2) -----
cd = OCR_DATA_ROOT + '/data/haser_hangle_combine/hangle_chars_per_class_from_docs/images'
rm = OCR_DATA_ROOT + '/data/haser_hangle_combine/classes_just_rm_kr.json'
rmclass = mmcv.load(rm)
imgdirs = glob(os.path.join(cd, '*.jpg'))
print(len(imgdirs))
rmclass


# ----- code cell 43 of the notebook (execution count 24) -----
inv_rmclass = {str(ord(v)): int(k) for k, v in rmclass.items()}
check = [0] * len(inv_rmclass)
check_files = []
for file in tqdm(imgdirs, total=len(imgdirs)):
    name = os.path.basename(file).split('_')[0]
    index = inv_rmclass[name]
    check[index] += 1
    
check.count(680) == len(check)


# ----- code cell 44 of the notebook (execution count 37) -----
target_images_per_class = 1490
dest = OCR_DATA_ROOT + '/data/haser_hangle_combine/hangle_chars_per_class_from_docs/images_1490'
images_per_class = [1490] * len(inv_rmclass)
# images_per_class = [100] * len(inv_rmclass)

s = ''
for i in range(5):
    if s == 'break':
        print(f's=={s} epoch {i}')
        print(f'count {images_per_class.count(0)}')
        break
   
    for idx, file in enumerate(tqdm(imgdirs, total=len(imgdirs))):
        name = os.path.basename(file).split('_')[0]
        index = inv_rmclass[name]
        
        if images_per_class.count(0) == len(inv_rmclass):
            print(f'{idx} break')
            s = 'break'
            break
        
        images_per_class[index] -= 1
        if images_per_class[index] < 0:
            images_per_class[index] = 0
            continue
        else:
            surfix = 1490 - images_per_class[index]
            src_img_file = os.path.basename(file).split('.')[0] + '_' + str(surfix) + '.jpg'
            
            src_img = mmcv.imread(file)
            src_lab = file.replace('image', 'label').replace('jpg', 'json')
            
            dest_img_file = os.path.join(dest, src_img_file)
            dest_lab_file = dest_img_file.replace('image', 'label').replace('jpg', 'json')
            
            mmcv.imwrite(src_img, dest_img_file)
            shutil.copyfile(src_lab, dest_lab_file)


# ----- code cell 45 of the notebook (execution count 38) -----
imgdirs = glob(os.path.join(dest, '*.jpg'))
print(len(imgdirs))

inv_rmclass = {str(ord(v)): int(k) for k, v in rmclass.items()}
check = [0] * len(inv_rmclass)
check_files = []
for file in tqdm(imgdirs, total=len(imgdirs)):
    name = os.path.basename(file).split('_')[0]
    index = inv_rmclass[name]
    check[index] += 1
    
check.count(1490) == len(check)


# ----- code cell 47 of the notebook (execution count 10) -----
rmc = 9317     #"9317": "⑥",
n = 0
for lab in tqdm(labs, total = len(labs)):
    if str(rmc) == os.path.basename(lab).split('_')[0]:
    # if str(rmc) == os.path.basename(lab).split('_')[0]:
        img = lab.replace('label', 'image').replace('json', 'jpg')
        os.remove(img)
        # lab = img.replace('image', 'label').replace('jpg', 'json')
        os.remove(lab)
        n += 1
        # print(os.path.basename(lab))
    
n


# ----- code cell 64 of the notebook (execution count 42) -----
import mmcv
import json
import shutil

add_img_root = OCR_DATA_ROOT + '/data/haser_hangle_combine/add_classes_aug/images'
add_lab_root = add_img_root.replace('image', 'label')
dest_img_root = OCR_DATA_ROOT + '/data/haser_hangle_combine/hangle_chars_per_class_from_docs/images_1490'
dest_lab_root = dest_img_root.replace('image', 'label')

add_img_paths = glob(os.path.join(add_img_root, '*.jpg'))
add_lab_paths = glob(os.path.join(add_lab_root, '*.json'))
print(f'add images : {len(add_img_paths)}')
print(f'add labels : {len(add_lab_paths)}')


dest_img_paths = glob(os.path.join(dest_img_root, '*.jpg'))
dest_lab_paths = glob(os.path.join(dest_lab_root, '*.json'))
print(f'dest images : {len(dest_img_paths)}')
print(f'dest labels : {len(dest_lab_paths)}')

for src in tqdm(add_lab_paths, total=len(add_lab_paths)):
    
    shutil.copy(src, dest_lab_root)
    
    img_src = src.replace('label', 'image').replace('json', 'jpg')
    img_name = os.path.basename(img_src)
    
    img = mmcv.imread(img_src)
    dest_img_file = os.path.join(dest_img_root, img_name)
    mmcv.imwrite(img, dest_img_file)
    
imgs = glob(os.path.join(dest_img_root, '*.jpg'))
labs = glob(os.path.join(dest_lab_root, '*.json'))
print(f'dest images : {len(imgs)}')
print(f'dest labels : {len(labs)}')
