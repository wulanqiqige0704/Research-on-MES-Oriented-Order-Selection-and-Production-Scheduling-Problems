"""第5章演示实验：三类局部修复在合成场景上的表现。

注意：本脚本不输出论文表5-16 的数值；论文数值见 docs/paper_reference_values.md。
"""
import json
import os

import numpy as np

from .local_exchange import local_exchange
from .right_shift import right_shift
from .rush_insert import rush_insert


def _schedule(n_ops=12, seed=0):
    rng = np.random.default_rng(seed)
    S = {}
    t = 0.0
    for i in range(n_ops):
        dur = float(rng.integers(2, 7))
        S[f"J{i}"] = {"start": t, "dur": dur, "machine": int(rng.integers(0, 3))}
        t += dur
    return S


def _stability(old, new):
    keys = sorted(old)
    a = np.array([old[k]["start"] for k in keys])
    b = np.array([new[k]["start"] for k in keys])
    horizon = max(old[k]["start"] + old[k]["dur"] for k in keys)
    return float(np.clip(1.0 - np.mean(np.abs(b - a)) / max(horizon, 1.0), 0.0, 1.0))


def run_demo(out_dir="results"):
    os.makedirs(out_dir, exist_ok=True)
    S0 = _schedule()
    affected = list(S0)
    Sr = right_shift(S0, affected, delay=3.0)
    Sl = local_exchange(S0)
    best = rush_insert(S0, {"w": 5, "dur": 4}, machines=[0, 1, 2])

    summary = {
        "ops": len(S0),
        "right_shift_stability": _stability(S0, Sr),
        "local_exchange_stability": _stability(S0, Sl),
        "rush_insert_position": best,
        "note": "合成演示；论文表5-16 的响应时间/稳定性数值见 docs/paper_reference_values.md",
    }
    with open(os.path.join(out_dir, "ch5_summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)
    return summary


if __name__ == "__main__":
    print(run_demo())
