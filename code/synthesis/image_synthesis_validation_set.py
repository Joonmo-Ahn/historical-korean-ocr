# Earlier version of the synthesis, kept in a notebook: it produced the 40,000 color pages from which the 4,000 validation pages of the Kuk-Hanmun detector were drawn (width limit 1.4, no binarization).
# Origin: image_synthesis_1.ipynb of the synthesis code folder, code cell 22
# Changes with respect to the origin: server paths -> OCR_DATA_ROOT; the import lines below replace the import cell of the notebook (only the modules this cell uses).
#
import os
OCR_DATA_ROOT = os.environ.get("OCR_DATA_ROOT", "data")   # root of the training material and of the checkpoints (not part of this repository)
import os
import json
from glob import glob

import cv2
import matplotlib.pyplot as plt
import mmcv
import numpy as np
from tqdm import tqdm

# ----- code cell 22 of the notebook (execution count None) -----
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


def split_image(original_img, chars, bboxes, use_original_img = True, print_fn = False):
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

    split_chars_ratio = 0.5
    split_size = round(len(bboxes)*split_chars_ratio)   
    split_number = np.random.choice(len(bboxes), size = (split_size, ), replace = False)    
    rem_number = [r for r in range(len(bboxes)) if r not in split_number]
    
    if print_fn:
        print('split : ', len(split_number), 'rem : ', len(rem_number))
        print(f'Folding between split1 and split2: \
            {len(list(set(split_number)-set(rem_number)))}, {len(list(set(rem_number)-set(split_number)))}')

    split_1_chars = [chars[n] for n in split_number]
    split_1_bboxes = [bboxes[n] for n in split_number]
    split_2_chars = [chars[n] for n in rem_number]
    split_2_bboxes = [bboxes[n] for n in rem_number]
    
    if use_original_img != False:
        split_img1 = original_img.copy()
        split_img2 = original_img.copy()
        
        # for bbx in tqdm(zip(split_2_chars, split_2_bboxes), total= len(bboxes)):# 스플릿1이미지에서 스플릿2좌표에 해당하는 부분이미지는 255로 채운다
        for bbx in zip(split_2_chars, split_2_bboxes): # 스플릿1이미지에서 스플릿2좌표에 해당하는 부분이미지는 255로 채운다

            [x1, y1, x2, y2, row, col] = [int(b) for b in bbx[1]]
            split_img1[y1: y2, x1: x2] = 255
            
        # for bbx in tqdm(zip(split_1_chars, split_1_bboxes), total= len(bboxes)):# 스플릿2이미지에서 스플릿1좌표에 해당하는 부분이미지는 255로 채운다
        for bbx in zip(split_1_chars, split_1_bboxes): # 스플릿2이미지에서 스플릿1좌표에 해당하는 부분이미지는 255로 채운다

            [x1, y1, x2, y2, row, col] = [int(b) for b in bbx[1]]
            split_img2[y1: y2, x1: x2] = 255
            
    # for bbx in tqdm(zip(split_1_chars, split_1_bboxes), total= len(bboxes)):
    for bbx in zip(split_1_chars, split_1_bboxes):
        [x1, y1, x2, y2, row, col] = [int(b) for b in bbx[1]]
        split_img1[y1: y2, x1: x2] = original_img[y1: y2, x1: x2]

    # for bbx in tqdm(zip(split_2_chars, split_2_bboxes), total= len(bboxes)):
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
    for bbx in zip(resized_insert_images, resized_insert_bboxes):# 스플릿1이미지에서 스플릿2좌표에 해당하는 부분이미지는 255로 채운다
        [x1, y1, x2, y2, row, col] = [int(b) for b in bbx[1][1]]
        synthesized_image[y1: y2, x1: x2] = bbx[0]
    synthesized_bboxes_ = base_bboxes + resized_insert_bboxes
    synthesized_bboxes = sorted(synthesized_bboxes_, key = lambda x : (x[1][4], x[1][5]))
        
    return synthesized_bboxes, synthesized_image, resized_insert_bboxes, resized_insert_images





