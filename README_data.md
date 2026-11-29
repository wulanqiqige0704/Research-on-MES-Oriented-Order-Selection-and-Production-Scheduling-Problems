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
