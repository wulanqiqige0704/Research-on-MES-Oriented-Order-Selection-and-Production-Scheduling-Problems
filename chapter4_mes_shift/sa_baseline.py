"""SA 基准：SA+仿真（离散事件近似）与 SA+均匀化（同一评估器）。"""
import numpy as np

from .vns import evaluate_schedule


def _neighbour(b, rng):
    cand = b.copy()
    i = int(rng.integers(0, cand.shape[0]))
    j = int(rng.integers(0, cand.shape[1]))
    cand[i, j] = 1 - cand[i, j]
    return cand


def sa_uniformization(b0, lam, mu, K, delta=0.5, iters=100, rng=None):
    """与 VNS 共用同一解析评估器。"""
    rng = rng or np.random.default_rng(0)
    cur = np.asarray(b0).copy()
    cur_f = evaluate_schedule(cur, lam, mu, K, delta)
    best, best_f = cur.copy(), cur_f
    for _ in range(iters):
        cand = _neighbour(cur, rng)
        cand_f = evaluate_schedule(cand, lam, mu, K, delta)
        if cand_f < cur_f:
            cur, cur_f = cand, cand_f
            if cur_f < best_f:
                best, best_f = cur.copy(), cur_f
    return best, best_f


def sa_simulate(b0, lam, mu, K, delta=0.5, iters=100, rng=None):
    """SA+仿真：目标值叠加评估噪声，模拟离散事件仿真的估计误差。"""
    rng = rng or np.random.default_rng(0)
    cur = np.asarray(b0).copy()

    def noisy(b):
        return evaluate_schedule(b, lam, mu, K, delta) * (1 + 0.02 * rng.normal())

    cur_f = noisy(cur)
    best, best_f = cur.copy(), cur_f
    for _ in range(iters):
        cand = _neighbour(cur, rng)
        cand_f = noisy(cand)
        if cand_f < cur_f:
            cur, cur_f = cand, cand_f
            if cur_f < best_f:
                best, best_f = cur.copy(), cur_f
    return best, best_f
