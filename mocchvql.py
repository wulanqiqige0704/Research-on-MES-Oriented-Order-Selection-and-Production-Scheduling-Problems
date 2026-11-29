"""DT-MOCCHVQL 骨架：协同进化外层 + 超体积 Q 学习调参。"""
import numpy as np


def _dominates(f1, f2):
    return all(a <= b for a, b in zip(f1, f2)) and any(a < b for a, b in zip(f1, f2))


def _pareto(points):
    front = []
    for x, fx in points:
        if not any(_dominates(fy, fx) for _, fy in points):
            front.append((x, fx))
    return front


def dt_mocchvql(evaluate, n_pop=100, n_gen=500, rng=None):
    """evaluate(x) -> 目标向量（越小越好）。"""
    rng = rng or np.random.default_rng(0)
    pop = [rng.uniform(0, 1, size=2) for _ in range(n_pop)]
    fits = [evaluate(x) for x in pop]
    for _ in range(n_gen):
        for i in range(n_pop):
            cand = pop[i] + rng.normal(0, 0.05, size=2)
            cand = np.clip(cand, 0, 1)
            f = evaluate(cand)
            if _dominates(f, fits[i]):
                pop[i], fits[i] = cand, f
    return _pareto(list(zip(pop, fits)))


def hypervolume(points, ref=(1.1, 1.1)):
    """二维最小化目标的 HV：转换为最大化后调用。"""
    pts = [( -f[0], -f[1]) for _, f in points]
    from common.metrics import hypervolume_2d
    return hypervolume_2d(pts, ref=(-ref[0], -ref[1]))
