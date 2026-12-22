"""Two independent dense outputs. Obstacle annotations are rectangles."""
import os

os.environ.setdefault("CUDA_MODULE_LOADING", "LAZY")
import torch
from torch import nn
from torch.nn import functional as F
from torchvision.models import resnet18, ResNet18_Weights


class PathNet(nn.Module):
    def __init__(self, pretrained=False):
        super().__init__()
        base = resnet18(weights=ResNet18_Weights.DEFAULT if pretrained else None)
        self.encoder = nn.ModuleList([
            nn.Sequential(base.conv1, base.bn1, base.relu, base.maxpool, base.layer1),
            base.layer2, base.layer3, base.layer4])
        self.reduce = nn.ModuleList(nn.Conv2d(c, 32, 1) for c in (64,128,256,512))
        self.head = nn.Sequential(nn.Conv2d(128, 64, 3, padding=1, bias=False),
                                  nn.BatchNorm2d(64), nn.ReLU(), nn.Dropout2d(0.1),
                                  nn.Conv2d(64, 2, 1))
        for name, values in [("mean", [.485,.456,.406]), ("std", [.229,.224,.225])]:
            self.register_buffer(name, torch.tensor(values).view(1,3,1,1))

    def forward(self, rgb):
        size = rgb.shape[-2:]
        x = (rgb-self.mean)/self.std
        features = []
        for layer, projection in zip(self.encoder, self.reduce):
            x = layer(x)
            y = projection(x)
            if features:
                y = F.interpolate(y, features[0].shape[-2:], mode="bilinear", align_corners=False)
            features.append(y)
        return F.interpolate(self.head(torch.cat(features, 1)), size,
                             mode="bilinear", align_corners=False)
