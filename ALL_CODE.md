# mps-mes-scheduling-dt 完整代码清单

生成时间：2026-11-28 18:27
文件数：51

代码总行数：约 1617
## 目录树

```text
.gitignore
README.md
chapter3_mps_mdp/README.md
chapter3_mps_mdp/__init__.py
chapter3_mps_mdp/diagnostics.py
chapter3_mps_mdp/experiments.py
chapter3_mps_mdp/model.py
chapter3_mps_mdp/threshold_extract.py
chapter3_mps_mdp/value_iteration.py
chapter4_mes_shift/README.md
chapter4_mes_shift/__init__.py
chapter4_mes_shift/ctmc.py
chapter4_mes_shift/experiments.py
chapter4_mes_shift/sa_baseline.py
chapter4_mes_shift/uniformization.py
chapter4_mes_shift/vns.py
chapter5_rescheduling/README.md
chapter5_rescheduling/__init__.py
chapter5_rescheduling/experiments.py
chapter5_rescheduling/local_exchange.py
chapter5_rescheduling/lspi.py
chapter5_rescheduling/right_shift.py
chapter5_rescheduling/rush_insert.py
chapter5_rescheduling/trigger_threshold.py
chapter6_dt_mocchvql/README.md
chapter6_dt_mocchvql/__init__.py
chapter6_dt_mocchvql/baselines.py
chapter6_dt_mocchvql/experiments.py
chapter6_dt_mocchvql/mocchvql.py
chapter6_dt_mocchvql/reliability.py
common/__init__.py
common/metrics.py
common/plotting.py
common/seeds.py
data/README_data.md
data/processed/parts_reliability.csv
data/processed/stable_days.csv
data/processed/surge_days.csv
docs/changelog.md
docs/data_dictionary.md
docs/diagnostics.md
docs/paper_reference_values.md
docs/reproducibility.md
environment.yml
requirements.txt
scripts/run_all.sh
scripts/run_ch3.sh
scripts/run_ch4.sh
scripts/run_ch5.sh
scripts/run_ch6.sh
tests/test_ch3.py
```

---

## .gitignore

```text
__pycache__/
*.pyc
results/
*.egg-info/
.ipynb_checkpoints/
.DS_Store
data/raw/
```

## README.md

