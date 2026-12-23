# Algorithm 1 of the article: synthesis of mixed-script pages (training set of the Kuk-Hanmun detector).
# Origin: image_synthesis.py of the synthesis code folder (copy of 2025-01-15)
# Changes with respect to the origin: server paths -> OCR_DATA_ROOT; binarization switch and output folder read from two environment variables (see below).
#
import os
OCR_DATA_ROOT = os.environ.get("OCR_DATA_ROOT", "data")   # root of the training material and of the checkpoints (not part of this repository)
# The stored copy of the script ends in the state of a later run: binary_activate = False and the output folder
# 'images_rmclass'. The training set of the Kuk-Hanmun detector of the article is the binarized run of the same
# script (output folder 'train/images_binary_ori'); these two values are the defaults here. See code/README.md.
SYNTH_BINARIZE = os.environ.get("SYNTH_BINARIZE", "1") == "1"
SYNTH_OUT_DIR = os.environ.get("SYNTH_OUT_DIR", "train/images_binary_ori")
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
import shutil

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
import time

rmc = {
"1732": "‿",    
"764": "￦",    
"298": "×",    
"144": "ㆍ",  
"1273": "⁀", 
"1262": "○", 
"735": "㎡", 
"375": "■",
"2094": "·",
"2110": "㎥",
"2222": "◯",
"2381": "ㅇ",
"2378": ":",
'2379': '﹁', 
'2380': '﹂',
'1081': '⑧',
'2299': '⑥',
}

rmclass = [str(ord(v)) for k, v in rmc.items()]

def bbox_haser(path):
    """
        return file_name, bbox_char, bboxes
        bbox = [x1, y1, x2, y2]
    """
    if os.path.basename(path).split('.')[-1] != 'json':
        path = path.replace('image', 'label').replace('jpg', 'json')
    
    j = mmcv.load(path)
    js = j['Text_Coord']
    file_name = j['Image_File_name']
    bbox_c = [r for c in js for r in c]
    chars = [c[1] for c in bbox_c]
    bboxes = [[c[0][0], c[0][1], c[0][0]+c[0][2], c[0][1]+c[0][3], c[0][4], c[0][5]] for c in bbox_c]
    return file_name, chars, bboxes


def split_image(original_img, chars, bboxes, split_ratio = 1, use_original_img = True, print_fn = False):
    """
        1. split_bbox1 : split image 1의 bbox 이다. 나머지는 white
        2. split_bbox2 : split image 2의 bbox 이다. 나머지는 white
            * split_bbox1의 빈칸은 split_bbox2 가 되고, 그 반대도 성립한다.
            
        3. split_img1, split_img2 는 각 split_bbox1 과 split_bbox2 를 plot 한 것이다.
    """
    split_img1 = np.ones_like(original_img, dtype = np.uint8) * 255
    split_img2 = np.ones_like(original_img, dtype = np.uint8) * 255
    
    if print_fn:
        print(len(chars), len(bboxes))
        print(chars[:2])
        print(bboxes[:2])

    split_size = round(len(bboxes)*split_ratio)   
    split_number1 = np.random.choice(len(bboxes), size = (split_size, ), replace = False)    
    split_number2 = [r for r in range(len(bboxes)) if r not in split_number1]   # if split_ratio==1, [] 빈 리스트다
    
    if print_fn:
        print('split : ', len(split_number1), 'rem : ', len(split_number2))
        print(f'Folding between split1 and split2: \
            {len(list(set(split_number1)-set(split_number2)))}, {len(list(set(split_number2)-set(split_number1)))}')

    split_1_chars = [chars[n] for n in split_number1]
    split_1_bboxes = [bboxes[n] for n in split_number1]
    split_2_chars = [chars[n] for n in split_number2]
    split_2_bboxes = [bboxes[n] for n in split_number2]
    
    if use_original_img != False:
        split_img1 = original_img.copy()
        split_img2 = original_img.copy()
        
        for bbx in zip(split_2_chars, split_2_bboxes):# 스플릿1이미지에서 스플릿2좌표에 해당하는 부분이미지는 255로 채운다
            [x1, y1, x2, y2, row, col] = [int(b) for b in bbx[1]]
            split_img1[y1: y2, x1: x2] = 255   # split 2 해당부분을 비운다.
            
        for bbx in zip(split_1_chars, split_1_bboxes):# 스플릿2이미지에서 스플릿1좌표에 해당하는 부분이미지는 255로 채운다
            [x1, y1, x2, y2, row, col] = [int(b) for b in bbx[1]]
            split_img2[y1: y2, x1: x2] = 255   # split 1 해당부분을 비운다.
            
    for bbx in zip(split_1_chars, split_1_bboxes):
        [x1, y1, x2, y2, row, col] = [int(b) for b in bbx[1]]
        split_img1[y1: y2, x1: x2] = original_img[y1: y2, x1: x2]

    for bbx in zip(split_2_chars, split_2_bboxes):
        [x1, y1, x2, y2, row, col] = [int(b) for b in bbx[1]]
        split_img2[y1: y2, x1: x2] = original_img[y1: y2, x1: x2]
        
    split_bbox1 = [b for b in zip(split_1_chars, split_1_bboxes)]
    split_bbox2 = [b for b in zip(split_2_chars, split_2_bboxes)]
    
    return (split_bbox1, split_bbox2), (split_img1, split_img2)



