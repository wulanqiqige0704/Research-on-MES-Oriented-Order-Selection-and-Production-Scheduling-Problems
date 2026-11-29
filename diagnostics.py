"""第3章诊断：条件(C1)数值检验与表3-7定性对比。"""
from __future__ import annotations

import csv
import os
from typing import Callable, Dict, List

import numpy as np

from .model import MPSParams, expanded_cases


def discrete_concavity(V: np.ndarray, tol: float = 1e-6):
    """检查 V 在 TA、TB 两个方向上的二阶差分是否非正。"""
    S = V.shape[0]
    d2a = V[2:, 1:-1] - 2 * V[1:-1, 1:-1] + V[:-2, 1:-1]
    d2b = V[1:-1, 2:] - 2 * V[1:-1, 1:-1] + V[1:-1, :-2]
    bad = (d2a > tol) | (d2b > tol)
    return (S - 2) ** 2, int(bad.sum()), bad


def check_value_functions(V_list, tol: float = 1e-6) -> List[Dict]:
    rows = []
    for t, V in enumerate(V_list):
        checks, viol, _ = discrete_concavity(V, tol)
        rows.append({
            "t": t,
            "state_points": int(V.shape[0] ** 2),
            "interior_checks": checks,
            "violations": viol,
            "violation_rate": (viol / checks) if checks else 0.0,
        })
    return rows


def summarize(rows: List[Dict]) -> Dict:
    checks = sum(r["interior_checks"] for r in rows)
    viol = sum(r["violations"] for r in rows)
    return {
        "steps": len(rows),
        "total_interior_checks": checks,
        "total_violations": viol,
        "violation_rate": viol / checks if checks else 0.0,
        "max_step_violations": max(r["violations"] for r in rows),
    }


def _reward_maps(p: MPSParams):
    return (
        {-1: 0, 0: p.e, 1: p.f},
        {-1: 0.0, 0: p.pi1, 1: p.pi2},
        {-1: 0.0, 0: p.c1, 1: p.c2},
    )


def check_c1(p: MPSParams, V_list, policy, tol: float = 1e-6) -> Dict:
    """按论文(C1)的定义，检验一步报酬函数 R_t^ω 的分维离散凹性。"""
    S = p.T_cap + 1
    grid = np.arange(S)
    need, gain, pen = _reward_maps(p)
    cases = expanded_cases(p.lam1, p.lam2)
    checks = viol = 0
    for t in range(1, p.T_dec + 1):
        V = V_list[t - 1]
        for ci, (xa, xb, _) in enumerate(cases):
            ba, bb = policy[(t, ci)]
            na = ba.astype(int) * need[xa]
            nb = bb.astype(int) * need[xb]
            ia = np.clip(grid[:, None] - na, 0, S - 1)
            ib = np.clip(grid[None, :] - nb, 0, S - 1)
            R = (ba * gain[xa] + bb * gain[xb]
                 - (1 - ba) * pen[xa] - (1 - bb) * pen[xb]
                 + V[ia, ib])
            d2a = R[2:, 1:-1] - 2 * R[1:-1, 1:-1] + R[:-2, 1:-1]
            d2b = R[1:-1, 2:] - 2 * R[1:-1, 1:-1] + R[1:-1, :-2]
            bad = (d2a > tol) | (d2b > tol)
            checks += bad.size
            viol += int(bad.sum())
    return {"checks": checks, "violations": viol,
            "violation_rate": viol / checks if checks else 0.0}


def check_upper_set(p: MPSParams, V_list) -> Dict:
    """检验接受域的上集性质：若 (TA,TB) 接受，则 TA、TB 增大后仍接受。"""
    S = p.T_cap + 1
    checks = viol = 0
    for t in range(1, p.T_dec + 1):
        V = V_list[t - 1]
        for d, pi, c in ((p.e, p.pi1, p.c1), (p.f, p.pi2, p.c2)):
            for TA in range(d, S):
                acc = (pi + c) >= (V[TA, :] - V[TA - d, :])
                viol += int(np.sum(acc[:-1] & ~acc[1:]))
                checks += S - 1
    return {"checks": checks, "violations": viol,
            "violation_rate": viol / checks if checks else 0.0}


def write_diagnostics(path: str, rows: List[Dict]) -> None:
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)


def simulate_stats(p: MPSParams, decide: Callable, seq):
    """单次仿真并统计接受/拒绝结构与平均产能利用率。"""
    ta = tb = p.T_cap
    used_sum = 0.0
    stats = {
        "std_arr": 0, "non_arr": 0,
        "std_acc": 0, "non_acc": 0,
        "std_rej_vol": 0, "std_rej_forced": 0,
        "non_rej_vol": 0, "non_rej_forced": 0,
    }
    for idx, (xa, xb) in enumerate(seq):
        t = p.T_dec - idx
        used_sum += (2 * p.T_cap - ta - tb)
        a, b = decide(t, xa, xb, ta, tb)
        for x, decision, cap in ((xa, a, ta), (xb, b, tb)):
            if x < 0:
                continue
            need = p.e if x == 0 else p.f
            kind = "std" if x == 0 else "non"
            stats[f"{kind}_arr"] += 1
            if decision and cap >= need:
                stats[f"{kind}_acc"] += 1
                if kind == "std":
                    ta -= need
                else:
                    tb -= need
            elif cap >= need:
                stats[f"{kind}_rej_vol"] += 1
            else:
                stats[f"{kind}_rej_forced"] += 1
    return stats, used_sum / (2 * p.T_cap * p.T_dec)


def qualitative_table(p: MPSParams, decides: Dict[str, Callable], seqs, out_path: str):
    rows = []
    for name, decide in decides.items():
        agg = {k: 0 for k in ("std_arr", "non_arr", "std_acc", "non_acc",
                              "std_rej_vol", "std_rej_forced",
                              "non_rej_vol", "non_rej_forced")}
        util = 0.0
        for s in seqs:
            st, u = simulate_stats(p, decide, s)
            for k in agg:
                agg[k] += st[k]
            util += u
        util /= len(seqs)
        rej_vol = agg["std_rej_vol"] + agg["non_rej_vol"]
        rej_forced = agg["std_rej_forced"] + agg["non_rej_forced"]
        rej_total = max(rej_vol + rej_forced, 1)
        rows.append({
            "strategy": name,
            "utilization": round(util, 4),
            "std_accept_rate": round(agg["std_acc"] / max(agg["std_arr"], 1), 4),
            "non_accept_rate": round(agg["non_acc"] / max(agg["non_arr"], 1), 4),
            "voluntary_reject_share": round(rej_vol / rej_total, 4),
            "forced_reject_share": round(rej_forced / rej_total, 4),
            "rule": (
                "按值函数比较接受/拒绝，产能不足时强制拒绝"
                if name == "MDP" else
                "总产能阈值分段决策"
                if name == "SA" else
                "产能足够即接受（先到先服务）"
            ),
        })
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    return rows
