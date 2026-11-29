"""VNS 主算法与结构化 Shaking（演示评估器）。

评估器为“流体队列 + 加班惩罚”的近似，用于演示搜索流程；
论文表4-9/4-10 的数值需接入企业数据与完整 CTMC 评估器。
"""
import numpy as np


def evaluate_schedule(b, lam, mu, K, delta=0.5, c_backlog=1.0, c_over=2.0):
    """b: (N,T) 0/1；返回加权目标值（越小越好）。"""
    b = np.asarray(b, dtype=float)
    N, T = b.shape
    backlog = 0.0
    total = 0.0
    for t in range(T):
        active = b[:, t].sum()
        capacity = min(active * K, N * K) * mu * delta
        backlog = max(0.0, backlog + lam[t] * delta - capacity)
        total += c_backlog * backlog + c_over * max(0.0, lam[t] * delta - capacity)
    return float(total)


def vns(b0, lam, mu, K, delta=0.5, iters=100, y_max=3, rng=None):
    rng = rng or np.random.default_rng(0)
    best = np.asarray(b0).copy()
    best_f = evaluate_schedule(best, lam, mu, K, delta)
    cur = best.copy()
    y = 1
    for _ in range(iters):
        cand = structured_shaking(cur, y, rng)
        cand_f = evaluate_schedule(cand, lam, mu, K, delta)
        if cand_f < best_f:
            best, best_f = cand.copy(), cand_f
            cur = cand.copy()
            y = 1
        else:
            y = 1 if y >= y_max else y + 1
    return best, best_f


def structured_shaking(b, y, rng):
    """结构化局部移动：平移、端点翻转、整行扰动，而非完全重置。"""
    b = b.copy()
    N, T = b.shape
    for i in rng.choice(N, size=min(y, N), replace=False):
        move = rng.integers(0, 3)
        if move == 0:
            b[i] = np.roll(b[i], int(rng.integers(-2, 3)))
        elif move == 1:
            j = int(rng.integers(0, T))
            b[i, j] = 1 - b[i, j]
        else:
            b[i] = rng.integers(0, 2, size=T)
    return b
