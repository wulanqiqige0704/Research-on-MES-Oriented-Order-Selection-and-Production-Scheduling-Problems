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
