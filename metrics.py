import numpy as np


def mean_ci95(x, axis=0):
    x = np.asarray(x)
    n = x.shape[axis]
    mean = np.mean(x, axis=axis)
    se = np.std(x, axis=axis, ddof=1) / np.sqrt(n)
    return mean, 1.96 * se


def gap_percent(obj_base, obj_new):
    return (obj_base - obj_new) / obj_base * 100.0


def stability_sigma(start_old, start_new, T_dec):
    start_old = np.asarray(start_old, dtype=float)
    start_new = np.asarray(start_new, dtype=float)
    denom = np.maximum(np.abs(start_old), 1e-9)
    dev = np.abs(start_new - start_old) / denom
    return float(np.clip(1.0 - np.mean(dev), 0.0, 1.0))


def hypervolume_2d(points, ref=(0.0, 0.0)):
    """points: (n,2) 最大化目标；ref 为参考点（下界）。"""
    pts = np.asarray(points, dtype=float)
    if len(pts) == 0:
        return 0.0
    pts = pts[np.all(pts >= np.array(ref), axis=1)]
    if len(pts) == 0:
        return 0.0
    order = np.argsort(-pts[:, 0])
    pts = pts[order]
    hv = 0.0
    prev_y = ref[1]
    for x, y in pts:
        if y > prev_y:
            hv += (x - ref[0]) * (y - prev_y)
            prev_y = y
    return hv