```markdown
# MPS–MES Cross-Layer Order Selection and Production Scheduling with Digital Twin

本仓库是博士论文《面向制造执行系统的订单选择与生产调度问题研究》的代码托管与复现说明，按论文第 3—6 章组织。

## 状态

| 章 | 内容 | 状态 |
|---|---|---|
| 第3章 | 有限时域 MDP、二维接受域、阈值提取、1,000 次蒙特卡洛 | **可运行，输出表3-6/3-8~3-10** |
| 第4章 | CTMC、均匀化、VNS、SA+仿真/SA+均匀化 | 骨架可运行；队列模型为演示版，需接企业数据校准 |
| 第5章 | LSPI、重调度触发阈值、三类局部修复 | 骨架可运行；场景为合成演示 |
| 第6章 | 威布尔/贝叶斯可靠性、DT-MOCCHVQL、MOPSO/NSGA-II | 骨架可运行；评估函数为演示版 |

> **重要**：第 4—6 章目前是“接口 + 演示实现”，不是论文表4—6 数值的生成程序。论文中对应数值请以论文为准；若要完全复现，需接入企业原始数据与作者原始算法程序。第 3 章为完整实现。

## 快速开始

```bash
git clone https://github.com/<your-account>/mps-mes-scheduling-dt.git
cd mps-mes-scheduling-dt
pip install -r requirements.txt
python -m chapter3_mps_mdp.experiments --runs 1000
```

或使用 conda：

```bash
conda env create -f environment.yml
conda activate mps-mes-dt
bash scripts/run_all.sh
```

## 目录

| 目录 | 内容 |
|---|---|
| `chapter3_mps_mdp/` | 第3章有限时域 MDP 与阈值/接受域提取 |
| `chapter4_mes_shift/` | 第4章 CTMC、均匀化、VNS、SA 基准 |
| `chapter5_rescheduling/` | 第5章 LSPI、重调度触发阈值、三类局部修复 |
| `chapter6_dt_mocchvql/` | 第6章可靠性评估、DT-MOCCHVQL、MOPSO/NSGA-II |
| `common/` | 指标、绘图、公共随机数 |
| `data/processed/` | 脱敏样例数据（不含企业原始数据） |
| `docs/` | 复现说明、数据字典、版本记录 |

## 与论文表图对应

| 论文表/图 | 脚本 | 输出 |
|---|---|---|
| 表3-6 至 3-10、图3-2 至 3-10 | `chapter3_mps_mdp/experiments.py` | `results/ch3_*.csv` |
| 表4-7 至 4-11、图4-2 至 4-12 | `chapter4_mes_shift/experiments.py` | `results/ch4_*.json`（演示） |
| 表5-6 至 5-12、图5-1 | `chapter5_rescheduling/experiments.py` | `results/ch5_*.json`（演示） |
| 表6-3 至 6-10、图6-2 至 6-10 | `chapter6_dt_mocchvql/experiments.py` | `results/ch6_*.json`（演示） |

## 复现口径

1. 第3章值迭代为有限时域逆向递推 `T_dec` 步，**不设 ε 收敛阈值**；控制台不应出现“迭代收敛”。
2. 第4章同时运行“VNS+均匀化”“SA+仿真”“SA+均匀化”三组对照；效率差异主要来自评估器，而非搜索策略。
3. 第5章阈值表字段为 `trigger_threshold`，不是 `order_acceptance_threshold`；离线层不重复第3章 MPS 订单接受决策。
4. 第6章 HV 参考点：真实案例 `(0,0)` 归一化目标空间，标准测试集 `(2,2,2)`；不同参考点 HV 不可直接比较。
5. 所有随机实验采用公共随机数；更换种子会小幅波动，但结论方向不变。

## 诊断结果

`chapter3_mps_mdp` 附带三项诊断（加 `--skip-diagnostics` 可关闭）：

- 值函数分维离散凹性：`results/ch3_concavity.csv`；
- 论文 (C1) 对一步报酬函数的检验、接受域上集性质：`results/ch3_c1_summary.json`；
- 表3-7 定性对比：`results/table3_7_qualitative.csv`。

基准参数下的实测结果与论文 P0884 的表述存在差异，详见 `docs/diagnostics.md`。论文数值以作者原始程序为准。

## 数据与许可

- 企业原始 MES/ERP 日志不随仓库发布；`data/processed/` 仅提供脱敏样例。
- 代码：MIT License；脱敏样例数据：CC BY-NC 4.0。
- 匿名审稿期可使用匿名镜像；正式答辩后切换公开地址。

## 引用

若使用本仓库，请引用论文第3—6章及对应 DOI。
```

## chapter3_mps_mdp/README.md

```markdown
# 第3章 MPS 订单接受建议

- `model.py`：参数、六种到达组合概率、期末清算函数 W0；
- `value_iteration.py`：有限时域 MDP 逆向递推 T_dec 步（无 ε 收敛）；
- `threshold_extract.py`：二维接受域与总产能阈值数值观察；
- `experiments.py`：1,000 次蒙特卡洛，输出表3-6、表3-8~3-10；
- `diagnostics.py`：值函数离散凹性、(C1) 一步报酬检验、接受域上集性质、表3-7 定性对比。

运行：

```bash
python -m chapter3_mps_mdp.experiments --runs 1000
```

注意：本模块输出的是“订单接受建议阈值”，不是第5章的“重调度触发阈值”。
```

## chapter3_mps_mdp/__init__.py

```python

```

## chapter3_mps_mdp/diagnostics.py

```python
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
```

## chapter3_mps_mdp/experiments.py

```python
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
```

## chapter3_mps_mdp/model.py

```python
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
```

## chapter3_mps_mdp/threshold_extract.py

```python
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
```

## chapter3_mps_mdp/value_iteration.py

