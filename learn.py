"""Train, select on validation, then evaluate once on a separate video split."""
import argparse
import json
from time import perf_counter

import numpy as np
import os

os.environ.setdefault("CUDA_MODULE_LOADING", "LAZY")
import torch
from torch.nn import functional as F

from prepare import CACHE, DATA, H, W
from src.segmentation import PathNet

MODEL = DATA/"model"
LABELS = ("free_space", "box_region")


def load(split, device):
    with np.load(CACHE/f"{split}.npz") as f:
        x = torch.from_numpy(f["rgb"]).to(device).permute(0,3,1,2)
        y = torch.from_numpy(f["target"]).to(device)
        return x, y, f["videos"]


def counts(pred, target):
    a, b = pred.bool(), target.bool()
    return torch.stack([(a & b).sum((2,3)), (a & ~b).sum((2,3)), (~a & b).sum((2,3))], -1)


def metrics(data):
    result = {}
    for label, (tp, fp, fn) in zip(LABELS, data.sum(0).tolist()):
        def ratio(num, denom):
            return round(num/denom, 6) if denom else None
        result[label] = dict(iou=ratio(tp,tp+fp+fn), precision=ratio(tp,tp+fp),
                             recall=ratio(tp,tp+fn), f1=ratio(2*tp,2*tp+fp+fn))
    return result


@torch.inference_mode()
def evaluate(net, sample, prior=None):
    x, y, videos = sample
    if net is not None:
        net.eval()
    groups = []
    for i in range(0,len(x),32):
        truth = y[i:i+32]
        pred = prior.expand_as(truth) if net is None else net(x[i:i+32].float()/255) >= 0
        groups.append(counts(pred, truth))
    data = torch.cat(groups).cpu().numpy()
    return dict(images=len(x), pixels=metrics(data), videos=[
        dict(images=int((videos == video).sum()), pixels=metrics(data[videos == video]))
        for video in sorted(set(videos))])


def save(name, result):
    (MODEL/name).write_text(json.dumps(result, indent=2)+"\n", encoding="utf8")


def fit(train, val, epochs, device, pretrained):
    torch.manual_seed(411)
    x, y, _ = train
    net = PathNet(pretrained).to(device, memory_format=torch.channels_last)
    groups = [dict(params=net.encoder.parameters(), lr=0.0002 if pretrained else 0.001),
              dict(params=net.reduce.parameters()), dict(params=net.head.parameters())]
    optimizer = torch.optim.AdamW(groups, lr=.002, weight_decay=.01)
    scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(optimizer, epochs)
    scaler = torch.amp.GradScaler("cuda")
    history = []
    save("training.json",dict(seed=411, epochs=epochs, batch_size=32,
                              pretrained=pretrained, torch=str(torch.__version__),
                              cuda=torch.version.cuda, gpu=torch.cuda.get_device_name(),
                              input_hw=[H,W], selection="mean validation IoU"))
    best = -1
    for epoch in range(1,epochs+1):
        start = perf_counter()
        net.train()
        for ids in torch.randperm(len(x), device=device).split(32):
            rgb, target = x[ids].float()/255, y[ids].float()
            if torch.rand(()).item() < .5:
                rgb, target = rgb.flip(3), target.flip(3)
            gain = torch.rand((len(ids),1,1,1), device=device)*.4+.8
            optimizer.zero_grad(set_to_none=True)
            with torch.autocast("cuda", dtype=torch.float16):
                logits = net((rgb*gain).clamp(0,1))
                bce = F.binary_cross_entropy_with_logits(logits, target)
            prob = logits.float().sigmoid()
            dims = (0,2,3)
            dice = (2*(prob*target).sum(dims)+1)/(prob.sum(dims)+target.sum(dims)+1)
            loss = bce + 1-dice.mean()
            scaler.scale(loss).backward()
            scaler.step(optimizer)
            scaler.update()
        scheduler.step()
        metrics_val = evaluate(net, val)["pixels"]
        score = sum(v["iou"] for v in metrics_val.values())/2
        record = dict(epoch=epoch, seconds=round(perf_counter()-start,2),
                      validation=metrics_val, mean_iou=score)
        print(record, flush=True)
        history.append(record)
        if score > best:
            best = score
            torch.save(dict(state=net.state_dict(), epoch=epoch, dimensions=(H,W),
                            validation=metrics_val, pretrained=pretrained), MODEL/"best.pt")
        save("history.json",history)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("baseline","train","test"))
    parser.add_argument("--epochs", type=int, default=15)
    parser.add_argument("--scratch", action="store_true")
    args = parser.parse_args()
    MODEL.mkdir(exist_ok=True)
    device = "cuda" if torch.cuda.is_available() else "cpu"
    if args.mode == "train" and device != "cuda":
        parser.error("CUDA required for this training configuration.")
    if device == "cuda":
        print(torch.cuda.get_device_name(), flush=True)
        torch.empty(1, device="cuda")
    if args.epochs < 1:
        parser.error("Use at least one epoch.")
    train = load("train",device)
    if args.mode == "train":
        fit(train, load("val",device), args.epochs, device, not args.scratch)
        return
    prior = train[1].float().mean(0) >= .5
    split = "val" if args.mode == "baseline" else "test"
    sample = load(split,device)
    report = dict(position_prior=evaluate(None, sample, prior))
    if split == "test":
        checkpoint = torch.load(MODEL/"best.pt", weights_only=True, map_location=device)
        net = PathNet().to(device)
        net.load_state_dict(checkpoint["state"])
        report.update(epoch=checkpoint["epoch"], model=evaluate(net,sample))
    save(split+".json",report)
    print({k:v["pixels"] for k,v in report.items() if isinstance(v,dict)})


if __name__ == "__main__":
    main()
