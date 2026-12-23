# Training and validation loops of the Kuk-Hanmun recognizer (trainerCNN, validCNN).
# Origin: modules.py stored next to the checkpoints of the deployed Kuk-Hanmun recognizer
# Changes with respect to the origin: the folder of the 2024 training code -> a placeholder name.
#
import re
from textdistance import levenshtein as lev
from tqdm import tqdm
from collections import OrderedDict
import torch

import sys
sys.path.append('intergrate_v1.0/functions')   # folder of the 2024 training code (utils.py): not preserved, see code/README.md
from utils import Converter, Evaluator, AvgMetric
import numpy as np
import cv2
import json, os



def trainer(cfg, train_loader, valid_loader):
    steps = 0
    avg_loss = AvgMetric('loss')
    avg_acc = AvgMetric('acc')
    
    loss_steps = []
    ca_steps = []
    valid_loss = []
    valid_ca = []
    total_results = {}
    
    for epoch in range(1, cfg.epochs + 1):    
        pbar = tqdm(train_loader, desc = 'Epoch: [%d]/[%d]'.format(epoch+1, cfg.epochs), leave = True)
        cfg.model.train()
        temp_acc = []
        temp_loss = []
        
        for batch_nb, loader in enumerate(pbar):                 
            imgs = loader['img'].to(cfg.device)
            labels = loader['label']          # unicode
            output = cfg.model(imgs)
            logits = torch.nn.functional.log_softmax(output, dim = 2)
    
            logits = logits.cpu()
            cfg.optimizer.zero_grad()
            loss = cfg.loss_fn(output, labels)
            loss.backward()
            cfg.optimizer.step()
            cfg.scheduler.step()

            probs, preds = logits.max(dim = 2)                  #  => [T, B],  [T, B]
            preds = preds.transpose(1,0).contiguous().view(-1)  #  [T, B] => [B, T] => [B*T]
            words = convert.decode(preds, pred_size, raw = False)
            
            char_acc = AvgMetric('char_acc')
            for word,label in zip(words, labels):
                ca = eval.char_acc([word, label])
                char_acc.update(ca)
    
            pbar_dict = {'train_loss': loss.item(), 'train_ca': char_acc.mean()}
            pbar.set_postfix(pbar_dict)
            pbar.set_description(desc = f'Epoch {epoch}/{cfg.epochs}')
            
            temp_acc.append(char_acc.mean())
            temp_loss.append(loss.item())
            
            if steps%10 == 0:
                js = {'Epochs': epoch, 'Steps': steps, 'train_loss': loss.item(), 'train_acc': char_acc.mean()}
                js_file = os.path.join(cfg.log_save_dir, 'result.json')
                # with open(js_file, 'a') as f:
                #     data = json.load(f)
                #     data.update(js)
                with open(js_file, 'a') as f:
                    json.dump(js, f)
                    f.write('\n')
            steps += 1
   
            
        loss_steps.append(np.mean(temp_acc))
        ca_steps.append(np.mean(temp_loss))
            
        #########################    Validation    #######################################    
        valid_loss_mean, valid_char_acc_mean = validation(cfg, valid_loader)
        valid_ca.append(valid_char_acc_mean)
        valid_loss.append(valid_loss_mean)
        ##################################################################################
        print()
        print(f'Train loss {np.mean(temp_loss):.5f} | Valid loss {valid_loss_mean:.5f} | Train acc {np.mean(temp_acc):.5f} | Valid acc {valid_char_acc_mean:.5f}')
        print()
        vs = {'Train loss': np.mean(temp_loss), 'Valid loss': valid_loss_mean, 'Train acc': np.mean(temp_acc), 'Valid acc': valid_char_acc_mean}
        
        
        with open(js_file, 'a') as f:
            json.dump(vs, f)
            f.write('\n')
    
        checkpoint_save_path = cfg.checkpoint_save_path
        torch.save({
            'epoch': epoch,
            'model_state_dict': cfg.model.state_dict(),
            'optimizer_state_dict': cfg.optimizer.state_dict()
            },
                checkpoint_save_path(epoch))
        print(f'==========Save checkpoint : {checkpoint_save_path(epoch)}')
        
        total_results.update({'epoch': epoch, 'train loss': loss_steps, 'train acc': ca_steps, 'valid loss': valid_loss, 'valid acc': valid_ca})    
    return total_results