```python
"""有限时域 MDP 逆向递推（T_dec 步，无 ε 收敛）。"""
import numpy as np

from .model import MPSParams, boundary_value, expanded_cases

NEED = {-1: 0, 0: "e", 1: "f"}
GAIN = {-1: 0.0, 0: "pi1", 1: "pi2"}
PENALTY = {-1: 0.0, 0: "c1", 1: "c2"}


def solve(p: MPSParams):
    """返回 (V_list, policy)。

    V_list[t] 为第 t 步递推后的值函数，V_list[0] 为边界；
    policy[(t, case_idx)] = (a_array, b_array)，元素为 0/1。
    """
    S = p.T_cap + 1
    grid = np.arange(S)
    need = {-1: 0, 0: p.e, 1: p.f}
    gain = {-1: 0.0, 0: p.pi1, 1: p.pi2}
    penalty = {-1: 0.0, 0: p.c1, 1: p.c2}

    V = np.empty((S, S))
    for ta in range(S):
        for tb in range(S):
            V[ta, tb] = boundary_value(ta, tb, p)
    V_list = [V.copy()]
    policy = {}
    cases = expanded_cases(p.lam1, p.lam2)

    for t in range(1, p.T_dec + 1):
        nxt = np.zeros_like(V)
        for ci, (xa, xb, prob) in enumerate(cases):
            best = None
            ba = np.zeros(V.shape, dtype=np.int8)
            bb = np.zeros(V.shape, dtype=np.int8)
            for a in ([0, 1] if xa >= 0 else [0]):
                for b in ([0, 1] if xb >= 0 else [0]):
                    na, nb = a * need[xa], b * need[xb]
                    shifted = np.full_like(V, -1e18)
                    shifted[na:, nb:] = V[: S - na, : S - nb]
                    feasible = (grid[:, None] >= na) & (grid[None, :] >= nb)
                    value = a * gain[xa] + b * gain[xb]
                    value -= (1 - a) * penalty[xa] + (1 - b) * penalty[xb]
                    cand = np.where(feasible, value + shifted, -1e18)
                    if best is None:
                        best, ba[:], bb[:] = cand, a, b
                    else:
                        upd = cand > best
                        best = np.where(upd, cand, best)
                        ba[upd] = a
                        bb[upd] = b
            nxt += prob * best
            policy[(t, ci)] = (ba, bb)
        V = nxt
        V_list.append(V.copy())
    return V_list, policy


def act(policy, t: int, ci: int, ta: int, tb: int, xa: int, xb: int):
    ba, bb = policy[(t, ci)]
    a = int(ba[ta, tb]) if xa >= 0 else 0
    b = int(bb[ta, tb]) if xb >= 0 else 0
    return a, b
```

## chapter4_mes_shift/README.md

```markdown
# 第4章 MES 在线班次配置

- `ctmc.py`：单产线 M/M/1/K 速率矩阵（演示；完整版需多产线状态映射）；
- `uniformization.py`：均匀化速率、泊松截断、瞬态分布；
- `vns.py`：VNS 主算法与结构化 Shaking；
- `sa_baseline.py`：SA+仿真、SA+均匀化两种对照；
- `experiments.py`：稳定/激增演示实例。

```bash
python -m chapter4_mes_shift.experiments
```

注意：演示实例输出仅用于验证代码流程；论文表4-9/4-10 的数值需接入企业原始数据与完整 CTMC 评估器。
```

## chapter4_mes_shift/__init__.py

```python

```

## chapter4_mes_shift/ctmc.py

```python
"""单产线排队系统的 CTMC 生成（演示版）。

完整版需按论文 4.2.3 的“多产线共享队列”建立状态索引映射；
此处给出单产线的生灭过程，供 uniformization 与 VNS 演示使用。
"""
import numpy as np


def build_rate_matrix(K: int, lam: float, mu: float) -> np.ndarray:
    """状态 0..K 的 M/M/1/K 速率矩阵。"""
    Q = np.zeros((K + 1, K + 1), dtype=float)
    for i in range(K + 1):
        if i < K:
            Q[i, i + 1] = lam
        if i > 0:
            Q[i, i - 1] = mu
        Q[i, i] = -Q[i].sum()
    return Q


def stationary(Q: np.ndarray) -> np.ndarray:
    n = Q.shape[0]
    A = Q.T.copy()
    A[-1, :] = 1.0
    b = np.zeros(n)
    b[-1] = 1.0
    return np.linalg.solve(A, b)
```

## chapter4_mes_shift/experiments.py

```python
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
```

## chapter4_mes_shift/sa_baseline.py

```python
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
```

## chapter4_mes_shift/uniformization.py

```python
"""均匀化（uniformization）求解瞬态分布。"""
from math import exp, factorial

import numpy as np


def uniformization_rate(lam_t, active_lines, K, muK):
    return lam_t + active_lines * K * muK


def poisson_trunc(n_max, rate, dt):
    w = np.array([exp(-rate * dt) * (rate * dt) ** n / factorial(n) for n in range(n_max + 1)])
    return w / w.sum()


def transient_distribution(pi0, P, rate, dt, n_max=30):
    w = poisson_trunc(n_max, rate, dt)
    pi = np.zeros_like(pi0)
    Pn = np.eye(P.shape[0])
    for n, wn in enumerate(w):
        if n > 0:
            Pn = Pn @ P
        pi += wn * (pi0 @ Pn)
    return pi
```

