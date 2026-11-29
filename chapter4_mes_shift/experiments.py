"""第4章演示实验：稳定/激增场景下的 VNS 与 SA 对照。"""
import json
import os

import numpy as np

from .sa_baseline import sa_simulate, sa_uniformization
from .vns import evaluate_schedule, vns


def run_demo(out_dir="results", seed=42):
    os.makedirs(out_dir, exist_ok=True)
    rng = np.random.default_rng(seed)
    N, T, K = 6, 19, 4
    lam = np.concatenate([np.full(5, 2.0), np.full(7, 1.2), np.full(7, 2.2)])
    mu = 0.06
    b0 = np.ones((N, T), dtype=int)

    best, best_f = vns(b0, lam, mu, K, rng=rng)
    sa_b, sa_f = sa_simulate(b0, lam, mu, K, rng=rng)
    sau_b, sau_f = sa_uniformization(b0, lam, mu, K, rng=rng)

    summary = {
        "instance": {"N": N, "T": T, "K": K, "seed": seed},
        "VNS_obj": best_f,
        "SA_sim_obj": sa_f,
        "SA_uniform_obj": sau_f,
        "VNS_vs_SA_uniform_pct": (sa_f - best_f) / sa_f * 100.0,
        "note": "演示实例；论文表4-9/4-10 的数值需接企业数据与完整CTMC评估器",
    }
    with open(os.path.join(out_dir, "ch4_summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)
    np.save(os.path.join(out_dir, "ch4_vns_best.npy"), best)
    return summary


if __name__ == "__main__":
    print(run_demo())