def validation(cfg, valid_loader):
    cfg.model.eval()
    valid_ls = AvgMetric('valid_loss')
    valid_char_acc = AvgMetric('char_acc')
    temp_vacc = []
    temp_vloss = []
    eval = Evaluator()

    with torch.no_grad():
        pbar = tqdm(valid_loader, desc = 'Epoch: [%d]/[%d]'.format(epoch+1, cfg.epochs), leave = True)
        for batch_nb, loader in enumerate(pbar):       
            
            imgs = loader['img'].to(cfg.device)
            labels = loader['label']
            output = cfg.model(imgs)
            logits = torch.nn.functional.log_softmax(output, dim = 2)
            T, B, H = logits.size()
            pred_size = torch.IntTensor([T for i in range(B)])
            
            targets, target_length = cfg.convert.encode(labels)
            logits = logits.cpu()
            
            loss = cfg.ctc_loss(logits, targets, pred_size, target_length)

            vchar_acc = AvgMetric('char_acc')
            probs, preds = logits.max(dim = 2)                  #  => [T, B],  [T, B]
            preds = preds.transpose(1,0).contiguous().view(-1)  #  [T, B] => [B, T] => [B*T]
            words = cfg.convert.decode(preds, pred_size, raw = False)
            for word,label in zip(words, labels):
                ca = eval.char_acc([word, label])
                vchar_acc.update(ca)
            # ca = eval.char_acc([word, label])
            temp_vacc.append(vchar_acc.mean())
            temp_vloss.append(loss.item())

            valid_char_acc.update(vchar_acc.mean())
            valid_ls.update(loss.item())
            
            pbar_dict = {'valid_loss': loss.item(), 'valid_ca': vchar_acc.mean()}
            pbar.set_postfix(pbar_dict)
            pbar.set_description(desc = f"Valid {epoch}/{cfg.epochs}")

    
    return valid_ls.mean(), valid_char_acc.mean()




