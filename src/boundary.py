"""Image-guided refinement of binary visual evidence. Not a route mask."""
import cv2
import numpy as np


def refine(rgb, mask):
    mask = np.asarray(mask)
    if mask.ndim != 2 or not mask.size or not np.isin(mask, (0, 1)).all():
        raise ValueError("Expected a nonempty binary mask")
    h, w = mask.shape
    grey = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
    guide = cv2.resize(grey, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32)/255
    window = 2*max(2, round(.012*min(h, w)))+1

    def mean(x):
        return cv2.boxFilter(x, -1, (window, window))

    p = mask.astype(np.float32)
    g = mean(guide)
    m = mean(p)
    a = (mean(guide*p)-g*m)/(mean(guide*guide)-g*g+.0025)
    prob = mean(a)*guide + mean(m-a*g)
    # Only change the one-pixel boundary. Preserve unsupported interiors.
    kernel = np.ones((3, 3), np.uint8)
    return (np.clip(prob, cv2.erode(p, kernel), cv2.dilate(p, kernel)) >= .5).astype(np.uint8)


def counts(predicted, truth):
    def edges(x):
        return cv2.morphologyEx(x.astype(np.uint8), cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8))

    def matches(x, y):
        if not y.any():
            return 0
        distances = cv2.distanceTransform(1-y, cv2.DIST_L2, cv2.DIST_MASK_PRECISE)
        return int(((x > 0) & (distances <= 2)).sum())

    a, b = edges(predicted), edges(truth)
    return np.array([(predicted & truth).sum(), (predicted | truth).sum(),
                     matches(a, b), a.sum(), matches(b, a), b.sum()], dtype=np.int64)


def metrics(total):
    tp, union, mp, p, mt, t = map(int, total)
    precision = mp/p if p else 0
    recall = mt/t if t else 0
    return dict(iou=tp/union if union else None, precision=precision, recall=recall,
                boundary_f1=2*precision*recall/(precision+recall) if precision+recall else 0)