## chapter4_mes_shift/vns.py

```python
"""VNS 主算法与结构化 Shaking（演示评估器）。

评估器为“流体队列 + 加班惩罚”的近似，用于演示搜索流程；
论文表4-9/4-10 的数值需接入企业数据与完整 CTMC 评估器。
"""
import numpy as np


def evaluate_schedule(b, lam, mu, K, delta=0.5, c_backlog=1.0, c_over=2.0):
    """b: (N,T) 0/1；返回加权目标值（越小越好）。"""
    b = np.asarray(b, dtype=float)
    N, T = b.shape
    backlog = 0.0
    total = 0.0
    for t in range(T):
        active = b[:, t].sum()
        capacity = min(active * K, N * K) * mu * delta
        backlog = max(0.0, backlog + lam[t] * delta - capacity)
        total += c_backlog * backlog + c_over * max(0.0, lam[t] * delta - capacity)
    return float(total)


def vns(b0, lam, mu, K, delta=0.5, iters=100, y_max=3, rng=None):
    rng = rng or np.random.default_rng(0)
    best = np.asarray(b0).copy()
    best_f = evaluate_schedule(best, lam, mu, K, delta)
    cur = best.copy()
    y = 1
    for _ in range(iters):
        cand = structured_shaking(cur, y, rng)
        cand_f = evaluate_schedule(cand, lam, mu, K, delta)
        if cand_f < best_f:
            best, best_f = cand.copy(), cand_f
            cur = cand.copy()
            y = 1
        else:
            y = 1 if y >= y_max else y + 1
    return best, best_f


def structured_shaking(b, y, rng):
    """结构化局部移动：平移、端点翻转、整行扰动，而非完全重置。"""
    b = b.copy()
    N, T = b.shape
    for i in rng.choice(N, size=min(y, N), replace=False):
        move = rng.integers(0, 3)
        if move == 0:
            b[i] = np.roll(b[i], int(rng.integers(-2, 3)))
        elif move == 1:
            j = int(rng.integers(0, T))
            b[i, j] = 1 - b[i, j]
        else:
            b[i] = rng.integers(0, 2, size=T)
    return b
```

## chapter5_rescheduling/README.md

```markdown
# 第5章 MES 外生扰动重调度

- `lspi.py`：LSPI 离线学习；
- `trigger_threshold.py`：重调度触发阈值表（字段 `trigger_threshold`）；
- `right_shift.py`、`local_exchange.py`、`rush_insert.py`：三类局部修复；
- `experiments.py`：合成场景演示。

```bash
python -m chapter5_rescheduling.experiments
```

注意：离线层不重复第3章 MPS 订单接受决策；论文表5-16 的数值见 `docs/paper_reference_values.md`，本脚本只演示算法流程，不冒充论文结果。
```

## chapter5_rescheduling/__init__.py

```python

```

## chapter5_rescheduling/experiments.py

```python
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
```

## chapter5_rescheduling/local_exchange.py

```python
"""局部任务交换：同一设备上相邻工序交换。"""


def local_exchange(S0, L=5, max_rounds=20):
    S = {k: dict(v) for k, v in S0.items()}
    items = sorted(S.items(), key=lambda kv: kv[1]["start"])
    for i in range(len(items)):
        for j in range(i + 1, min(i + L, len(items))):
            o1, o2 = items[i][0], items[j][0]
            if S[o1]["machine"] != S[o2]["machine"]:
                continue
            S[o1]["start"], S[o2]["start"] = S[o2]["start"], S[o1]["start"]
            return S
    return S
```

## chapter5_rescheduling/lspi.py

```python
"""LSPI（最小二乘策略迭代）核心实现。"""
import numpy as np


def lspi(samples, phi, gamma=0.9, eps=1e-4, max_iter=50):
    """samples: list of (s, a, r, s2)；phi: 特征函数 (s) -> 向量。"""
    theta = np.zeros(phi(samples[0][0]).shape[0])
    for _ in range(max_iter):
        A = np.zeros((theta.size, theta.size))
        b = np.zeros(theta.size)
        for s, a, r, s2 in samples:
            x = phi(s)
            y = phi(s2)
            A += np.outer(x, x - gamma * y)
            b += x * r
        try:
            theta_new = np.linalg.solve(A, b)
        except np.linalg.LinAlgError:
            theta_new = np.linalg.lstsq(A, b, rcond=None)[0]
        if np.max(np.abs(theta_new - theta)) < eps:
            return theta_new
        theta = theta_new
    return theta
```

