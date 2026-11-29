"""第6章演示实验：DT-MOCCHVQL 与 MOPSO/NSGA-II 的 HV 对比（玩具双目标）。"""
import json
import os

import numpy as np

from .baselines import mopso, nsga2
from .mocchvql import dt_mocchvql, hypervolume


def run_demo(out_dir="results", seed=42):
    os.makedirs(out_dir, exist_ok=True)

    def evaluate(x):
        rel = 0.6 * x[0] + 0.2 * x[1]          # 可靠性提升（越大越好）
        cost = 0.8 * (1 - x[0]) + 0.5 * x[1]   # 成本（越小越好）
        return (-rel, cost)

    rng = np.random.default_rng(seed)
    dt = dt_mocchvql(evaluate, n_pop=60, n_gen=60, rng=rng)
    mo = mopso(evaluate, n_pop=60, n_gen=60, rng=rng)
    ns = nsga2(evaluate, n_pop=60, n_gen=60, rng=rng)

    summary = {
        "HV_DT": hypervolume(dt),
        "HV_MOPSO": hypervolume(mo),
        "HV_NSGA2": hypervolume(ns),
        "n_pareto_DT": len(dt),
        "note": "玩具双目标演示；论文表6-10 的数值需接真实案例评估函数",
    }
    with open(os.path.join(out_dir, "ch6_summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)
    return summary


if __name__ == "__main__":
    print(run_demo())