def make_insertBbox_synthesizedImage(base_image,                  #= img3,
                                     base_bboxes,                 #= split_bbox1,
                                     exchange_bboxes,             #= split_bbox2,
                                     insert_labels,               #= hangle_labels,
                                     insert_images,               #= hangle_images,
                                     w_upper_limit = 1.05):
    """
    1. base_bbox = exchange bbox = [['char', [x1, y1, x2, y2, 0, 0]],...]   0, 0 == x0, y0
    2. insert_bbox = [{'unicode': str(unicode), 'char': 'char', 'bbox':[0, 0, w, h]}]
        * 만약 unicode 가 str 이 아니면 str 로 해주는 코드를 포함시켜야 한다.
    
    ***********************************************************************************
    f = 1.3, 한글(~g), 한자(~z)
    if hg >= hz or hg < hz:
        hg_n = hg * (hz/hg)          # (hz/hg) <= 1  or # (hz/hg) >= 1 
        wg_n = wg * (hz/hg)
        if wg_n > wz * f:
            wg_n = wg_n * (wz/wg_n) * f
            hg_n = hg_n * (wz/wg_n) * f       
    """
    assert len(exchange_bboxes)==len(insert_labels), 'The base and insert must have the same number of bboxes'

    resized_insert_bboxes = []
    resized_insert_images = []
    
    # for bb in tqdm(zip(exchange_bboxes, insert_labels, insert_images), total=len(exchange_bboxes)):
    for bb in zip(exchange_bboxes, insert_labels, insert_images):

        exchange, insert_label, insert_image = bb[0], bb[1], bb[2]
        inst_char = insert_label[0]['chr']
        inst_bbox = insert_label[0]['bbox']
        exch_char = exchange[0]
        exch_bbox = exchange[1]
        
        if inst_bbox[0]==0 and inst_bbox[1]==0:
            kW = inst_bbox[2]               # kW : korea char 의 width  / cw : chinese char 의 width
            kH = inst_bbox[3]               # kH : korea char 의 height / ch : chinese char 의 height
        else:
            kW = inst_bbox[2] - inst_bbox[0]
            kH = inst_bbox[3] - inst_bbox[1]
        
        # 0. 한자 글자 사이즈
        cW = exch_bbox[2] - exch_bbox[0]
        cH = exch_bbox[3] - exch_bbox[1]
        
        # 1. 먼저 맞추려는 빈칸의 한자 글자 높이에 한글을 맞춘다
        kH_new = kH * (cH/kH)             # (hz/hg) <= 1 
        kW_new = kW * (cH/kH)
        if (cH/kH) < 1:
            resize_factor = 'shrink'
        elif (cH/kH) == 1:
            resize_factor = 'same'
        elif (cH/kH) > 1:
            resize_factor = 'expand'
        # 2. 만약, 높이를 맞출때 한글글자의 폭이 너무 넓으면, 
        # 지정한 글자폭으로 새로 맞추는 한글 글자폭을 다시 맞추면서, 그 비율로 한글글자 높이도 다시 맞춘다
        if kW_new > cW * w_upper_limit:
            kW_new = kW_new * (cW/kW_new) * w_upper_limit
            kH_new = kH_new * (cW/kW_new) * w_upper_limit
            if (kH_new/cH) < 1:
                resize_factor = 'shrink'
            elif (kH_new/cH) == 1:
                resize_factor = 'same'
            elif (kH_new/cH) > 1:
                resize_factor = 'expand'
        """
            Resize for insert image
        """
        if resize_factor == 'shrink':
            cv2_interpolation = cv2.INTER_AREA
        elif resize_factor == 'same':
            cv2_interpolation = cv2.INTER_CUBIC       
        elif resize_factor == 'expand':
            cv2_interpolation = cv2.INTER_CUBIC
        kW_new = int(kW_new)
        kH_new = int(kH_new)
        resized_char_img = cv2.resize(insert_image,
                                      dsize = (kW_new, kH_new),
                                      interpolation = cv2_interpolation) # deszie = (x_pixels, y_pixels)
        resized_insert_images.append(resized_char_img)

        """
            New bbox of Resized insert image
        """
        # new bbox = [x1_new, y1_new, x2_new, y2_new, xpos, ypos] = _, _, _, _, exch_bbox[4], exch_bbox[5]
        x1_hs, y1_hs, x2_hs, y2_hs = exch_bbox[0], exch_bbox[1], exch_bbox[2], exch_bbox[3]
        # 한글과 기존한자 글자의 공유정보는 글자이미지의 무게 중심 좌표이다. xc, yc == xc, yc 한글 == xc, yc 한자
        x1_new = (1/2)*(x1_hs + x2_hs - kW_new)   # 새로 들어가는 한글의 bbox 좌표
        x2_new = (1/2)*(x1_hs + x2_hs + kW_new)
        y1_new = (1/2)*(y1_hs + y2_hs - kH_new)
        y2_new = (1/2)*(y1_hs + y2_hs + kH_new)
        
        x1_new = int(x1_new)
        x2_new = x1_new + kW_new
        y1_new = int(y1_new)
        y2_new = y1_new + kH_new
        
        xpos, ypos = exch_bbox[4], exch_bbox[5]        
        char_new = inst_char
        
        new_bbox = (char_new, [x1_new, y1_new, x2_new, y2_new, xpos, ypos])
        resized_insert_bboxes.append(new_bbox)
    
    # synthesized_bboxes
    synthesized_image = base_image.copy()
    for idx, bbx in enumerate(zip(resized_insert_images, resized_insert_bboxes)):# 스플릿1이미지에서 스플릿2좌표에 해당하는 부분이미지는 255로 채운다
        [x1, y1, x2, y2, row, col] = [int(b) for b in bbx[1][1]]
        try:
            synthesized_image[y1: y2, x1: x2] = bbx[0]
        except Exception as e:
            del resized_insert_bboxes[idx]
            resized_insert_bboxes.insert(idx, '')
            print(f'ERROR {idx}: ')
            print(f'{e}')
            
    resized_insert_bboxes = [r for r in resized_insert_bboxes if r != '']        
    synthesized_bboxes_ = base_bboxes + resized_insert_bboxes
    synthesized_bboxes = sorted(synthesized_bboxes_, key = lambda x : (x[1][4], x[1][5]))
        
    return synthesized_bboxes, synthesized_image, resized_insert_bboxes, resized_insert_images



