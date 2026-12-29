"""M17 offline visual classification. Keep image-level data outside Git."""
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
import csv
import hashlib
import json
import os

import cv2
import numpy as np

from prepare import CACHE, DATA, H, SOURCE, SPLITS, W

os.environ.setdefault("CUDA_MODULE_LOADING", "LAZY")
OUT = DATA.parent / "results/m17"
DOC = DATA.parent / "docs/m17"


def save(name, value):
    OUT.mkdir(parents=True, exist_ok=True)
    text = json.dumps(value, indent=2, allow_nan=False)
    (OUT / name).write_bytes((text + "\n").encode())
    print(text)


def outdoor(rows):
    groups = defaultdict(list)
    videos, names = {}, set()
    for row in rows:
        video, split = row["source_video"], row["split"]
        if not video or split not in SPLITS or videos.setdefault(video, split) != split:
            raise ValueError("Missing video or overlapping video splits")
        if not row["image"] or row["image"] in names:
            raise ValueError("Invalid or duplicate frame")
        names.add(row["image"])
        if row["scene"].startswith("outdoor_"):
            if row["status"] not in ("clear", "constrained"):
                raise ValueError("Unexpected outdoor label")
            groups[split].append(row)
    return groups


def metadata():
    with (SOURCE / "metadata.csv").open(encoding="utf-8-sig") as f:
        groups = outdoor(csv.DictReader(f))
    if [len(groups[s]) for s in SPLITS] != [571, 99, 143]:
        raise ValueError("Unexpected Mobile outdoor split sizes")
    return groups


def decode(row):
    path = SOURCE / "images" / row["image"]
    frame = cv2.imread(str(path), cv2.IMREAD_COLOR | cv2.IMREAD_IGNORE_ORIENTATION)
    if frame is None or frame.shape[:2] != (int(row["height"]), int(row["width"])):
        raise ValueError("Missing or incorrect source image")
    return cv2.resize(frame, (W, H), interpolation=cv2.INTER_AREA)[:, :, ::-1].copy()


def images(rows):
    with ThreadPoolExecutor(4) as workers:
        return np.stack(list(workers.map(decode, rows)))


def profile(rows):
    by_video = defaultdict(Counter)
    for row in rows:
        by_video[row["source_video"]][row["status"]] += 1
    return dict(frames=len(rows), videos=len(by_video),
                clear=sum(r["status"] == "clear" for r in rows),
                constrained=sum(r["status"] == "constrained" for r in rows),
                clear_videos=sum(c["clear"] > 0 for c in by_video.values()),
                mixed_videos=sum(len(c) == 2 for c in by_video.values()),
                scenes=dict(sorted(Counter(r["scene"] for r in rows).items())))


def audit():
    groups = metadata()
    seen, result = {}, {}
    for split in SPLITS:
        rows = groups[split]
        rgb = images(rows)
        with np.load(CACHE / (split + ".npz")) as data:
            idx = {name: i for i, name in enumerate(data["names"])}
            prepared, videos = data["rgb"], data["videos"]
            for row, frame in zip(rows, rgb):
                i = idx[row["image"]]
                if videos[i] != row["source_video"] or not np.array_equal(frame, prepared[i]):
                    raise ValueError("Source and prepared frames disagree")
                key = hashlib.sha256(frame).digest()
                if seen.setdefault(key, split) != split:
                    raise ValueError("Duplicate resized RGB across splits")
        result[split] = profile(rows)
    save("audit.json", dict(splits=result, unique_rgb=len(seen), shared_videos=0,
                            shared_rgb=0, mismatched_prepared=0))


METHODS = ("hog", "resnet")


def unit(x):
    if x.ndim != 2 or not np.isfinite(x).all():
        raise ValueError("Expected finite vectors")
    return x / np.maximum(np.linalg.norm(x, axis=1, keepdims=True), 1e-12)


def descriptors(rgb, device=None):
    import torch
    from torchvision.models import resnet18, ResNet18_Weights
    if rgb.dtype != np.uint8 or rgb.shape[1:] != (H, W, 3) or not len(rgb):
        raise ValueError("Invalid RGB batch")
    torch.backends.cudnn.allow_tf32 = False
    device = device or ("cuda" if torch.cuda.is_available() else "cpu")
    hog = cv2.HOGDescriptor((80, 144), (32, 32), (16, 16), (16, 16), 9)
    contours = np.stack([hog.compute(cv2.resize(cv2.cvtColor(x, cv2.COLOR_RGB2GRAY),
                                              (80, 144), interpolation=cv2.INTER_AREA)).ravel()
                         for x in rgb])
    model = resnet18(weights=ResNet18_Weights.IMAGENET1K_V1)
    model.fc = torch.nn.Identity()
    model.to(device).eval()
    mean = torch.tensor([.485, .456, .406], device=device).view(1, 3, 1, 1)
    std = torch.tensor([.229, .224, .225], device=device).view(1, 3, 1, 1)
    vectors = []
    with torch.inference_mode():
        for start in range(0, len(rgb), 32):
            batch = torch.from_numpy(rgb[start:start+32]).to(device).permute(0, 3, 1, 2)
            vectors.append(model((batch.float()/255 - mean)/std).cpu().numpy())
    return dict(hog=unit(contours), resnet=unit(np.concatenate(vectors)))