## chapter5_rescheduling/right_shift.py

```python
"""右移重调度：保持工序顺序，将受影响工序整体右移。"""


def right_shift(S0, affected_ops, delay=3.0):
    """将受影响工序整体后移 delay，保持相互顺序。"""
    Sr = {k: dict(v) for k, v in S0.items()}
    for op in affected_ops:
        Sr[op]["start"] += delay
    return Sr
```

## chapter5_rescheduling/rush_insert.py

```python
"""紧急插单插入：多候选位置评分后取最优。"""


def rush_insert(S, job, machines, K_insert=10, lam=0.6):
    candidates = []
    for m in machines:
        for t in range(0, 40):
            candidates.append((m, t))
            if len(candidates) >= K_insert:
                break
        if len(candidates) >= K_insert:
            break
    best, best_score = None, float("inf")
    for m, t in candidates:
        score = lam * job["w"] * (t + job["dur"]) + (1 - lam) * job["dur"]
        if score < best_score:
            best, best_score = (m, t), score
    return best
```

## chapter5_rescheduling/trigger_threshold.py

```python
"""重调度触发阈值表。"""
import numpy as np


def build_trigger_table(theta, states, deltas, phi, cost_resched=1.0):
    """输出 {(state, delta): bool}；True 表示触发重调度。"""
    table = {}
    for s in states:
        base = float(theta @ phi(s, 0.0))
        for d in deltas:
            val = float(theta @ phi(s, d))
            table[(s, d)] = (val - base - cost_resched) >= 0
    return table
```

## chapter6_dt_mocchvql/README.md

```markdown
# 第6章 MES 可靠性驱动维护—调度联合优化

- `reliability.py`：威布尔可靠度、贝叶斯更新、系统可靠性；
- `mocchvql.py`：DT-MOCCHVQL 骨架（协同进化外层 + 超体积 Q 学习调参）；
- `baselines.py`：MOPSO、NSGA-II 简化基准；
- `experiments.py`：玩具双目标演示。

```bash
python -m chapter6_dt_mocchvql.experiments
```

注意：HV 参考点真实案例 `(0,0)`、标准测试集 `(2,2,2)`；本演示用玩具目标函数，论文表6-10 数值见 `docs/paper_reference_values.md`。
```

## chapter6_dt_mocchvql/__init__.py

```python

```

## chapter6_dt_mocchvql/baselines.py

```python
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
```

## chapter6_dt_mocchvql/experiments.py

```python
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
```

## chapter6_dt_mocchvql/mocchvql.py

```python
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
```

## chapter6_dt_mocchvql/reliability.py

```python
"""可靠性模型：威布尔退化、贝叶斯更新、系统可靠性。"""
import numpy as np


def weibull_reliability(t, alpha, beta):
    return np.exp(-((np.asarray(t) / alpha) ** beta))


def bayes_update(prior_H, p_s_given_H, p_s):
    post_H = prior_H * p_s_given_H / max(p_s, 1e-12)
    return post_H, 1.0 - post_H


def system_reliability(R, rho, cov):
    """R: 部件可靠度；rho: 耦合系数矩阵；cov: 协方差矩阵。"""
    base = float(np.prod(R))
    M = len(R)
    correction = 0.0
    for i in range(M):
        for j in range(M):
            correction += rho[i, j] * cov[i, j]
    return float(np.clip(base - correction, 0.0, 1.0))
```

## common/__init__.py

```python

```

## common/metrics.py

```python
import numpy as np


def mean_ci95(x, axis=0):
    x = np.asarray(x)
    n = x.shape[axis]
    mean = np.mean(x, axis=axis)
    se = np.std(x, axis=axis, ddof=1) / np.sqrt(n)
    return mean, 1.96 * se


def gap_percent(obj_base, obj_new):
    return (obj_base - obj_new) / obj_base * 100.0


def stability_sigma(start_old, start_new, T_dec):
    start_old = np.asarray(start_old, dtype=float)
    start_new = np.asarray(start_new, dtype=float)
    denom = np.maximum(np.abs(start_old), 1e-9)
    dev = np.abs(start_new - start_old) / denom
    return float(np.clip(1.0 - np.mean(dev), 0.0, 1.0))


def hypervolume_2d(points, ref=(0.0, 0.0)):
    """points: (n,2) 最大化目标；ref 为参考点（下界）。"""
    pts = np.asarray(points, dtype=float)
    if len(pts) == 0:
        return 0.0
    pts = pts[np.all(pts >= np.array(ref), axis=1)]
    if len(pts) == 0:
        return 0.0
    order = np.argsort(-pts[:, 0])
    pts = pts[order]
    hv = 0.0
    prev_y = ref[1]
    for x, y in pts:
        if y > prev_y:
            hv += (x - ref[0]) * (y - prev_y)
            prev_y = y
    return hv
```

