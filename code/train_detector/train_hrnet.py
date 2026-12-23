# Training script of the old Hangul detector (Section 3.3, Table S1).
# Origin: train_hrnet.py stored next to the checkpoints of the deployed old Hangul detector
# Changes with respect to the origin: server paths -> OCR_DATA_ROOT; configuration file -> configs/ of this folder; the folder of the label parsers -> this folder; commented-out lines that held server paths removed.
#
import os
OCR_DATA_ROOT = os.environ.get("OCR_DATA_ROOT", "data")   # root of the training material and of the checkpoints (not part of this repository)
import pickle
import os
import sys
import mmcv
from tqdm import tqdm
import numpy as np
from mmdet.datasets.builder import DATASETS
from mmdet.datasets.custom import CustomDataset
import cv2
import torch
import shutil
# torch.autograd.set_detect_anomaly(True)  # 학습시 nan 에러 문 출력
sys.path.append(os.path.dirname(os.path.abspath(__file__)))   # functions/bbox.py of this folder
from functions.bbox import bbox_parser, image2json_path_parser
# 데이터를 따로 옮기거나 합치지 않고, 위의 두 파서를 사용한다.


class_path = '/one_class.p'
classes = {0: '1'}    # Only 1 class for bbox

@DATASETS.register_module(force=True)
class MiddleTinyDatasetCode(CustomDataset): 
    
    CLASSES = classes 
    def load_annotations(self, ann_file):                
        
        cat2label = {k: i for i, k in self.CLASSES.items()}
        image_list = mmcv.list_from_file(self.ann_file)
        data_infos = []
        no_files = []
        for image_id in tqdm(image_list, total = len(image_list)):
            # filename = f'{self.img_prefix}/{image_id}.jpg'
            # image = mmcv.imread(filename)
            # image = cv2.resize(image_, dsize=(0,0), fx=0.4, fy=0.4, interpolation=cv2.INTER_LINEAR)
            label_path = image2json_path_parser(image_id)
            image = mmcv.imread(image_id)

            height, width = image.shape[:2]    
            data_info = dict(filename = image_id, width=width, height=height)    # jpeg
            # label_prefix = self.img_prefix.replace('images', 'labels') # load annotations
            # ann = mmcv.load(os.path.join(label_prefix, f'{image_id}.json'))
            # ann = mmcv.load(label_path)
            try:
                ann = bbox_parser(label_path)
            except:
                print('='*100)
                print(image_id)
                print(label_path)
            char_list = ann[0]
            bbox_list = ann[1]
            bbox_chars = ['1' for c in char_list]
            bboxes=[[round(d[0]),
                     round(d[1]),
                     round(d[0] + d[2]),
                     round(d[1] + d[3])] 
                    for d in bbox_list]
            
            gt_bboxes = []
            gt_labels = []
            gt_bboxes_ignore = []
            gt_labels_ignore = []
    
            for bbox_name, bbox in zip(bbox_chars, bboxes):
                try:
                    gt_labels.append(cat2label[bbox_name])   # 문자에 해당하는 넘버를 저장한다.
                    gt_bboxes.append(bbox)
                except:
                    gt_labels_ignore.append(-1)
                    gt_bboxes_ignore.append(bbox)

            data_anno = dict(
                bboxes=np.array(gt_bboxes, dtype=np.float32).reshape(-1, 4),
                labels=np.array(gt_labels, dtype= np.int64),
                bboxes_ignore=np.array(gt_bboxes_ignore, dtype=np.float32).reshape(-1, 4),
                labels_ignore=np.array(gt_labels_ignore, dtype=np.int64))
            
            data_info.update(ann=data_anno)
            data_infos.append(data_info)
            
        print(f'No files {len(no_files)}')
        return data_infos


from mmdet.apis import set_random_seed
from mmcv import Config
# cfg = Config.fromfile('./mmdetection/configs/faster_rcnn/faster_rcnn_r50_caffe_fpn_mstrain_3x_coco.py')
cfg = Config.fromfile(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'configs', 'cascade_rcnn_hrnetv2p_w32_24e', 'cascade_rcnn_hrnetv2p_w32_20e_coco.py'))