def fingerprint(rows):
    # Bind cached features to ordered images and their exact source bytes.
    h = hashlib.sha256()
    for r in rows:
        h.update(json.dumps(r["image"]).encode())
        h.update(hashlib.sha256((SOURCE / "images" / r["image"]).read_bytes()).digest())
    return h.hexdigest()


def extract():
    import torch
    if torch.cuda.is_available():
        torch.zeros(1, device="cuda")
    OUT.mkdir(parents=True, exist_ok=True)
    result = {"device": "cuda" if torch.cuda.is_available() else "cpu"}
    for split, rows in metadata().items():
        rgb = images(rows)
        values = descriptors(rgb)
        repeat = descriptors(rgb[:4])
        errors = {k: float(np.max(np.abs(values[k][:4] - repeat[k]))) for k in METHODS}
        if max(errors.values()) > 1e-4:
            raise ValueError("Inconsistent feature extraction")
        np.savez(OUT / f"{split}.npz", fingerprint=fingerprint(rows), **values)
        result[split] = dict(shape={k: list(v.shape) for k, v in values.items()}, repeat_max=errors)
    save("features.json", result)


def load_features(rows, split):
    with np.load(OUT / f"{split}.npz") as archive:
        if str(archive["fingerprint"]) != fingerprint(rows):
            raise ValueError("Stale image features. Repeat extraction.")
        return {m: archive[m].astype(np.float64) for m in METHODS}


def ridge(x, y):
    """Balanced squared loss with unit ridge penalty and an unpenalised intercept."""
    if not set(y.tolist()) == {0, 1} or not np.isfinite(x).all():
        raise ValueError("Need finite examples from both classes")
    weights = len(y) / (2 * np.bincount(y)[y])
    centre = np.average(x, axis=0, weights=weights)
    z = (x - centre) * np.sqrt(weights[:, None])
    target = (2.0*y - 1) * np.sqrt(weights)
    beta = z.T @ np.linalg.solve(z @ z.T + np.eye(len(x)), target)
    return beta, -float(centre @ beta)


def held_out(x, y, groups):
    scores = np.empty(len(x))
    for name in np.unique(groups):
        test = groups == name
        beta, bias = ridge(x[~test], y[~test])
        scores[test] = x[test] @ beta + bias
    return scores


def metrics(y, calls):
    if not len(y) or not np.isin(y, [0, 1]).all() or y.shape != calls.shape:
        raise ValueError("Invalid labels")
    clear = int(y.sum())
    constrained = len(y) - clear
    tp = int(np.sum(calls & (y == 1)))
    fp = int(np.sum(calls & (y == 0)))
    ba = (tp/clear + 1 - fp/constrained)/2 if clear and constrained else None
    return dict(n=len(y), clear=clear, constrained=constrained, correct_clear=tp,
                false_clear=fp, false_constrained=clear-tp, balanced_accuracy=ba)


def choose(y, scores):
    if not np.isfinite(scores).all() or set(y.tolist()) != {0, 1}:
        raise ValueError("Need finite scores and both classes")
    # Explicit fallback stays all-constrained even when future scores exceed training.
    best = (0, 0, float("inf"))
    threshold = None
    for value in np.unique(scores):
        counts = metrics(y, scores >= value)
        fp, n = counts["false_clear"], counts["constrained"]
        gain = counts["correct_clear"]*n - fp*counts["clear"]
        key = (gain, -fp, float(value))
        if 100*fp <= 15*n and key > best:
            best, threshold = key, float(value)
    return threshold


def classify(scores, threshold):
    return np.zeros(len(scores), dtype=bool) if threshold is None else scores >= threshold


def labels(rows):
    return np.array([int(r["status"] == "clear") for r in rows])


def fit():
    rows = metadata()["train"]
    values = load_features(rows, "train")
    y = labels(rows)
    groups = np.array([r["source_video"] for r in rows])
    report, arrays = {}, {}
    for method, x in values.items():
        scores = held_out(x, y, groups)
        threshold = choose(y, scores)
        report[method] = dict(threshold=threshold, **metrics(y, classify(scores, threshold)))
        arrays[method], arrays[method+"_bias"] = ridge(x, y)
    selected = max(METHODS, key=lambda m: (report[m]["balanced_accuracy"], -report[m]["false_clear"]))
    recipe = dict(selected=selected, training=report)
    np.savez(OUT / "classifier.npz", recipe=json.dumps(recipe), **arrays)
    save("selection.json", recipe)


def rank_auc(y, scores):
    clear, constrained = scores[y == 1], scores[y == 0]
    if not len(clear) or not len(constrained):
        return None
    diff = clear[:, None] - constrained
    return float(np.mean(diff > 0) + .5*np.mean(diff == 0))


