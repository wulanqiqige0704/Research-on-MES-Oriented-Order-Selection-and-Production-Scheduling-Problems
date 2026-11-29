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
