# calib05 验收后的五点 rchar 重估计划 v1

状态：`LOCAL_ANALYSIS_PLAN_ONLY_WAITING_FOR_A_FIFTH_ACCEPTED_RECEIPT`。

## 输入

- 既有 calib01–03 的 4 份已验收 `parent_receipt.json`。
- 仅在 calib05 工程验收通过后，加入其第 5 份 `parent_receipt.json`。
- 冻结 `parents.csv`、已保存 timeline capture、固定城市 map 字节和现行 rchar 公式。

不打开 DB、地图、排除 JSON、`.npy` 或标签；不连接服务器。

## 输出内容

1. 五个父日志逐项报告 records、rchar、`rchar / records`、shard/map bytes、rchar 上限和实际比例。
2. 报告未加权每条记录值的范围/中位数，以及 `sum(rchar) / sum(records)`；明确这些数包含每父日志固定启动和读取开销，不当作纯边际成本。
3. 用 5 点重新拟合既有三个模型：records+shard、const+records、const+records+shard；报告系数、训练残差、留一误差和条件数，不只报告点估计。
4. 对冻结 352 个 D0/V0/A 父日志重新计算相对现行上限的风险分布，至少报告 `>0.8`、`>1.0`、各角色计数及最高风险清单。
5. D0/V0 使用 `valid_anchors_provisional` 作为规划代理；A 同时报告 `valid_anchors_provisional` 和 `grid_points` 两个代理情景，不把任一情景称作实际 A 记录数。
6. 与四点结果并列比较；不因第五点自动选择模型、修改公式或放宽上限。结果写入 AMENDMENT_REQUEST 的待决事项后交用户决定。