def breakdown(rows, scores, threshold):
    y = labels(rows)
    calls = classify(scores, threshold)
    videos = np.array([r["source_video"] for r in rows])
    detail = []
    for video in np.unique(videos):
        mask = videos == video
        scene = rows[np.flatnonzero(mask)[0]]["scene"]
        detail.append(dict(scene=scene, **metrics(y[mask], calls[mask])))
    return dict(**metrics(y, calls), auc=rank_auc(y, scores), videos=detail)


def locked_model():
    with np.load(OUT / "classifier.npz") as pack:
        recipe = json.loads(str(pack["recipe"]))
        locked = json.loads((DOC / "selection.json").read_bytes())
        if recipe["selected"] != locked["selected"]:
            raise ValueError("Selected model changed")
        for method in METHODS:
            a = locked["training"][method]["threshold"]
            b = recipe["training"][method]["threshold"]
            if a != b and (a is None or b is None or abs(a-b) > 1e-6):
                raise ValueError("Training threshold changed")
        return locked, {k: (pack[k], float(pack[k+"_bias"])) for k in METHODS}


def evaluate():
    from outdoor_compare import features
    from outdoor_masks import frames
    recipe, models = locked_model()
    groups = metadata()
    result = {}
    baseline = json.loads((DOC.parent / "m16/visual.json").read_bytes())["contiguous"]
    for split in ("val", "test"):
        rows = groups[split]
        values = load_features(rows, split)
        widths = {r["image"]: features(mask, depth)["contiguous"]
                  for r, _, mask, depth, _, _ in frames(split)}
        scores = np.array([widths[r["image"]] for r in rows])
        original = breakdown(rows, scores, baseline["threshold"])
        reference = baseline["validation" if split == "val" else "test"]
        if any(original[k] != reference[k] for k in ("n", "clear", "false_clear", "false_constrained")):
            raise ValueError("M16 counts changed")
        result[split] = {"m16": original}
        for method, (beta, bias) in models.items():
            result[split][method] = breakdown(rows, values[method] @ beta + bias,
                                               recipe["training"][method]["threshold"])
    save("evaluation.json", result)


def scene_family(row):
    # Keep all gravel variants and both passage identifiers together.
    return row["scene"].split("_")[1]


def sensitivity():
    rows = metadata()["train"]
    values = load_features(rows, "train")
    y = labels(rows)
    videos = np.array([r["source_video"] for r in rows])
    families = np.array([scene_family(r) for r in rows])
    result = {}
    for method, x in values.items():
        calls = np.zeros(len(rows), dtype=bool)
        details = {}
        for name in np.unique(families):
            hold = families == name
            train = ~hold
            score = held_out(x[train], y[train], videos[train])
            threshold = choose(y[train], score)
            beta, bias = ridge(x[train], y[train])
            calls[hold] = classify(x[hold] @ beta + bias, threshold)
            details[str(name)] = dict(threshold=threshold, **metrics(y[hold], calls[hold]))
        result[method] = dict(pooled=metrics(y, calls), families=details)
    save("sensitivity.json", result)


def predict(path):
    from PIL import Image, ImageOps
    with Image.open(path) as source:
        rgb = np.asarray(ImageOps.exif_transpose(source).convert("RGB"))
    frame = cv2.resize(rgb, (W, H), interpolation=cv2.INTER_AREA)
    recipe, models = locked_model()
    method = recipe["selected"]
    beta, bias = models[method]
    threshold = recipe["training"][method]["threshold"]
    score = descriptors(frame[None])[method].astype(np.float64) @ beta + bias
    if not np.isfinite(score).all():
        raise ValueError("Invalid score")
    return dict(visual_label="clear" if classify(score, threshold)[0] else "constrained",
                score=float(score[0]), threshold=threshold, descriptor=method,
                scope="Offline visual label only. No physical clearance assessment.")


def reproduce():
    """Fail closed on different published counts or changed route behaviour."""
    from stress_routes import original, noisy, score

    for stage in (audit, extract, fit, evaluate, sensitivity):
        stage()
    for name in ("audit.json", "evaluation.json", "sensitivity.json"):
        if json.loads((DOC / name).read_bytes()) != json.loads((OUT / name).read_bytes()):
            raise ValueError("Reproduction mismatch in " + name)
    prior = json.loads((DOC.parent / "m13/stress.json").read_bytes())
    counts = {}
    for key, cases in (("paired", original()), ("noise", noisy())):
        rows = list(cases)
        if score(rows) != prior[key]["all"]:
            raise ValueError("Route regression in " + key)
        counts[key] = len(rows)
    save("reproduction.json", dict(counts_reproduced=True, route_layouts=counts,
                                   integration="offline only"))


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    actions = {f.__name__: f for f in (audit, extract, fit, evaluate, sensitivity, reproduce)}
    parser.add_argument("action", nargs="?", choices=actions)
    parser.add_argument("--photo")
    args = parser.parse_args()
    if args.photo and args.action:
        parser.error("Use --photo alone")
    if args.photo:
        print(json.dumps(predict(args.photo), indent=2))
    else:
        actions[args.action or "audit"]()