if __name__=='__main__':
    
    haser_hangle_img_dest = OCR_DATA_ROOT + '/data/haser_hangle_combine/total_haser_hangle_printed/images'
    
    os.system('rm -r {}'.format(haser_hangle_img_dest))
    mmcv.mkdir_or_exist(os.path.abspath(haser_hangle_img_dest))
    lab_dest = haser_hangle_img_dest.replace('image','label')
    os.system('rm -r {}'.format(lab_dest))
    mmcv.mkdir_or_exist(os.path.abspath(lab_dest))
    
    
    
    haser_img_root = OCR_DATA_ROOT + '/data/hanza_haser/hanza_sum/images_20000'
    haser_lab_root = haser_img_root.replace('image', 'label')
    hangle_img_root = OCR_DATA_ROOT + '/data/haser_hangle_combine/hangle_chars_per_class_from_docs/images_1490'
    hangle_lab_root = hangle_img_root.replace('image', 'label')

    haser_img_paths = glob(os.path.join(haser_img_root, '*.jpg'))
    hangle_lab_paths = glob(os.path.join(hangle_lab_root, '*.json'))
    hangle_img_paths = glob(os.path.join(hangle_img_root, '*.jpg'))
    
    insert_index = np.random.choice(len(hangle_lab_paths), (len(hangle_lab_paths), ), replace= False)
    # extra_index = np.random.choice(len(hangle_lab_paths), (1000, ), replace= False)
    # insert_index = np.array(list(insert_index_) + list(extra_index))
    w_upper_limit = 1.4
    
    num_of_insert = 0
    ex = 61
    for idx, haser_img_path in enumerate(tqdm(haser_img_paths, total=len(haser_img_paths))):
        num_of_insert = num_of_insert
        # if idx == 1: break
        
        """ 1 한자 이미지"""
        # haser_img_path = haser_img_paths[100]
        try:
            _, chars, bboxes = bbox_haser(haser_img_path)
            img = plt.imread(haser_img_path)
            filename = os.path.basename(haser_img_path).split('.')[0]
            # print(img.shape, img.dtype, img.max())
            if len(img.shape) != 3:                
                img3 = cv2.cvtColor(img, cv2.COLOR_GRAY2RGB)
            else:
                img3 = img
            (split_bbox1, split_bbox2), (split_img1, split_img2) = split_image(
                original_img = img3,
                chars = chars, 
                bboxes = bboxes, 
                use_original_img = True)


            len_split_bbox1 = len(split_bbox1)
            len_split_bbox2 = len(split_bbox2)

            insert_index2 = insert_index[num_of_insert : num_of_insert + len_split_bbox2]
            num_of_insert += len_split_bbox2

            insert_index1 = insert_index[num_of_insert : num_of_insert + len_split_bbox1]
            num_of_insert += len_split_bbox1
            
            """
            Collect hangle bboxes and images for save
            """
            """ 
                Insert into split_image1, of bbox2, image2 
            """    
            hangle_img_paths2 = [hangle_img_paths[idx] for idx in insert_index2]
            hangle_lab_paths2 = []
            hangle_insert_bbox2 = []
            hangle_insert_image2 = []
            for path in hangle_img_paths2:
                img = plt.imread(path)
                hangle_insert_image2.append(img)
                label_path = path.replace('image', 'label').replace('jpg', 'json')
                # if label_path in hangle_lab_paths:
                l = mmcv.load(label_path)
                hangle_insert_bbox2.append(l)
                    
            synthesized_bboxes_1, synthesized_image_1, resized_insert_bboxes_1, resized_insert_images_1 =\
                make_insertBbox_synthesizedImage(base_image = split_img1,
                                                base_bboxes = split_bbox1,
                                                exchange_bboxes = split_bbox2,
                                                insert_labels = hangle_insert_bbox2,
                                                insert_images = hangle_insert_image2, 
                                                w_upper_limit = w_upper_limit)
            
            
            """ 
                Insert into split_image2, of bbox1, image1 
            """ 
            hangle_img_paths1 = [hangle_img_paths[idx] for idx in insert_index1]
            hangle_lab_paths1 = []
            hangle_insert_bbox1 = []
            hangle_insert_image1 = []
            for path in hangle_img_paths1:
                img = plt.imread(path)
                hangle_insert_image1.append(img)
                label_path = path.replace('image', 'label').replace('jpg', 'json')
                if label_path in hangle_lab_paths:
                    l = mmcv.load(label_path)
                    hangle_insert_bbox1.append(l)
                    
            synthesized_bboxes_2, synthesized_image_2, resized_insert_bboxes_2, resized_insert_images_2 =\
                make_insertBbox_synthesizedImage(base_image = split_img2,
                                                base_bboxes = split_bbox2,
                                                exchange_bboxes = split_bbox1,
                                                insert_labels = hangle_insert_bbox1,
                                                insert_images = hangle_insert_image1, 
                                                w_upper_limit = w_upper_limit)
                
            
            
            """
            Save split image and label
            """
            """
                파일이름, 경로
            """
            name1 = filename + '__split_1__' + str(idx)
            name2 = filename + '__split_2__' + str(idx)
            haser_hangle_lab_dest = haser_hangle_img_dest.replace('image', 'label')
            
            out_img_1_path = os.path.join(haser_hangle_img_dest, name1 + '.jpg')
            out_img_2_path = os.path.join(haser_hangle_img_dest, name2 + '.jpg')
            
            out_lab_1_path = os.path.join(haser_hangle_lab_dest, name1 + '.json')
            out_lab_2_path = os.path.join(haser_hangle_lab_dest, name2 + '.json')
            
            """
                그림, 라벨 저장 하기
            """        
            mmcv.imwrite(synthesized_image_1, out_img_1_path)   # save image
            with open(out_lab_1_path, 'w', encoding = 'UTF-8') as f:
                json.dump(synthesized_bboxes_1, f, indent = 4, ensure_ascii = False)
                
            mmcv.imwrite(synthesized_image_2, out_img_2_path)   # save image
            with open(out_lab_2_path, 'w', encoding = 'UTF-8') as f:
                json.dump(synthesized_bboxes_2, f, indent = 4, ensure_ascii = False)
        
        except Exception as e:
            print(f"Error : {e}")
            print(f'idx: {idx} , num_of_insert: {num_of_insert}')
            print(f'{haser_img_path}')