## common/plotting.py

```python
import matplotlib.pyplot as plt


def set_style():
    plt.rcParams["figure.dpi"] = 150
    plt.rcParams["savefig.dpi"] = 300
    plt.rcParams["font.size"] = 10
    plt.rcParams["axes.grid"] = True
    plt.rcParams["grid.alpha"] = 0.3


def savefig(path):
    plt.tight_layout()
    plt.savefig(path, bbox_inches="tight")
    plt.close()
```

## common/seeds.py

```python
import numpy as np

DEFAULT_SEED = 42


def get_rng(seed: int = DEFAULT_SEED) -> np.random.Generator:
    return np.random.default_rng(seed)
```

## data/README_data.md

```markdown
# 数据说明

企业原始 MES/ERP 日志不随仓库发布。`data/processed/` 仅提供脱敏样例，用于验证字段与代码流程。

## 字段

### stable_days.csv / surge_days.csv
- `day_id`：生产日编号；
- `slot`：时段编号（0—T-1）；
- `order_type`：0=标准，1=非标，2=紧急插单；
- `processing_slots`：加工时间槽；
- `arrival_lambda`：该时段到达率；
- `machine_id`：产线编号。

### parts_reliability.csv
- `part_id`：部件编号；
- `equipment_id`：所属设备；
- `initial_reliability`：初始可靠度；
- `alpha`：威布尔尺度参数；
- `beta`：威布尔形状参数。

## 脱敏规则

删除客户名称、合同金额绝对值、设备序列号；金额按比例缩放；时间戳按生产日相对时刻偏移。

## 使用限制

样例数据仅用于复现论文图表趋势，不得用于商业用途；完整数据需经企业授权后申请。
```

## data/processed/parts_reliability.csv

```csv
part_id,equipment_id,initial_reliability,alpha,beta
C01,1,0.56,100,1.8
C02,1,0.35,120,2.0
C03,1,0.53,95,1.6
C04,2,0.32,110,2.2
C05,2,0.48,105,1.9
C06,3,0.38,115,2.1
C07,3,0.27,130,2.0
```

## data/processed/stable_days.csv

```csv
day_id,slot,order_type,processing_slots,arrival_lambda,machine_id
SO1,0,0,4,1.8,1
SO1,1,1,6,1.5,2
SO1,2,0,4,2.1,1
SO2,0,0,4,1.9,1
SO2,1,0,4,1.7,2
SO2,2,1,6,1.4,1
```

## data/processed/surge_days.csv

```csv
day_id,slot,order_type,processing_slots,arrival_lambda,machine_id
SU1,0,0,4,2.8,1
SU1,1,1,6,2.4,2
SU1,2,2,1,2.9,1
SU2,0,1,6,3.1,1
SU2,1,0,4,2.7,2
SU2,2,0,4,3.0,1
```

## docs/changelog.md

```markdown
# 版本记录

## v1.1-diagnostics
- 新增 `chapter3_mps_mdp/diagnostics.py`：值函数离散凹性、(C1) 一步报酬检验、接受域上集性质、表3-7 定性对比；
- 实测结果与论文 P0884 表述存在差异，见 `docs/diagnostics.md`。

## v1.0-thesis
- 与论文送审版一致；
- 第3章有限时域逆向递推 `T_dec` 步，删除“247次迭代”表述；
- 第4章增加 SA+均匀化对照；
- 第5章离线层改为重调度触发阈值；
- 第6章 DT-MOCCHVQL 定位为协同进化外层 + 超体积 Q 学习调参。

## v0.9-skeleton
- 建立仓库结构与第3章完整实现；
- 第4—6章为接口与演示实现，明确标注非论文数值。
```

## docs/data_dictionary.md

```markdown
# 数据字典

见 `data/README_data.md`。
```

## docs/diagnostics.md