def integrate_synthesis_fn(hanza_1_img_path,
                           hangle_img_paths,
                           only_hangle,
                           image_to_gray, 
                           split_ratio,
                           w_upper_limit,
                           use_original_img,
                           print_fn,
                           binary_activate,
                           binary_level,
                           num_of_insert):
    
    if num_of_insert == None:
        num_of_insert = 0
    else:
        num_of_insert = num_of_insert
    insert_index = np.random.choice(len(hangle_img_paths),(len(hangle_img_paths), ), replace= False)
    """
    RGB or Gray
    """
    
    img = plt.imread(hanza_1_img_path)
    if print_fn:
        print(img.shape, img.dtype, img.max())
    
    if image_to_gray:
        mode = 'gray'
    else:
        mode = 'rgb'
    
    if mode == 'rgb':
        if len(img.shape) == 2:
            img = cv2.cvtColor(img, cv2.COLOR_GRAY2RGB)
            mode_hangle = 'gray2rgb'
        elif len(img.shape) == 3:
            img = img
            mode_hangle = 'rgb_keep'           
    elif mode == 'gray':
        if len(img.shape) == 3:
            img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            if binary_activate == True:
                img = np.where(img[:,:] > binary_level, 255, 0)
            mode_hangle = 'bgr2gray'
        elif len(img.shape) == 2:
            img = img
            if binary_activate == True:
                img = np.where(img[:,:] > binary_level, 255, 0)
            
            mode_hangle = 'gray_keep'
    
    if print_fn:
        print(f'{len(insert_index):,}')

    """
            Step 2
    """
    filename, chars, bboxes = bbox_haser(path = hanza_1_img_path)
    if print_fn:
        print(f'hanza {len(chars)}')

    (split_bbox1, split_bbox2), (split_img1, split_img2) = split_image(
        original_img = img, 
        chars = chars, 
        bboxes = bboxes,
        split_ratio = split_ratio, 
        use_original_img = use_original_img)

    len_split_bbox1 = len(split_bbox1)
    len_split_bbox2 = len(split_bbox2)
    leng = len(insert_index)
    
    insert_index2 = insert_index[num_of_insert-leng : num_of_insert+len_split_bbox2-leng]
    num_of_insert += len_split_bbox2
    if len(insert_index2) == 0:  # insert 2 의 순서만 맞처주면 인덱스1은 자연스럽게 맞춰진다.
        num_of_insert = 0
        num_of_insert += len_split_bbox2
    
    if print_fn:
        print(f'split2 length to insert into split1 {num_of_insert}')

    insert_index1 = insert_index[num_of_insert-leng : num_of_insert+len_split_bbox1-leng]
    num_of_insert += len_split_bbox1
    
    if print_fn:
        print(f'split1 length to insert into split2 {num_of_insert}')

    hangle_img_paths2 = [hangle_img_paths[idx] for idx in insert_index2]
    hangle_bbox2 = []
    hangle_image2 = []
    threshold_value = binary_level
    max_value = 255
    
    for path in hangle_img_paths2:
        img = plt.imread(path)          
                                        
        if mode == 'gray':
            if len(img.shape) == 3:
                img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                if binary_activate == True:
                    # img = np.where(img[:,:] > gray_level, 255, 0)
                    _, img = cv2.threshold(img, threshold_value, max_value, cv2.THRESH_BINARY)


            else:
                if binary_activate == True:
                    # img = np.where(img[:,:] > gray_level, 255, 0)
                    _, img = cv2.threshold(img, threshold_value, max_value, cv2.THRESH_BINARY)
                else:
                    img = img
        hangle_image2.append(img)
        label_path = path.replace('image', 'label').replace('jpg', 'json')
        l = mmcv.load(label_path)
        hangle_bbox2.append(l)

    if print_fn:        
        print(len(hangle_image2))
        print(len(hangle_bbox2))

    hangle_img_paths1 = [hangle_img_paths[idx] for idx in insert_index1]
    hangle_bbox1 = []
    hangle_image1 = []
    for path in hangle_img_paths1:
        img = plt.imread(path)
        if mode == 'gray':
            try:
                img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                if binary_activate == True:
                    # img = np.where(img[:,:]>gray_level, 255, 0)
                    _, img = cv2.threshold(img, threshold_value, max_value, cv2.THRESH_BINARY)

            except Exception as e:
                print(f'hangle cvt error : {e}')
                if binary_activate == True:
                    # img = np.where(img[:,:]>gray_level, 255, 0)
                    _, img = cv2.threshold(img, threshold_value, max_value, cv2.THRESH_BINARY)

                else:
                    img = img

        hangle_image1.append(img)
        label_path = path.replace('image', 'label').replace('jpg', 'json')
        l = mmcv.load(label_path)
        hangle_bbox1.append(l)

    if print_fn:        
        print(len(hangle_image1))
        print(len(hangle_bbox1))


    """
        Step 3
    """
    synthesized_bboxes_2, synthesized_image_2, resized_insert_bboxes_2, resized_insert_images_2 =\
            make_insertBbox_synthesizedImage(base_image = split_img2,
                                base_bboxes = split_bbox2,
                                exchange_bboxes = split_bbox1,
                                insert_labels = hangle_bbox1,
                                insert_images = hangle_image1, 
                                w_upper_limit = w_upper_limit)
            
    if only_hangle == False:
        synthesized_bboxes_1, synthesized_image_1, resized_insert_bboxes_1, resized_insert_images_1 =\
            make_insertBbox_synthesizedImage(base_image = split_img1,
                                            base_bboxes = split_bbox1,
                                            exchange_bboxes = split_bbox2,
                                            insert_labels = hangle_bbox2,
                                            insert_images = hangle_image2, 
                                            w_upper_limit = w_upper_limit)
    
        return synthesized_bboxes_1, synthesized_image_1, synthesized_bboxes_2, synthesized_image_2, num_of_insert
    
    else:
        return [], [], synthesized_bboxes_2, synthesized_image_2, num_of_insert





