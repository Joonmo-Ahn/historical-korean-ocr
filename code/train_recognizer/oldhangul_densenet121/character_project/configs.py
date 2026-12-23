# Field list of the configuration object.
# Origin: character_project/configs.py of the code folder of the service (copy of 2025-02-19)
# Changes with respect to the origin: none.
#
import torch

class Config:
    nChannels: int
    resize: list
    mean: tuple
    std: tuple
    num_workers: int
    train_batch_size: int
    valid_batch_size: int
    train_scheduler: torch.nn.functional
    valid_scheduler: torch.nn.functional
    train_scheduler_ON: bool
    valid_scheduler_ON: bool
    
    epoch: int
    epochs: int
    lr: float
    device: int
    optimizer: torch.nn.Module
    loss_fn: torch.nn.functional
    model: torch.nn.functional
    backbone: torch.nn.functional
    
    classes: list
    nClasses: int
    class_path: str
    save_root: str
    checkpoint_save_path: str
    train_name_path: str
    valid_name_path: str
    checkpoint_path: str
    
    checkpoint_kukhanmun: str
    
    use_partial_data: bool
    n_train: int
    n_valid: int
