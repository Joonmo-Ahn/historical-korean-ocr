# Training and validation loops of the old Hangul recognizer.
# Origin: trainer.py stored next to the checkpoints of the deployed old Hangul recognizer
# Changes with respect to the origin: none.
#
from tqdm import tqdm
import torch
import numpy as np
import cv2
import json
import os


def trainerCNN(cfg, train_loader, valid_loader):
    steps = 0
    loss_epoch = []
    acc_epoch = []
    train_loss = []
    train_acc = []
    valid_loss = []
    valid_acc = []
    total_results = {}
    
    cfg.model.to(cfg.device)
    for epoch in range(1, cfg.epochs + 1):
        pbar = tqdm(train_loader, desc = 'Epoch: [%d]/[%d]'.format(epoch+1, cfg.epochs), leave = True)
        cfg.model.train()
        temp_acc = []
        temp_loss = []
        
        for batch_nb, loader in enumerate(pbar):                 
            imgs = loader['img'].to(cfg.device)
            labels = loader['label']          # unicode
            labels = torch.LongTensor(labels).to(cfg.device)
            
            output = cfg.model(imgs)
            
            cfg.optimizer.zero_grad()
            loss = cfg.loss_fn(output, labels)
            loss.backward()
            cfg.optimizer.step()
            
            if cfg.train_scheduler_ON is True:
                cfg.train_scheduler(train_loader).step()
            
            argmax = torch.argmax(output, dim = 1)
            running_acc = sum(argmax == labels) / len(labels)
            
            temp_acc.append(running_acc.item())
            temp_loss.append(loss.item())
            
            pbar_dict = {'train_loss': loss.item(), 'train_acc': running_acc.item()}
            pbar.set_postfix(pbar_dict)
            pbar.set_description(desc = f'Epoch {epoch}/{cfg.epochs}')
            
            if steps % 100 == 0:
                train_loss.append(loss.item())
                train_acc.append(running_acc.item())
                js = {'Epochs': epoch, 'Steps': steps, 'train_loss': loss.item(), 'train_acc': running_acc.item()}
                js_file = os.path.join(cfg.checkpoint_save_path, 'result.json')
                with open(js_file, 'a') as f:
                    json.dump(js, f)
                    f.write('\n')
            steps += 1
   
        loss_epoch.append(np.mean(temp_acc))
        acc_epoch.append(np.mean(temp_loss))
            
        #########################    Validation    #######################################
        cfg.epoch = epoch    
        valid_loss_mean, valid_acc_mean = validCNN(cfg, valid_loader)
        
        if cfg.valid_scheduler_ON is True:
            cfg.valid_scheduler.step(valid_loss_mean)
        
        valid_acc.append(valid_acc_mean)
        valid_loss.append(valid_loss_mean)
        ##################################################################################
        print()
        print(f'Train loss {np.mean(temp_loss):.5f} | Valid loss {valid_loss_mean:.5f} | Train acc {np.mean(temp_acc):.5f} | Valid acc {valid_acc_mean:.5f}')
        print()
        vs = {'Train loss': np.mean(temp_loss), 'Valid loss': valid_loss_mean, 'Train acc': np.mean(temp_acc), 'Valid acc': valid_acc_mean}
        
        with open(js_file, 'a') as f:
            json.dump(vs, f)
            f.write('\n')
    
        checkpoint_save_path = cfg.save_root
        torch.save({
            'epoch': epoch,
            'model_state_dict': cfg.model.state_dict(),
            'optimizer_state_dict': cfg.optimizer.state_dict(),
            'class': cfg.classes
            },
                   checkpoint_save_path(epoch))
        print(f'==========Save checkpoint : {checkpoint_save_path(epoch)}')
        
        total_results.update({'epoch': epoch, 'train loss': train_loss, 'train acc': train_acc, 'valid loss': valid_loss, 'valid acc': valid_acc})    
    return total_results





def validCNN(cfg, valid_loader):
    cfg.model.eval()

    with torch.no_grad():
        temp_acc = []
        temp_loss = []
    
        pbar = tqdm(valid_loader, desc = 'Epoch: [%d]/[%d]'.format(cfg.epoch+1, cfg.epochs), leave = True)
        for batch_nb, loader in enumerate(pbar):
            imgs = loader['img'].to(cfg.device)
            labels = loader['label']          # unicode
            labels = torch.LongTensor(labels).to(cfg.device)
            
            output = cfg.model(imgs)
            loss = cfg.loss_fn(output, labels)
            
            argmax = torch.argmax(output, dim = 1)
            running_acc = sum(argmax==labels)/len(labels)
            
            temp_acc.append(running_acc.item())
            temp_loss.append(loss.item())
            
            pbar_dict = {'valid_loss': loss.item(), 'valid_acc': running_acc.item()}
            pbar.set_postfix(pbar_dict)
            pbar.set_description(desc = f'Valid {cfg.epoch}/{cfg.epochs}')
            
    return np.mean(temp_loss), np.mean(temp_acc)