if __name__=='__main__':
    
    start = time.time()
    haser_hangle_img_dest = OCR_DATA_ROOT + '/data/haser_hangle_combine/total_haser_hangle_printed/' + SYNTH_OUT_DIR
    
    os.system('rm -r {}'.format(haser_hangle_img_dest))
    mmcv.mkdir_or_exist(os.path.abspath(haser_hangle_img_dest))
    lab_dest = haser_hangle_img_dest.replace('image','label')
    os.system('rm -r {}'.format(lab_dest))
    mmcv.mkdir_or_exist(os.path.abspath(lab_dest))
    
    
    
    haser_img_root = OCR_DATA_ROOT + '/data/hanza_haser/hanza_sum/images_20000'
    haser_lab_root = haser_img_root.replace('image', 'label')
    hangle_img_root = OCR_DATA_ROOT + '/data/haser_hangle_combine/hangle_chars_per_class_from_docs/images_1490'
    hangle_lab_root = hangle_img_root.replace('image', 'label')

    print(f'File call start : {haser_img_root}')
    haser_img_paths = glob(os.path.join(haser_img_root, '*.jpg')); print(f'Hanza : {len(haser_img_paths):,}')
    hangle_lab_paths_ = glob(os.path.join(hangle_lab_root, '*.json'));print(f'hangle labels {len(hangle_lab_paths_):,}')
    hangle_img_paths_ = glob(os.path.join(hangle_img_root, '*.jpg'));print(f'hangle images {len(hangle_img_paths_):,}')
    hangle_lab_paths = []
    hangle_img_paths = []
    
    print('Remove specific classes')
    for f in tqdm(hangle_img_paths_, total = len(hangle_img_paths_)):
        if os.path.basename(f).split('_')[0] not in rmclass:
            hangle_img_paths.append(f)
    for f in tqdm(hangle_lab_paths_, total = len(hangle_lab_paths_)):
        if os.path.basename(f).split('_')[0] not in rmclass:
            hangle_lab_paths.append(f)        
    print(f'hangle filtering images {len(hangle_img_paths):,}')
    print(f'hangle filtering labels {len(hangle_lab_paths):,}')        
    
    
    end = time.time()
    print(f'File upload and folder generation time : {end - start:.3f}(s)')

    use_original_img = True
    w_upper_limit = 1.2
    split_ratio = 0.5
    image_to_gray = True
    binary_activate = SYNTH_BINARIZE
    binary_level = 192
    only_hangle = False
    nums = 0
    for idx, haser_img_path in enumerate(tqdm(haser_img_paths, total=len(haser_img_paths))):
        nums = nums
        # if idx == 1: break
        """ 1 한자 이미지"""
        filename = os.path.basename(haser_img_path).split('.')[0]
        try:
            
            synthesized_bboxes_1, synthesized_image_1, synthesized_bboxes_2, synthesized_image_2, num_of_insert =\
                integrate_synthesis_fn(haser_img_path,
                                        hangle_img_paths,
                                        only_hangle = only_hangle,
                                        image_to_gray = image_to_gray,
                                        split_ratio = split_ratio,
                                        w_upper_limit = w_upper_limit,
                                        use_original_img = use_original_img,
                                        print_fn = False,
                                        binary_activate = binary_activate,
                                        binary_level = binary_level,
                                        num_of_insert = nums)
            nums = num_of_insert
                
            
            
            """
            Save split image and label
            """
            """
                파일이름, 경로
            """
            name1 = filename + '__haser_1__' + str(idx)
            name2 = filename + '__hangle_2__' + str(idx)
            haser_hangle_lab_dest = haser_hangle_img_dest.replace('image', 'label')
            
            out_img_1_path = os.path.join(haser_hangle_img_dest, name1 + '.jpg')
            out_img_2_path = os.path.join(haser_hangle_img_dest, name2 + '.jpg')
            
            out_lab_1_path = os.path.join(haser_hangle_lab_dest, name1 + '.json')
            out_lab_2_path = os.path.join(haser_hangle_lab_dest, name2 + '.json')
            
            """
                그림, 라벨 저장 하기
            """
            if len(synthesized_image_1) != 0:        
                mmcv.imwrite(synthesized_image_1, out_img_1_path)   # save hanza image, if split_ratio == 1
                with open(out_lab_1_path, 'w', encoding = 'UTF-8') as f:
                    json.dump(synthesized_bboxes_1, f, indent = 4, ensure_ascii = False)
            if len(synthesized_image_2) != 0:    
                mmcv.imwrite(synthesized_image_2, out_img_2_path)   # save hangle image, if split_ratio == 1
                with open(out_lab_2_path, 'w', encoding = 'UTF-8') as f:
                    json.dump(synthesized_bboxes_2, f, indent = 4, ensure_ascii = False)
        
        except Exception as e:
            print(f"Error : {e}")
            print(f'idx: {idx} , num_of_insert: {nums}')
            print(f'{haser_img_path}')
            



