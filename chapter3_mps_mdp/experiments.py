"""第3章实验：表3-6、表3-8~3-10。

用法：
    python -m chapter3_mps_mdp.experiments --runs 1000
"""
from __future__ import annotations

import argparse
import csv
import json
import os

import numpy as np

from .model import MPSParams, expanded_cases
from .value_iteration import act, solve

RESULTS = "results"


def _draw_sequence(p: MPSParams, seed: int):
    rng = np.random.default_rng(seed)
    probs = [p.lam1, p.lam2, 1 - p.lam1 - p.lam2]
    return [
        (int(rng.choice([0, 1, -1], p=probs)), int(rng.choice([0, 1, -1], p=probs)))
        for _ in range(p.T_dec)
    ]


def _settle(p: MPSParams, total: float, ta: int, tb: int) -> float:
    cap = ta + tb
    m = min(p.lamQ, cap // p.g)
    return total + p.pi3 * m - p.c3 * (p.lamQ - m) - p.c4 * (cap - m * p.g)


def simulate(p, policy, seq):
    cases = expanded_cases(p.lam1, p.lam2)
    ta = tb = p.T_cap
    total = 0.0
    for idx, (xa, xb) in enumerate(seq):
        t = p.T_dec - idx
        ci = next(i for i, c in enumerate(cases) if c[0] == xa and c[1] == xb)
        a, b = act(policy, t, ci, ta, tb, xa, xb)
        if xa >= 0:
            need = p.e if xa == 0 else p.f
            if a and ta >= need:
                total += p.pi1 if xa == 0 else p.pi2
                ta -= need
            else:
                total -= p.c1 if xa == 0 else p.c2
        if xb >= 0:
            need = p.e if xb == 0 else p.f
            if b and tb >= need:
                total += p.pi1 if xb == 0 else p.pi2
                tb -= need
            else:
                total -= p.c1 if xb == 0 else p.c2
    return _settle(p, total, ta, tb)


def fcfs_simulate(p, seq):
    ta = tb = p.T_cap
    total = 0.0
    for xa, xb in seq:
        if xa >= 0:
            need = p.e if xa == 0 else p.f
            if ta >= need:
                total += p.pi1 if xa == 0 else p.pi2
                ta -= need
            else:
                total -= p.c1 if xa == 0 else p.c2
        if xb >= 0:
            need = p.e if xb == 0 else p.f
            if tb >= need:
                total += p.pi1 if xb == 0 else p.pi2
                tb -= need
            else:
                total -= p.c1 if xb == 0 else p.c2
    return _settle(p, total, ta, tb)


def theta_policy(theta, p):
    seg = max(1, p.T_dec // 3)

    def simulate_theta(seq):
        ta = tb = p.T_cap
        total = 0.0
        for idx, (xa, xb) in enumerate(seq):
            t = p.T_dec - idx
            s = min(2, (p.T_dec - t) // seg)
            tot = ta + tb
            a = 1 if (xa >= 0 and ta >= (p.e if xa == 0 else p.f)
                      and tot >= theta[2 * s + (0 if xa == 0 else 1)]) else 0
            b = 1 if (xb >= 0 and tb >= (p.e if xb == 0 else p.f)
                      and tot >= theta[2 * s + (0 if xb == 0 else 1)]) else 0
            if xa >= 0:
                need = p.e if xa == 0 else p.f
                if a and ta >= need:
                    total += p.pi1 if xa == 0 else p.pi2
                    ta -= need
                else:
                    total -= p.c1 if xa == 0 else p.c2
            if xb >= 0:
                need = p.e if xb == 0 else p.f
                if b and tb >= need:
                    total += p.pi1 if xb == 0 else p.pi2
                    tb -= need
                else:
                    total -= p.c1 if xb == 0 else p.c2
        return _settle(p, total, ta, tb)

    return simulate_theta


def _stats(vals):
    vals = np.asarray(vals, dtype=float)
    mean = float(vals.mean())
    half = 1.96 * float(vals.std(ddof=1)) / np.sqrt(len(vals))
    return {"mean": mean, "std": float(vals.std(ddof=1)),
            "ci_low": mean - half, "ci_high": mean + half}


def run_benchmark(p: MPSParams, runs: int = 1000, out_dir: str = RESULTS):
    os.makedirs(out_dir, exist_ok=True)
    V_list, policy = solve(p)
    seqs = [_draw_sequence(p, 20_000 + i) for i in range(runs)]

    mdp_vals = [simulate(p, policy, s) for s in seqs]
    fcfs_vals = [fcfs_simulate(p, s) for s in seqs]

    # SA：3 段 × 2 阈值，训练 60 条序列
    train = [_draw_sequence(p, 10_000 + i) for i in range(60)]
    rng = np.random.default_rng(7)
    theta = np.array([96.0] * 6)

    def score(th):
        f = theta_policy(th, p)
        return float(np.mean([f(s) for s in train]))

    cur, cur_val = theta.copy(), score(theta)
    best, best_val = cur.copy(), cur_val
    for it in range(200):
        temp = max(0.5, 20.0 * (1 - it / 200))
        cand = np.clip(cur + rng.integers(-20, 21, size=6), 0, 2 * p.T_cap)
        val = score(cand)
        if val > cur_val or rng.random() < np.exp((val - cur_val) / temp):
            cur, cur_val = cand, val
        if val > best_val:
            best, best_val = cand.copy(), val
    sa_fn = theta_policy(best, p)
    sa_vals = [sa_fn(s) for s in seqs]

    rows = []
    for name, vals in (("MDP", mdp_vals), ("SA", sa_vals), ("FCFS", fcfs_vals)):
        rows.append({"strategy": name, **_stats(vals)})
    _write_csv(os.path.join(out_dir, "table3_6_benchmark.csv"), rows)

    with open(os.path.join(out_dir, "ch3_summary.json"), "w", encoding="utf-8") as f:
        json.dump({"T_dec": p.T_dec, "T_cap": p.T_cap,
                   "state_space": (p.T_cap + 1) ** 2,
                   "v_start": float(V_list[-1][p.T_cap, p.T_cap]),
                   "sa_theta": best.tolist(),
                   "note": "有限时域逆向递推 T_dec 步，无 ε 收敛"}, f, ensure_ascii=False, indent=2)
    return rows


def run_sensitivity(p: MPSParams, runs: int = 200, out_dir: str = RESULTS):
    os.makedirs(out_dir, exist_ok=True)
    out = {}
    rows = []
    for h in (80, 96, 100, 120, 140):
        ph = p.with_(T_cap=h)
        V, pol = solve(ph)
        seqs = [_draw_sequence(ph, 30_000 + i) for i in range(runs)]
        m = _stats([simulate(ph, pol, s) for s in seqs])
        f = _stats([fcfs_simulate(ph, s) for s in seqs])
        rows.append({"H": h, "strategy": "MDP", **m})
        rows.append({"H": h, "strategy": "FCFS", **f})
    out["capacity"] = rows
    _write_csv(os.path.join(out_dir, "table3_8_capacity.csv"), rows)

    rows = []
    for pn in (0.05, 0.10, 0.15, 0.20, 0.25):
        pp = p.with_(lam2=pn)
        V, pol = solve(pp)
        seqs = [_draw_sequence(pp, 40_000 + i) for i in range(runs)]
        rows.append({"p_non": pn, "strategy": "MDP", **_stats([simulate(pp, pol, s) for s in seqs])})
        rows.append({"p_non": pn, "strategy": "FCFS", **_stats([fcfs_simulate(pp, s) for s in seqs])})
    out["arrival"] = rows
    _write_csv(os.path.join(out_dir, "table3_9_arrival.csv"), rows)

    rows = []
    for rn in (300, 350, 400, 450, 500):
        pp = p.with_(pi2=float(rn))
        V, pol = solve(pp)
        seqs = [_draw_sequence(pp, 50_000 + i) for i in range(runs)]
        rows.append({"r_non": rn, "strategy": "MDP", **_stats([simulate(pp, pol, s) for s in seqs])})
        rows.append({"r_non": rn, "strategy": "FCFS", **_stats([fcfs_simulate(pp, s) for s in seqs])})
    out["revenue"] = rows
    _write_csv(os.path.join(out_dir, "table3_10_revenue.csv"), rows)
    return out


def _write_csv(path, rows):
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)


def fcfs_decide(p):
    def decide(t, xa, xb, ta, tb):
        a = 1 if (xa >= 0 and ta >= (p.e if xa == 0 else p.f)) else 0
        b = 1 if (xb >= 0 and tb >= (p.e if xb == 0 else p.f)) else 0
        return a, b
    return decide


def sa_decide(theta, p):
    seg = max(1, p.T_dec // 3)
    def decide(t, xa, xb, ta, tb):
        s = min(2, (p.T_dec - t) // seg)
        tot = ta + tb
        a = 1 if (xa >= 0 and ta >= (p.e if xa == 0 else p.f)
                  and tot >= theta[2 * s + (0 if xa == 0 else 1)]) else 0
        b = 1 if (xb >= 0 and tb >= (p.e if xb == 0 else p.f)
                  and tot >= theta[2 * s + (0 if xb == 0 else 1)]) else 0
        return a, b
    return decide


def run_diagnostics(p: MPSParams, runs: int = 200, out_dir: str = RESULTS):
    from .diagnostics import (check_c1, check_upper_set, check_value_functions,
                              qualitative_table, summarize, write_diagnostics)
    from .value_iteration import act

    V_list, policy = solve(p)
    rows = check_value_functions(V_list)
    write_diagnostics(os.path.join(out_dir, "ch3_concavity.csv"), rows)
    summary = summarize(rows)
    with open(os.path.join(out_dir, "ch3_concavity_summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)

    c1 = check_c1(p, V_list, policy)
    upper = check_upper_set(p, V_list)
    with open(os.path.join(out_dir, "ch3_c1_summary.json"), "w", encoding="utf-8") as f:
        json.dump({"c1": c1, "upper_set": upper}, f, ensure_ascii=False, indent=2)

    train = [_draw_sequence(p, 60_000 + i) for i in range(40)]
    rng = np.random.default_rng(11)
    theta = np.array([96.0] * 6)

    def score(th):
        f = theta_policy(th, p)
        return float(np.mean([f(s) for s in train]))

    cur, cur_val = theta.copy(), score(theta)
    best, best_val = cur.copy(), cur_val
    for it in range(120):
        temp = max(0.5, 20.0 * (1 - it / 120))
        cand = np.clip(cur + rng.integers(-20, 21, size=6), 0, 2 * p.T_cap)
        val = score(cand)
        if val > cur_val or rng.random() < np.exp((val - cur_val) / temp):
            cur, cur_val = cand, val
        if val > best_val:
            best, best_val = cand.copy(), val

    cases = expanded_cases(p.lam1, p.lam2)

    def mdp_dec(t, xa, xb, ta, tb):
        ci = next(i for i, c in enumerate(cases) if c[0] == xa and c[1] == xb)
        return act(policy, t, ci, ta, tb, xa, xb)

    seqs = [_draw_sequence(p, 80_000 + i) for i in range(runs)]
    rows2 = qualitative_table(
        p,
        {"MDP": mdp_dec, "SA": sa_decide(best, p), "FCFS": fcfs_decide(p)},
        seqs,
        os.path.join(out_dir, "table3_7_qualitative.csv"),
    )
    return summary, rows2


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", type=int, default=1000)
    ap.add_argument("--out", default=RESULTS)
    ap.add_argument("--skip-sensitivity", action="store_true")
    ap.add_argument("--skip-diagnostics", action="store_true")
    args = ap.parse_args()
    p = MPSParams()
    rows = run_benchmark(p, args.runs, args.out)
    print("表3-6（本代码运行结果）")
    for r in rows:
        print(f"  {r['strategy']:>4}: {r['mean']:>10,.0f}  [{r['ci_low']:,.0f}, {r['ci_high']:,.0f}]")
    if not args.skip_sensitivity:
        run_sensitivity(p, max(100, args.runs // 5), args.out)
        print("敏感性结果已写入", args.out)
    if not args.skip_diagnostics:
        summary, q = run_diagnostics(p, max(100, args.runs // 2), args.out)
        print("C1 检验：步骤 %d，检验点 %d，违反 %d（%.1f%%）" % (
            summary["steps"], summary["total_interior_checks"],
            summary["total_violations"], 100 * summary["violation_rate"]))
        print("表3-7 定性对比已写入", os.path.join(args.out, "table3_7_qualitative.csv"))


if __name__ == "__main__":
    main()