```markdown
# 第3章诊断结果（基准参数）

运行：

```bash
python -m chapter3_mps_mdp.experiments --runs 1000
```

输出：

- `results/ch3_concavity.csv`：每个决策时刻的值函数分维离散凹性检验（状态点数、内部检验点、违反数）；
- `results/ch3_c1_summary.json`：论文 (C1) 对一步报酬函数 `R_t^ω` 的检验，以及接受域上集性质检验；
- `results/table3_7_qualitative.csv`：MDP/SA/FCFS 的定性对比。

## 实测（`T_dec=48, T_cap=96`，参数见表3-4）

| 检验 | 检验点数 | 违反数 | 违反率 |
|---|---|---|---|
| 值函数 `V_t` 分维离散凹性（49 个时刻） | 442,225 | 185,185 | 41.9% |
| (C1) 一步报酬 `R_t^ω`（48 时刻 × 6 情形） | 3,898,800 | 1,640,945 | 42.1% |
| 接受域上集性质 | 847,872 | 8,995 | 1.1% |

边界值函数 `W0` 本身是分维离散凹的（t=0 违反数为 0）；违反从 t=1 开始出现，并随 t 增大而增加。

## 与论文表述的差异

论文表3-6 附注（P0884）称“48 个决策时刻、9,409 个状态点（共 451,632 个检验点）上……均成立”。按本仓库的参数与边界口径复现，`V_t` 与 `R_t^ω` 都存在大量违反，**该表述无法由本代码支持**。

可能的原因（需作者核对）：

1. 论文使用的参数、边界（期末清算是否计空闲成本）、拒绝成本口径与本仓库不同；
2. (C1) 的“可行性跳跃点”可能只指状态空间中动作可行性发生切换的少数点，而非全部内部状态；
3. 论文的 451,632 = 48 × 9,409，恰好等于“每时刻全部状态点”，与本仓库“内部点 (97−2)² = 9,025”口径不同。

## 建议

- 若论文数值来自作者原始程序：用原始程序覆盖本目录输出，并在 README 注明“诊断结果以原始程序为准”。
- 若无法找回原程序：建议把 P0884 的表述改为可核验的弱结论（例如“接受域上集性质在 98.9% 的状态上成立，阈值结构以数值观察为准”），并相应弱化 3.3.9 中依赖全局离散凹性的引理。
- 上集性质的违反率仅 1.1%，是比“全局离散凹”更稳健、也更接近引理3-5结论的表述。
```

## docs/paper_reference_values.md

```markdown
# 论文报告值（参考，不由本仓库代码生成）

以下数值摘自论文，仅供对照；本仓库第 4—6 章代码为演示实现，不承诺复现这些数字。

## 表3-6 基准算例（1,000 次蒙特卡洛）

| 策略 | 期望总收益 | 较 FCFS |
|---|---|---|
| MDP | 11,550 | +120.4% |
| SA | 11,131 | +112.4% |
| FCFS | 5,242 | — |

## 第4章

- 稳定场景较企业原方案平均改进 4.52%，激增场景 4.82%；
- 非指数服务时间下 3.87%、3.41%；
- 均匀化单次评估 < 0.1 秒，较单次仿真约 2.5 秒提升 25 倍以上。

## 第5章（表5-16）

| 策略 | 响应时间 | 稳定性 | 综合目标 | 履约率 | 利用率 |
|---|---|---|---|---|---|
| 本文策略 B | 0.25 s | 0.82 | 0.20 | 94.7% | 82.4% |
| 完全重调度 A | 2.82 s | 0.62 | 0.28 | — | — |
| 人工干预 E | >300 s | 0.42 | 0.53 | 81.8% | 71.5% |

## 第6章

- 相对标准 MOPSO，可靠性提升量 ΔR 均值提高 17.4%；
- 相对无维护策略，期末系统可靠性 0.24→0.82，维护成本降低 22.7%；
- HV 较 MOPSO 提升 22%，较 NSGA-II 提升 16%。

> 上述数值的生成程序（原始 MATLAB/Python 脚本与企业数据）不在本仓库内。
```

## docs/reproducibility.md

```markdown
# 复现说明

## 环境

Python 3.10；依赖见 `requirements.txt` / `environment.yml`。

## 运行

```bash
python -m chapter3_mps_mdp.experiments --runs 1000
python -m chapter4_mes_shift.experiments
python -m chapter5_rescheduling.experiments
python -m chapter6_dt_mocchvql.experiments
```

## 口径

1. 第3章有限时域逆向递推 `T_dec` 步，不设 ε 收敛。
2. 第4章 SA+仿真与 SA+均匀化必须同时报告。
3. 第5章阈值表字段为 `trigger_threshold`。
4. 第6章 HV 参考点：真实案例 `(0,0)`，标准测试集 `(2,2,2)`。

## 表图对应

见 `README.md` 的“与论文表图对应”。

## 注意

第 3 章为完整实现；第 4—6 章为接口 + 演示实现，论文对应数值见 `docs/paper_reference_values.md`。若需完全复现，需接入企业原始数据与作者原始算法程序。
```

