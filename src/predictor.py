"""Inference for locally trained M11 checkpoints."""
from .segmentation import PathNet
import torch
from torch.nn import functional as F


class Predictor:
    """Map native RGB frames to free-space and obstacle-region scores."""
    def __init__(self, checkpoint, device=None):
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        saved = torch.load(checkpoint, weights_only=True, map_location="cpu")
        self.size = tuple(saved["dimensions"])
        self.model = PathNet()
        self.model.load_state_dict(saved["state"])
        self.model.to(self.device).eval()
        self.epoch = saved["epoch"]

    @torch.inference_mode()
    def __call__(self, rgb):
        import cv2
        h, w = self.size
        small = cv2.resize(rgb, (w,h), interpolation=cv2.INTER_AREA)
        x = torch.from_numpy(small).permute(2,0,1).unsqueeze(0).to(self.device)
        prob = self.model(x.float()/255).sigmoid()
        return F.interpolate(prob, rgb.shape[:2], mode="bilinear", align_corners=False)[0].cpu().numpy()

    def support(self, rgb):
        floor, obstacle = self(rgb)
        return (floor >= .5) & (obstacle < .5)
