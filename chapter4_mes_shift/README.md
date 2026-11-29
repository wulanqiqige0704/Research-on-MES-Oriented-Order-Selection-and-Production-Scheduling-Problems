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