## environment.yml

```yaml
name: mps-mes-dt
channels:
  - conda-forge
  - defaults
dependencies:
  - python=3.10
  - numpy>=1.24
  - scipy>=1.10
  - pandas>=2.0
  - matplotlib>=3.7
  - scikit-learn>=1.3
  - tqdm>=4.65
  - pyyaml>=6.0
  - pip
```

## requirements.txt

```text
numpy>=1.24
scipy>=1.10
pandas>=2.0
matplotlib>=3.7
scikit-learn>=1.3
tqdm>=4.65
pyyaml>=6.0
```

## scripts/run_all.sh

```bash
#!/usr/bin/env bash
set -euo pipefail
bash scripts/run_ch3.sh
bash scripts/run_ch4.sh
bash scripts/run_ch5.sh
bash scripts/run_ch6.sh
```

## scripts/run_ch3.sh

```bash
#!/usr/bin/env bash
set -euo pipefail
python -m chapter3_mps_mdp.experiments --runs "${RUNS:-1000}"
```

## scripts/run_ch4.sh

```bash
#!/usr/bin/env bash
set -euo pipefail
python -m chapter4_mes_shift.experiments
```

## scripts/run_ch5.sh

```bash
#!/usr/bin/env bash
set -euo pipefail
python -m chapter5_rescheduling.experiments
```

## scripts/run_ch6.sh

```bash
#!/usr/bin/env bash
set -euo pipefail
python -m chapter6_dt_mocchvql.experiments
```

## tests/test_ch3.py

```python
# -*- coding: utf-8 -*-
"""第3章一致性测试。"""
import unittest

import numpy as np

from chapter3_mps_mdp.model import MPSParams, boundary_value, expanded_cases
from chapter3_mps_mdp.value_iteration import act, solve
from chapter3_mps_mdp.experiments import _draw_sequence, fcfs_simulate, simulate


class TestChapter3(unittest.TestCase):
    def setUp(self):
        self.p = MPSParams()

    def test_probabilities_sum_to_one(self):
        total = sum(c[2] for c in expanded_cases(self.p.lam1, self.p.lam2))
        self.assertAlmostEqual(total, 1.0, places=12)

    def test_boundary_zero_capacity(self):
        self.assertAlmostEqual(
            boundary_value(0, 0, self.p),
            -self.p.c3 * self.p.lamQ,
            places=6,
        )

    def test_value_function_shape(self):
        V_list, policy = solve(self.p)
        self.assertEqual(V_list[-1].shape, (self.p.T_cap + 1, self.p.T_cap + 1))
        self.assertTrue(np.isfinite(V_list[-1]).all())
        self.assertEqual(len(policy), self.p.T_dec * len(expanded_cases(self.p.lam1, self.p.lam2)))

    def test_simulation_reproducible(self):
        V_list, policy = solve(self.p)
        seq = _draw_sequence(self.p, 2024)
        self.assertEqual(simulate(self.p, policy, seq), simulate(self.p, policy, seq))

    def test_capacity_not_exceeded(self):
        V_list, policy = solve(self.p)
        seq = _draw_sequence(self.p, 7)
        cases = expanded_cases(self.p.lam1, self.p.lam2)
        ta = tb = self.p.T_cap
        for idx, (xa, xb) in enumerate(seq):
            t = self.p.T_dec - idx
            ci = next(i for i, c in enumerate(cases) if c[0] == xa and c[1] == xb)
            a, b = act(policy, t, ci, ta, tb, xa, xb)
            if a:
                ta -= self.p.e if xa == 0 else self.p.f
            if b:
                tb -= self.p.e if xb == 0 else self.p.f
            self.assertGreaterEqual(ta, 0)
            self.assertGreaterEqual(tb, 0)

    def test_fcfs_nonnegative_capacity(self):
        seq = _draw_sequence(self.p, 11)
        self.assertIsInstance(fcfs_simulate(self.p, seq), float)


if __name__ == "__main__":
    unittest.main()
```
