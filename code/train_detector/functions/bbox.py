# Label parsers used by train_hrnet.py (bbox_parser, image2json_path_parser) and the decoder of the old Hangul class names (decode_old_hangul).
# Origin: functions/bbox.py of the code folder of the service (copy of 2025-02-19)
# Changes with respect to the origin: the test block under __main__ (server paths) removed.
#
import mmcv
import numpy as np
import os


def bbox_haser(path):
    """
        return file_name, bbox_char, bboxes
        bbox = [x1, y1, x2, y2]
    """
    j = mmcv.load(path)
    js = j['Text_Coord']
    try:
        file_name = j['Image_File_name']
    except:
        file_name = ''
        
    font = 'haser'
    bbox_c = [r for c in js for r in c]
    chars = [c[1] for c in bbox_c]
    bboxes = [[c[0][0], c[0][1], c[0][0]+c[0][2], c[0][1]+c[0][3]] for c in bbox_c]
    return file_name, font, chars, bboxes


def bbox_hangser(path):
    """
        return file_name, bbox_char, bboxes
        bbox = [x1, y1, x2, y2]
    """
    j = mmcv.load(path)
    
    try:
        file_name = j['Info_Name']
    except:
        file_name = ''
    font = 'hangser'
    
    chars = []
    bboxes = []
    try:
        js = j['Image_Text_Coord']
        bbox_c = [r for c in js for r in c]
        for b in bbox_c:
            chars.append(b['label'])
            bboxes.append(b['bbox'])
    except:
        js = j['Text_Coord']
        bbox_c = [r for c in js for r in c]
        for b in bbox_c:
            chars.append(b[1])
            bboxes.append(b[0])
    
    return file_name, font, chars, bboxes


def bbox_choser(path):
    """
        return file_name, bbox_char, bboxes
        bbox = [x1, y1, x2, y2]
    """
    j = mmcv.load(path)
    js = j['Image_Text_Coord']
    try:
        file_name = j['Info_name']
    except:
        file_name = ''
    font = 'choser'
    bbox_c = [r for c in js for r in c]
    
    chars = []
    bboxes = []
    for b in bbox_c:
        chars.append(b['label'])
        bboxes.append(b['bbox'])
    return file_name, font, chars, bboxes


def bbox_hangul(path):
    """
        return file_name, font, bbox_char, bboxes
        bbox = [x1, y1, x2, y2]
    """
    j = mmcv.load(path)
    try:
        file_name = j['image']['file_name']
    except:
        file_name = ''
    font = 'modern hangul'
    chars = []
    bboxes = []
    for b in j['text']['word']:
        for bb in b['letter']:
            bx = bb['charbox']
            bbox = [bx[0], bx[1], bx[2]-bx[0], bx[3]-bx[1]]
            chars.append(bb['value'])
            bboxes.append(bbox)
    # [(chars.append(b['value']), bboxes.append(b['charbox'])) for jj in j['text']['word'] for b in jj['letter']]
    return file_name, font, chars, bboxes


def bbox_old_hangul(json_path):

    single_chars = []
    single_bboxes = []
    multi_chars = []
    multi_bboxes = []
    n_single = 0
    n_multi = 0

    j = mmcv.load(json_path)    
    text = j['Text_Coord']
    try:
        file_name = j['Info_name']
    except:
        file_name = ''
    for j in text:   # 1 image, 1 json 의 텍스트
        t = j['annotate']
        
        try:
            b = j['Bbox']
        except:
            b = j['bbox']
        try:
            c = 'U+%04x'.upper() %ord(t)
            single_chars.append(c)
            single_bboxes.append(b)
            n_single += 1
        except:
            o = ['U+%04x'.upper() %ord(c) for c in t]
            uo = ''.join(o)
            multi_chars.append(uo)
            multi_bboxes.append(b)
            n_multi += 1
    
    font = 'old_hangul'        
    chars = single_chars + multi_chars
    bboxes = single_bboxes + multi_bboxes
    
    return file_name, font, chars, bboxes


def bbox_old_hangul_SingleMulti(json_path, printf = True):
    """
        single / multi unicode 
    """
    
    single_chars = []
    single_bboxes = []
    multi_chars = []
    multi_bboxes = []
    n_single = 0
    n_multi = 0
    
    if isinstance(json_path, str):
        j = mmcv.load(json_path)
    elif isinstance(json_path, dict):
        j = json_path        
    text = j['Text_Coord']
    
    for j in text:   # 1 image, 1 json 의 텍스트
        t = j['annotate']
        
        try:
            b = j['Bbox']
        except:
            b = j['bbox']
            
        try:
            c = 'U+%04x'.upper() %ord(t)
            single_chars.append(c)
            single_bboxes.append(b)
            n_single += 1
        except:
            o = ['U+%04x'.upper() %ord(c) for c in t]
            uo = ''.join(o)
            multi_chars.append(uo)
            multi_bboxes.append(b)
            n_multi += 1
            
    total_chars = single_chars + multi_chars
    if printf == True:
        print(f'single char : {len(single_chars)}, {n_single}')
        print(f'multi char  : {len(multi_chars)}, {n_multi}')
        print(f'total char  : {len(total_chars)}')
        
    return single_chars, multi_chars, total_chars


