# Algorithm 2 of the article: detection (detect_only_bbox), removal of duplicate boxes of one detector (max_prob_bbox_fn) and merge of the two detectors (remove_bbox_duplicate).
# Origin: functions/bbox_detect.py of the code folder of the service (copy of 2025-02-19)
# Changes with respect to the origin: only these three functions are kept (the functions of the tiled inference, which the article does not use, are left out); their bodies are unchanged.
#
import numpy as np
import mmcv
from mmdet.apis import inference_detector
from tqdm import tqdm


def detect_only_bbox(img_path, model):
    
    if isinstance(img_path, str):
        rimg = mmcv.imread(img_path)
    elif isinstance(img_path, np.ndarray):
        rimg = img_path
    
    result = inference_detector(model, rimg)
    return result, rimg


def max_prob_bbox_fn(result, classes = None, h_limit = 0.5, print_mode = False):
    """
        INPUT: 
            [[x1, y1, width, height, prob]; [], [], .....]
        OUTPUT: 
            [[0, '南', '5357', array([254.2186, 224.71921 , 314.58542, 271.57416, 0.99925095], dtype=float32)],
                    [class idx, character, unicode, [x1, y1, x2, y2, probability]]    
    """        
    max_prob_bbox = []
    if len(result) > 1:
        result_ = result
        if print_mode is not False:
            print(f'many class result : {len(result_)}')
    else:
        result_ = result[0]
        if print_mode is not False:
            print(f'one class result : {len(result_)}')
    
    if len(result) > 1:
        try:
            check = isinstance(int(classes[0], 16), int), '# model.CLASSES should be 16 decimal'
            detected_ = [(idx, chr(int(classes[idx], 16)), classes[idx], res) \
                    for (idx, res) in enumerate(result_) if len(res) !=0]
            detected_cls_bbox = [[s[0], s[1], s[2], pos] for s in detected_ for pos in s[3]]
        except:
            try:
                detected_ = [(idx, classes[idx], '%04x' %ord(classes[idx]), res) \
                        for (idx, res) in enumerate(result_) if len(res) !=0]
                detected_cls_bbox = [[s[0], s[1], s[2], pos] for s in detected_ for pos in s[3]]
            except:
                if print_mode is not False:
                    print('Check label data type, str or int?')
                else:
                    pass
    else:
        detected_cls_bbox = [(idx, idx, idx, r) for idx, r in enumerate(result_)]
        if print_mode is not False:
            print(f'one class {len(detected_cls_bbox)}')

    tx = 0; ty = 0
    txlist= []; tylist = []
    max_x = 0; max_y = 0
    xylist=[]

    for p1 in detected_cls_bbox:
        x1_1 = p1[3][0]
        y1_1 = p1[3][1]    
        x1_2 = p1[3][2]
        y1_2 = p1[3][3]
        
        xc1 = (x1_1 + x1_2)/2
        yc1 = (y1_1 + y1_2)/2
        
        w1 = x1_2 - x1_1
        h1 = y1_2 - y1_1
        
        sorted_class_bbox = []
        list_for_max = []
        idx_of_max = 0
        for p2 in detected_cls_bbox:
            x2_1 = p2[3][0] 
            x2_2 = p2[3][2]
            y2_1 = p2[3][1]
            y2_2 = p2[3][3]
            
            xc2 = (x2_1 + x2_2)/2
            yc2 = (y2_1 + y2_2)/2
            
            if abs(xc1 - xc2) <= w1*h_limit and abs(yc1 - yc2) <= h1*h_limit:   
            # if (xc1 - xc2)**2 + (yc1 - yc2)**2 <= (w**2 + h**2)*h_limit**2:                    
            # if (abs(x1_1 - x2_1) <= w * hv_limit) and (abs(y1_1 - y2_1) <= h * h_limit):                      
                sorted_class_bbox.append(p2)
                prob = p2[3][4]           # modified
                list_for_max.append(prob)
                idx_of_max += 1
        try:
            idxmax = np.argmax(list_for_max)
            max_x = sorted_class_bbox[idxmax][3][0]
            max_y = sorted_class_bbox[idxmax][3][1]
            if [max_x, max_y] not in [xy for xy in xylist]:
                max_prob_bbox.append(sorted_class_bbox[idxmax])
                xylist.append([max_x, max_y])
        except:
            pass
    if print_mode is not False:
        print(f'Detected bbox : {len(detected_cls_bbox)}')
        print(f'Max prob bbox : {len(max_prob_bbox)}')
        
    return max_prob_bbox


def remove_bbox_duplicate(max_prob_bboxes_1st, max_prob_bboxes_2nd):
    """_summary_
    1st 옛한글 기준으로 중복된 겹침이 있는 2nd 바운딩 박스를 제거한다.
    
    Args:
        max_prob_bboxes_1st (_type_): _description_
        max_prob_bboxes_2nd (_type_): _description_
    """
    bboxes_2nd = max_prob_bboxes_2nd.copy()
    for bx1 in tqdm(max_prob_bboxes_1st):
        pos1 = bx1[3]
        x_1, y_1, x_2, y_2 = pos1[0], pos1[1], pos1[2], pos1[3]
        w1 = x_2 - x_1
        h1 = y_2 - y_1
        x_c = (x_2 + x_1)/2 
        y_c = (y_2 + y_1)/2 
        for idx, bx2 in enumerate(max_prob_bboxes_2nd):
            pos2 = bx2[3]
            xx_1, yy_1, xx_2, yy_2 = pos2[0], pos2[1], pos2[2], pos2[3]
            w2 = xx_2 - xx_1
            h2 = yy_2 - yy_1
            xx_c = (xx_2 + xx_1)/2
            yy_c = (yy_2 + yy_1)/2
            
            if (x_c - xx_c)**2 + (y_c - yy_c)**2 < (w1/2)**2 + (h1/2)**2:
                del bboxes_2nd[idx]
                bboxes_2nd.insert(idx, [])

    result_bboxes_2nd = [b for b in bboxes_2nd if b != []]
    result_bboxes = max_prob_bboxes_1st + result_bboxes_2nd
    print(f'1st : {len(max_prob_bboxes_1st)},    2nd : {len(max_prob_bboxes_2nd)}')
    print(f'2nd after remove          :  {len(result_bboxes_2nd)}')
    print(f'result of remove duplicate : {len(result_bboxes)}')
    return result_bboxes, max_prob_bboxes_1st, result_bboxes_2nd
