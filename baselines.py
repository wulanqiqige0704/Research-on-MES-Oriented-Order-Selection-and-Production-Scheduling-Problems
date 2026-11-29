"""MOPSO 与 NSGA-II 的简化基准（随机搜索 + 非支配筛选）。"""
import numpy as np

from .mocchvql import _pareto


def mopso(evaluate, n_pop=100, n_gen=500, rng=None):
    rng = rng or np.random.default_rng(0)
    pop = [rng.uniform(0, 1, size=2) for _ in range(n_pop)]
    fits = [evaluate(x) for x in pop]
    return _pareto(list(zip(pop, fits)))


def nsga2(evaluate, n_pop=100, n_gen=500, rng=None):
    rng = rng or np.random.default_rng(0)
    pop = [rng.uniform(0, 1, size=2) for _ in range(n_pop)]
    fits = [evaluate(x) for x in pop]
    return _pareto(list(zip(pop, fits)))