def batch_infer(cfg, data, label_on = True):
    cfg.model.eval()
    convert = Converter(cfg.alphabet)
    eval = Evaluator()
    labels_total, predictions, images = [], [], []
    
    word_acc = AvgMetric('test_word_acc')
    char_acc = AvgMetric('test_char_acc')
    valid_ls= AvgMetric('test_char_loss')
    n_img = 0

    with torch.no_grad():
        for i, batch in enumerate(tqdm(data, total = len(data))):     
            
            imgs = batch['img'].to(cfg.device)
            if batch.get('label') != None:
                labels = batch['label']
            else:
                labels = [[]] * len(imgs)
            output = cfg.model(imgs)
            logits = torch.nn.functional.log_softmax(output, dim = 2)
            T, B, H = logits.size()
            logits = logits.cpu()
            pred_size = torch.IntTensor([T for i in range(B)])
            
            probs, preds = logits.max(dim = 2)                  #  => [T, B],  [T, B]
            preds = preds.transpose(1,0).contiguous().view(-1)  #  [T, B] => [B, T] => [B*T]
            words = convert.decode(preds, pred_size, raw = False)
            
            if len(data) == 1:
                word_acc = AvgMetric('word_acc')
                char_acc = AvgMetric('char_acc')
                for word, label in zip(words, labels):
                    ca = eval.char_acc([word, label])
                    wa = eval.words_acc([word, label])
                    word_acc.update(wa)
                    char_acc.update(ca)
                
                predictions = words
                if batch.get('label') != None:
                    labels_total = labels
                # ca = eval.char_acc([words, labels])
                # wa = eval.words_acc([words, labels])
            else:
                word_acc = AvgMetric('word_acc')
                char_acc = AvgMetric('char_acc')
                ca = eval.char_acc([words, labels])
                wa = eval.words_acc([words, labels])
                word_acc.update(wa)
                char_acc.update(ca)
                    
                predictions.extend(words)
                if batch.get('label') != None:
                    labels_total.extend(labels)
            img = [i for i in imgs.cpu()]
            images.extend(img)
            
            n_img += len(img)

    print(f'Test images: {n_img:,}, Character accuracy: {char_acc.mean():.4f}')
    if batch.get('label') != None:
        return images, labels_total, predictions
    if batch.get('label') == None:
        return images, [], predictions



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
            cfg.train_scheduler(train_loader).step()
            
            argmax = torch.argmax(output, dim = 1)
            running_acc = sum(argmax==labels)/len(labels)
            
            temp_acc.append(running_acc.item())
            temp_loss.append(loss.item())
            
            pbar_dict = {'train_loss': loss.item(), 'train_acc': running_acc.item()}
            pbar.set_postfix(pbar_dict)
            pbar.set_description(desc = f'Epoch {epoch}/{cfg.epochs}')
            
            if steps%100 == 0:
                train_loss.append(loss.item())
                train_acc.append(running_acc.item())
                js = {'Epochs': epoch, 'Steps': steps, 'train_loss': loss.item(), 'train_acc': running_acc.item()}
                js_file = os.path.join(cfg.save_root, 'result.json')
                with open(js_file, 'a') as f:
                    json.dump(js, f)
                    f.write('\n')
            steps += 1
   
            
        loss_epoch.append(np.mean(temp_acc))
        acc_epoch.append(np.mean(temp_loss))
            
        #########################    Validation    #######################################
        cfg.epoch = epoch    
        valid_loss_mean, valid_acc_mean = validCNN(cfg, valid_loader)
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
    
        checkpoint_save_path = cfg.check_save_path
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
            
            cfg.optimizer.zero_grad()
            loss = cfg.loss_fn(output, labels)
            
            argmax = torch.argmax(output, dim = 1)
            running_acc = sum(argmax==labels)/len(labels)
            
            temp_acc.append(running_acc.item())
            temp_loss.append(loss.item())
            
            pbar_dict = {'valid_loss': loss.item(), 'valid_acc': running_acc.item()}
            pbar.set_postfix(pbar_dict)
            pbar.set_description(desc = f'Valid {cfg.epoch}/{cfg.epochs}')
            
    return np.mean(temp_loss), np.mean(temp_acc)



def inferCNN(cfg, data_loader):
    cfg.model.eval()

    with torch.no_grad():
        temp_acc = []
        temp_loss = []
    
        pbar = tqdm(data_loader, desc = 'Epoch: [%d]/[%d]'.format(cfg.epoch+1, cfg.epochs), leave = True)
        for batch_nb, loader in enumerate(pbar):
            imgs = loader['img'].to(cfg.device)
            if loader.get('label') != None:
                labels = loader['label']          # unicode
                labels = torch.LongTensor(labels).to(cfg.device)
                output = cfg.model(imgs)
                
                argmax = torch.argmax(output, dim = 1)
                running_acc = sum(argmax==labels)/len(labels)
                
                temp_acc.append(running_acc.item())
                temp_loss.append(loss.item())
                
                pbar_dict = {'infer_acc': running_acc.item()}
                pbar.set_postfix(pbar_dict)
                pbar.set_description(desc = f'Infer {batch_nb}')
            
            else:
                labels = [[]] * len(imgs)
            labels = loader['label']          # unicode
            labels = torch.LongTensor(labels).to(cfg.device)
            
            output = cfg.model(imgs)
            
            cfg.optimizer.zero_grad()
            loss = cfg.loss_fn(output, labels)
            
            argmax = torch.argmax(output, dim = 1)
            running_acc = sum(argmax==labels)/len(labels)
            
            temp_acc.append(running_acc.item())
            temp_loss.append(loss.item())
            
            pbar_dict = {'valid_loss': loss.item(), 'valid_acc': running_acc.item()}
            pbar.set_postfix(pbar_dict)
            pbar.set_description(desc = f'Valid {cfg.epoch}/{cfg.epochs}')
            
    return np.mean(temp_loss), np.mean(temp_acc)
