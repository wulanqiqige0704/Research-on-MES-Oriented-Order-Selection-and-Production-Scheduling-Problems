# 第5章 MES 外生扰动重调度

- `lspi.py`：LSPI 离线学习；
- `trigger_threshold.py`：重调度触发阈值表（字段 `trigger_threshold`）；
- `right_shift.py`、`local_exchange.py`、`rush_insert.py`：三类局部修复；
- `experiments.py`：合成场景演示。

```bash
python -m chapter5_rescheduling.experiments
```

注意：离线层不重复第3章 MPS 订单接受决策；论文表5-16 的数值见 `docs/paper_reference_values.md`，本脚本只演示算法流程，不冒充论文结果。
