# Wrappers that replace the last layer of the backbone by a layer with one output per class.
# Origin: models/cnn.py of the code folder of the service (copy of 2025-02-19)
# Changes with respect to the origin: none.
#
import torch
import timm



class CNN_Model(torch.nn.Module):
    def __init__(self, backbone, nClasses):
        super().__init__()
        self.backbone = backbone
        self.backbone.classifier = torch.nn.Linear(backbone.classifier.in_features, nClasses)
    def forward(self, x):
        return self.backbone(x)
    
class CNN_Resnet(torch.nn.Module):
    def __init__(self, backbone, nClasses):
        super().__init__()
        self.backbone = backbone
        self.backbone.fc = torch.nn.Linear(backbone.fc.in_features, nClasses)
    def forward(self, x):
        return self.backbone(x)
    
    
class ResnetCNN_kukhanmun(torch.nn.Module):
    def __init__(self, cfg):
        super().__init__()
        self.resnet = cfg.backbone
        self.resnet.fc = torch.nn.Linear(2048, cfg.nClasses)
    def forward(self, x):
        output = self.resnet(x)
        return output