def bbox_japan_xml2json(json_path):

    single_chars = []
    single_bboxes = []
    n_single = 0

    text = mmcv.load(json_path)    
    file_name = os.path.basename(json_path)

    for j in text:   # 1 image, 1 json 의 텍스트
        try:
            c = 'U+%04x'.upper() %ord(j[1])
            single_chars.append(c)
            single_bboxes.append(j[0])
            n_single += 1
        except:
            pass
    
    font = 'japan'        
    return file_name, font, single_chars, single_bboxes


def bbox_parser(json):
    bbox_functions = {}
    bbox_functions['hangser'] = bbox_hangser
    bbox_functions['haser'] = bbox_haser
    bbox_functions['choser'] = bbox_choser
    bbox_functions['hangle_many_OCR'] = bbox_hangul
    bbox_functions['old_hangul'] = bbox_old_hangul
    bbox_functions['japan_ndlocr_xml_2'] = bbox_japan_xml2json

    if json.find('hangser') != -1:
        bbox_fn = bbox_functions['hangser']
    elif json.find('haser') != -1:
        bbox_fn = bbox_functions['haser']
    elif json.find('choser') != -1:
        bbox_fn = bbox_functions['choser']
    elif json.find('hangle_many_OCR') != -1:
        bbox_fn = bbox_functions['hangle_many_OCR']
    elif json.find('old_hangul') != -1:
        bbox_fn = bbox_functions['old_hangul']
    elif json.find('japan_ndlocr_xml_2') != -1:
        bbox_fn = bbox_functions['japan_ndlocr_xml_2']
    file_name, font, chars, bboxes = bbox_fn(json)
    
    return chars, bboxes


def json2image_path_parser(json_path):
    
    if json_path.find('choser') != -1:
        image_path = json_path.replace('label', 'image').replace('json', 'jpg')
    elif json_path.find('hangser') != -1:
        image_path = json_path.replace('label', 'image').replace('json', 'jpg')
    elif json_path.find('haser') != -1:
        image_path = json_path.replace('label', 'image').replace('json', 'jpg')
    elif json_path.find('hangle_many_OCR') != -1:
        image_path = json_path.replace('label', 'image').replace('json', 'jpg')
    elif json_path.find('old_hangul') != -1:
        image_path = json_path.replace('02.라벨링데이터', '01.원천데이터').replace('TL','TS').replace('json', 'jpg')
    elif json_path.find('japan_ndlocr_xml_2') != -1:
        image_path = json_path.replace('label', 'img').replace('json', 'jpg')
    
    return image_path


def image2json_path_parser(image_path):
    
    if image_path.find('choser') != -1:
        json_path = image_path.replace('image', 'label').replace('jpg', 'json')
    elif image_path.find('hangser') != -1:
        json_path = image_path.replace('image', 'label').replace('jpg', 'json')
    elif image_path.find('haser') != -1:
        json_path = image_path.replace('image', 'label').replace('jpg', 'json')
    elif image_path.find('hangle_many_OCR') != -1:
        json_path = image_path.replace('image', 'label').replace('jpg', 'json')
    elif image_path.find('old_hangul') != -1:
        if image_path.find('2021_132.옛한글 문자인식(OCR) 인공지능 학습용 데이터') != -1:
            json_path = image_path.replace('원천데이터', '라벨링데이터').replace('TS','TL').replace('VS', 'VL').replace('jpg', 'json')
        if image_path.find('2022_022.OCR 데이터(옛한글)') != -1:
            json_path = image_path.replace('01.원천데이터', '02.라벨링데이터').replace('TS','TL').replace('VS', 'VL').replace('jpg', 'json')
    
    elif image_path.find('japan_ndlocr_xml_2') != -1:
        json_path = image_path.replace('img', 'label').replace('jpg', 'json')
    
    return json_path


def encode_old_hangul(one_char):
    try:
        c = 'U+%04x'.upper() %ord(one_char)
    except:
        ee = ['U+%04x'.upper() %ord(e) for e in one_char]
        c = ''.join(ee)
    return c 


def decode_old_hangul(encode):
    if isinstance(encode, str):
        c1 = encode.split('U+')
        c2 = [chr(int(c, 16)) for c in c1 if c!='']
        return ''.join(c2)
    elif isinstance(encode, list):
        out = []
        for m in encode:
            c1 = m.split('U+')
            c2 = [chr(int(c, 16)) for c in c1 if c != '']
            out.append(''.join(c2))
        return out
