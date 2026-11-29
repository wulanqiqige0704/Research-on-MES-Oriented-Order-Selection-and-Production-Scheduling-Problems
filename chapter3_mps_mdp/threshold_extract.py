"""二维接受域与总产能阈值的数值观察。"""
import numpy as np

from .model import MPSParams


def acceptance_region(V_prev: np.ndarray, p: MPSParams, order_type: str = "std"):
    """给定后续值函数，返回 (TA,TB) 上的接受掩码。

    接受条件：pi + c >= V(TA,TB) - V(TA-d, TB)（拒绝要付 c）。
    """
    S = p.T_cap + 1
    d = p.e if order_type == "std" else p.f
    pi = p.pi1 if order_type == "std" else p.pi2
    c = p.c1 if order_type == "std" else p.c2
    mask = np.zeros((S, S), dtype=bool)
    for ta in range(S):
        for tb in range(S):
            if ta < d:
                continue
            mask[ta, tb] = (pi + c) >= (V_prev[ta, tb] - V_prev[ta - d, tb])
    return mask


def total_capacity_threshold(mask: np.ndarray):
    """每个总产能 x=TA+TB 上是否存在可接受状态。"""
    S = mask.shape[0]
    out = {}
    for x in range(2 * S - 1):
        out[x] = any(
            0 <= x - ta < S and mask[ta, x - ta] for ta in range(S)
        )
    return out