"""데이터 및 ann 경로 설정"""
def config(cfg):    
    # cfg.model.pretrained = None
    cfg.dataset_type = 'MiddleTinyDatasetCode'
    
    
    """ 실제 학습 root """
    cfg.data_root = OCR_DATA_ROOT + '/data'
    
    # train_dir = '/train/images_binary_ori'
    # train_text = '/train/train_images_binary_ori20000'
    # train_img_prefix = cfg.data_root + train_dir
    # train_ann_file = cfg.data_root + train_text + '.txt'
    train_ann_file = OCR_DATA_ROOT + '/data/experiment/bbox/haser_hangser_choser_old/train_old_hangul.txt'
    # val_img_prefix = cfg.data_root + '/valid/images'
    # val_ann_file = cfg.data_root + '/valid/valid.txt'    
    val_ann_file = OCR_DATA_ROOT + '/data/experiment/bbox/haser_hangser_choser_old/valid_old_hangul.txt'
    """ 설정 """    
    cfg.data.train.type = 'MiddleTinyDatasetCode'
    cfg.data.train.data_root = cfg.data_root
    cfg.data.train.ann_file = train_ann_file
    # cfg.data.train.img_prefix = train_img_prefix
    # cfg.data.train.classes = classes

    cfg.data.val.type = 'MiddleTinyDatasetCode'
    cfg.data.val.data_root = cfg.data_root
    cfg.data.val.ann_file = val_ann_file
    # cfg.data.val.img_prefix = val_img_prefix
    
    cfg.data.test.type = 'MiddleTinyDatasetCode'
    cfg.data.test.data_root = cfg.data_root
    cfg.data.test.ann_file = train_ann_file
    # cfg.data.test.img_prefix = train_img_prefix
    # cfg.data.test.classes = classes
    # cfg.data.val.classes = classes
    # cfg.model.roi_head.bbox_head.num_classes = 5759   # 546 : hanza sample    3

    """학습에 사용할 모델 가중치 이름들 """
    #                                                                    /cascade_rcnn_r50_fpn_1x_coco_20200316-3dc56deb.pth'
    #                                                                    /cascade_mask_rcnn_hrnetv2p_w32_20e_20190810-76f61cd0.pth'
    
    """학습에 사용할 가중치 : 확장 메모리에 저장"""
    cfg.load_from = OCR_DATA_ROOT + '/train/default_checkpoints/cascade_rcnn_hrnetv2p_w32.pth'
    
    """학습 파라메터"""
    # The original learning rate (LR) is set for 8-GPU training.
    # We divide it by 8 since we only use one GPU.
    log_dir = OCR_DATA_ROOT + '/train/old_hangul/logs'
    cfg.model.pretrained = None
    cfg.optimizer.lr = 0.02/16
    cfg.optimizer.type = 'SGD'
    cfg.log_config.interval = 100
    rpn = 1500
    
    # lr_config = dict(policy='step',
    #                  warmup='linear',
    #                  warmup_iters=500,
    #                  warmup_ratio=1.0/3, #0.001,
    #                  step=[8, 11])
    # optimizer_config = dict(grad_clip=dict(max_norm=35, norm_type=2)) #dict(grad_clip=None)  # AdamW 은 momentum

    cfg.lr_config.step = [8, 11]
    cfg.train_pipeline[2].img_scale = [(1333, 800), (1280, 1280), (1280, 800), (1152, 1152), (1024, 1024)]

    # cfg.optimizer.weight_decay=0.0001
    cfg.lr_config.warmup = None
    # Change the evaluation metric since we use customized dataset.
    cfg.evaluation.metric = 'mAP' 
    # We can set the evaluation interval to reduce the evaluation times
    cfg.evaluation.interval = 1
    # We can set the checkpoint saving interval to reduce the storage cost
    cfg.checkpoint_config.interval = 1
    
    cfg.model.train_cfg.rpn_proposal.nms_pre = rpn
    cfg.model.train_cfg.rpn_proposal.max_per_img = rpn
    cfg.model.train_cfg.rpn_proposal.max_num = rpn
    
    
    """Work directory"""
    class_name = class_path.split('/')[-1].split('.')[0]
    print(f'class_name : {class_name}')
    cfg.work_dir = log_dir + '/one_class_old_hangul_choser_haser_hangser_HRNet_lr{}_policy8_11_rpn{}_{}{}_{}_0115_1'.format(
        cfg.optimizer.lr,
        rpn,
        class_name,
        len(classes), 
        train_ann_file.split('/')[-1].split('.')[0])
    # Set seed thus the results are more reproducible
    cfg.seed = 42
    set_random_seed(0, deterministic=False)
    cfg.gpu_ids = range(1, 2)
    cfg.device = 'cuda'
    cfg.samples_per_gpu = 2                # default = 2   # cascade mask rcnn hrnetw32 = 1
    cfg.data.workers_per_gpu = 2           # default = 2
    cfg.runner.max_epochs = 60
    
    num_of_classes = len(classes)
    cfg.model.roi_head.bbox_head[0].num_classes = num_of_classes
    cfg.model.roi_head.bbox_head[1].num_classes = num_of_classes
    cfg.model.roi_head.bbox_head[2].num_classes = num_of_classes
    
    """텐서보드"""
    # We can also use tensorboard to log the training process
    cfg.log_config.hooks = [
        dict(type='TextLoggerHook'),
        dict(type='TensorboardLoggerHook')]
    return cfg



def main(cfg, py_module=None):
    from mmdet.datasets import build_dataset
    from mmdet.models import build_detector
    from mmdet.apis import train_detector
    # Build dataset
    datasets = [build_dataset(cfg.data.train)]
    # Build the detector
    model = build_detector(cfg.model)
    # Add an attribute for visualization convenience
    model.CLASSES = datasets[0].CLASSES
    #create work_dir
    os.system('rm -r {}'.format(cfg.work_dir))
    mmcv.mkdir_or_exist(os.path.abspath(cfg.work_dir))
    
    if py_module != None:
        shutil.copy(py_module, cfg.work_dir)
        print(f'save {py_module} in {cfg.work_dir}')
    
    train_detector(model, datasets, cfg, distributed=False, validate=True)





if __name__=='__main__':
    
    py_module = os.path.abspath(__file__)   
    cfgs = config(cfg)
    main(cfg = cfgs, py_module = py_module)
