"""第3章参数与边界条件（对应论文表3-4、3.3.5、3.3.6）。"""
from dataclasses import dataclass, replace
from math import exp, factorial, lgamma

import numpy as np


@dataclass
class MPSParams:
    T_dec: int = 48       # 决策时段数
    T_cap: int = 96       # 单条产线时间槽上限
    e: int = 4            # 标准订单占槽
    f: int = 6            # 非标订单占槽
    g: int = 1            # 紧急批量占槽
    pi1: float = 200.0
    pi2: float = 400.0
    pi3: float = 600.0
    c1: float = 100.0
    c2: float = 300.0
    c3: float = 200.0
    c4: float = 100.0
    lam1: float = 0.7
    lam2: float = 0.2
    lamQ: float = 20.0
    Q_trunc: int = 60

    def with_(self, **kw):
        return replace(self, **kw)


def transition_probs(lam1: float, lam2: float) -> np.ndarray:
    """论文表3-2 的六种到达情形。"""
    p1 = lam1 ** 2
    p2 = lam2 ** 2
    p3 = 2 * lam1 * lam2
    p4 = 2 * lam1 * (1 - lam1 - lam2)
    p5 = 2 * lam2 * (1 - lam1 - lam2)
    p6 = (1 - lam1 - lam2) ** 2
    P = np.array([p1, p2, p3, p4, p5, p6], dtype=float)
    assert abs(P.sum() - 1.0) < 1e-12, "概率和必须为 1"
    return P


def expanded_cases(lam1: float, lam2: float):
    """把六种情形展开为九个子情形，便于逐设备决策。

    (A类型, B类型, 概率)，-1=无，0=标准，1=非标。
    """
    p0 = 1 - lam1 - lam2
    return [
        (0, 0, lam1 * lam1),
        (1, 1, lam2 * lam2),
        (0, 1, lam1 * lam2),
        (1, 0, lam1 * lam2),
        (0, -1, lam1 * p0),
        (-1, 0, p0 * lam1),
        (1, -1, lam2 * p0),
        (-1, 1, p0 * lam2),
        (-1, -1, p0 * p0),
    ]


def poisson_pmf(lam: float, qmax: int) -> np.ndarray:
    q = np.arange(qmax + 1)
    logp = -lam + q * np.log(lam) - np.array([lgamma(k + 1) for k in q])
    pmf = np.exp(logp)
    return pmf / pmf.sum()


def boundary_value(T_A: int, T_B: int, p: MPSParams) -> float:
    """W0(T_A,T_B)：周期末紧急批量清算期望净收益（式3-24—3-27）。"""
    qmax = p.Q_trunc
    q = np.arange(qmax + 1)
    pmf = poisson_pmf(p.lamQ, qmax)
    Nmax = int(np.floor(T_A / p.g) + np.floor(T_B / p.g))
    y = np.minimum(q, Nmax)
    accept = p.pi3 * y
    reject_cost = p.c3 * np.maximum(q - Nmax, 0)
    idle_cost = p.c4 * np.maximum(T_A + T_B - p.g * y, 0)
    return float(np.sum(pmf * (accept - reject_cost - idle_cost)))
