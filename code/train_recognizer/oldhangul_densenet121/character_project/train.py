# Entry script of the training of the old Hangul recognizer.
# Origin: character_project/train.py of the code folder of the service (copy of 2025-02-19)
# Changes with respect to the origin: the folder of the code -> the folder above this file.
#
import sys
import os
import subprocess
import shutil

sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from functions.dataset import dataloader
from models import cnn
from modules.trainer import trainerCNN
from character_project.configs_train import cfg





if __name__ == "__main__":
    if os.path.isdir(cfg.checkpoint_save_path):
        shutil.rmtree(cfg.checkpoint_save_path)
        print(f'There is alreay {cfg.checkpoint_save_path}')
        print(f'Delete and New make {cfg.checkpoint_save_path}')
        os.makedirs(cfg.checkpoint_save_path)
    else:
        print(f'New make {cfg.checkpoint_save_path}')
        os.makedirs(cfg.checkpoint_save_path)
    
    train_loader, valid_loader = dataloader(cfg)        
    module_1 = os.path.join(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'), 'modules', 'trainer.py')
    module_2 = os.path.join(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'), 'functions', 'dataset.py')
    module_3 = os.path.join(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'), 'character_project', 'configs_train.py')
    module_paths = [module_1, module_2, module_3]
    
    for module_path in module_paths:
        module_name = os.path.basename(module_path)
        module_save = os.path.join(cfg.checkpoint_save_path, f'{module_name}')
        
        with open(module_save, 'w') as f:
            out = subprocess.run([f'cat {module_path}'], capture_output=True, shell=True, text=True)
            f.write(out.stdout)
        
    print('resize: ', cfg.resize)
    infer_model = trainerCNN(cfg, train_loader, valid_loader)
