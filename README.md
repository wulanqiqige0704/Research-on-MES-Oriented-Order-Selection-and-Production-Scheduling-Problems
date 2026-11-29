# MPS–MES Cross-Layer Order Selection and Production Scheduling with Digital Twin

本仓库是博士论文《面向制造执行系统的订单选择与生产调度问题研究》的代码托管与复现说明，按论文第 3—6 章组织。

## 状态

| 章 | 内容 | 状态 |
|---|---|---|
| 第3章 | 有限时域 MDP、二维接受域、阈值提取、1,000 次蒙特卡洛 | **可运行；数值受数据与随机种子影响，以论文正文为准** |
| 第4章 | CTMC、均匀化、VNS、SA+仿真/SA+均匀化 | 骨架可运行；队列模型为演示版，需接企业数据校准 |
| 第5章 | LSPI、重调度触发阈值、三类局部修复 | 骨架可运行；场景为合成演示 |
| 第6章 | 威布尔/贝叶斯可靠性、DT-MOCCHVQL、MOPSO/NSGA-II | 骨架可运行；评估函数为演示版 |

> **重要**：第 3 章按论文表3-4 的参数实现，提供表3-6、表3-8 至表3-10 的生成脚本；受随机种子、运行环境与企业数据版本差异影响，复现数值可能与论文存在小幅差异，数值以论文正文为准。第 4—6 章目前是“接口 + 演示实现”，不是论文表4—6 数值的生成程序；若要完全复现，需接入企业原始数据与作者原始算法程序。

## 快速开始

```bash
git clone https://github.com/wulanqiqige0704/Research-on-MES-Oriented-Order-Selection-and-Production-Scheduling-Problems.git
cd Research-on-MES-Oriented-Order-Selection-and-Production-Scheduling-Problems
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


## 与旧版 `Appendix Code.py` 的关系

仓库早期版本中的单文件示例脚本 `Appendix Code.py` 使用 `T=96、f=4、c3=500`，与论文表3-4 的 `T=48、f=6、c3=200` 不一致，仅作历史参考。复现请以本目录下的 `chapter3_mps_mdp/`、`chapter4_mes_shift/`、`chapter5_rescheduling/`、`chapter6_dt_mocchvql/` 为准；建议将旧脚本移入 `legacy/` 或删除，避免两套参数并存。
