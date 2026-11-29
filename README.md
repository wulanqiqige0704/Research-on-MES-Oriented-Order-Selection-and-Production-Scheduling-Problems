# 第6章 MES 可靠性驱动维护—调度联合优化

- `reliability.py`：威布尔可靠度、贝叶斯更新、系统可靠性；
- `mocchvql.py`：DT-MOCCHVQL 骨架（协同进化外层 + 超体积 Q 学习调参）；
- `baselines.py`：MOPSO、NSGA-II 简化基准；
- `experiments.py`：玩具双目标演示。

```bash
python -m chapter6_dt_mocchvql.experiments
```

注意：HV 参考点真实案例 `(0,0)`、标准测试集 `(2,2,2)`；本演示用玩具目标函数，论文表6-10 数值见 `docs/paper_reference_values.md`。
