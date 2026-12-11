# Q1 自然性不适用分支与子集搜索预算核查

日期：2026-10-15（Asia/Shanghai）。只读核对现有冻结源码与输出；未重跑匹配或分析、未 SSH、未新增预测器前向。只新增本说明，不改变旧注册、代码、输入、输出或 Q2 核心锁定。

## 1. 车辆/自行车没有可计入中心线帧时，实际如何判定

冻结实现与注册中的“不适用”规则一致：

- `matching_subset_v1/returned_server/reference/common.py:256–278`：每帧最近中心线距离不大于 30 m 才计入；`n_counted` 为计入帧数。没有地图线段，或全部帧距离大于 30 m 时，`n_counted=0`，D_max/Phi_max 保留 NaN。这是“不适用”的统计量，不是输入出现非有限值。
- `reference/sD_features.py:94–105`：`lD=lP=True`；只有车辆/自行车且 `n_counted>0` 时才施加几何阈值。最终 `natural = lD and lP and not overlap_fail`。
- `code/subset.py:123–129` 的完整标量重判先检查 `overlap_fail`；若重叠，直接失败；仅在车辆/自行车且 `n_counted>0` 时检查 D_max/Phi_max。否则几何两项不排除。
- `code/subset.py:145–147,178`：重算真实候选的 verdict、逐项核对旧自然性标志，再将该最终布尔值写入 `scalar_audit_*.csv.gz` 的 `natural` 列。

因此，**几何两项不适用且未触发重叠排除时，scalar_audit 确实记录 natural=1；并非没有中心线就必然 natural=1。** 本列只能解释为“通过已定义筛查”，不代表地图放置已经认证为自然。

只统计输入字段，结果如下。候选键为 `(window_id, rank)`；scalar_audit 与原候选表的最终 natural 字段逐项比较，四份不一致均为 0。

|模型/范围|全部合法候选|其中车辆/自行车|车辆/自行车 n_counted=0|其中 natural=1|其中 overlap_fail=1|
|---|---:|---:|---:|---:|---:|
|SF 全部|9516|5353|67|67|0|
|SF main 目标|4258|2556|51|51|0|
|SF swap 目标|5258|2797|16|16|0|
|WF 全部|9025|4562|64|64|0|
|WF main 目标|4056|2109|48|48|0|
|WF swap 目标|4969|2453|16|16|0|

上述 n_counted=0 的实例类型全为 vehicle；它们的 lane_D_fail/lane_Phi_fail 均为 0。实际数据中没有“n_counted=0 且 overlap_fail=1”的实例，故此失败分支的行为依据冻结源码确认，不从这份数据声称已实证覆盖。

匹配后的 `tables/donors_*.csv.gz` 保存了两侧几何计入帧数；sidecar 不保存几何字段，本项数量取自 donor 表。

|份|匹配候选对|其中车辆/自行车对|真实侧 n_counted=0|供体侧 n_counted=0|两侧同时 n_counted=0|
|---|---:|---:|---:|---:|---:|
|SF main|1581|989|3|3|3|
|SF swap|1554|949|2|2|2|
|WF main|1516|803|3|3|3|
|WF swap|1424|754|2|2|2|

来源：原候选字段来自 `C:/Users/12254/Documents/Codex/2026-10-07/referenced-chatgpt-conversation-this-is-an-4/outputs/matching_precount_v1/server/work/cands_{SF,WF}.csv.gz`；标量审计、配对表与上述源码均来自 `C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/matching_subset_v1/returned_server/`。

相关源码与该目录 `PROTOCOL_FREEZE.json` 的哈希均一致：

|文件|SHA256|
|---|---|
|reference/common.py|5dd1a52414056c27a14333f129427ff713ca5097d76bbbcb3d25f7912facc597|
|reference/sD_features.py|312821585ec8fc7f30d9f5fbb751c3b63cc1ce93dbf8723ee70f1c8d82b8929b|
|reference/sF_precount.py|7f19a9a76c260e2ea998bb88aa8326ade752e57d4eb1fbf8fe34e810ce386965|
|code/subset.py|fe1a5d54f8a7844eba94fe12507ffd4fe709445aaca9b1e6ad8a27401f117039|

## 2. n_subset≤64 的窗口与共同预算

来源为 `C:/Users/12254/Documents/Codex/2026-10-14/zhe-g/outputs/q1_subset_comparison_v1/results/window_statistics.csv`。仅按模型、角色、eligible 与动作计数字段统计，WF 的两个指标共享同一窗口结构，使用 top1 行去重计数。

|份|合格窗口|n_subset≤64 的窗口|占比|n_subset=64|其中完整集与子集动作数相同|M′=min(64,n_subset) 不一致数|
|---|---:|---:|---:|---:|---:|---:|
|SF main|195|79|40.513%|0|4|0|
|SF swap|204|72|35.294%|0|2|0|
|WF main|192|81|42.188%|0|4|0|
|WF swap|196|81|41.327%|0|3|0|

冻结 `compare.py:316–330` 对配对子集、自然筛查集和完整集使用同一个 M′。`subset_stats.py:18–35` 计算从各动作集合均匀无放回抽取 M′ 个动作时 `max(0, 最大收益)` 的期望。

- 对 n_subset≤64 的窗口，M′=n_subset，子集内确实枚举全部动作并取最优（同时允许不动）；因此子集统计在这些窗口没有剩余的动作抽样不确定性。
- 完整集仍使用同一个 M′，按完整动作集合均匀无放回搜索；上表少量两集合动作数完全相同的窗口，两者也都全取。完整集动作数更大时，完整集并未全取。
- 这是预登记的**同搜索次数**比较，不能改称两个集合各自的完整 oracle 最大值比较，也不能把差额直接解释成有用候选占比。
- “子集全取、完整集随机搜索”并不必然让统计量偏向子集。固定 M′ 时，扩大的集合既可能添加高收益动作，也可能稀释高收益动作，期望最大值不存在集合包含所蕴含的单调方向。例如 M′=1，子集 `{1}` 与完整集 `{1,0}` 的期望为 1 和 0.5；子集 `{0}` 与完整集 `{0,1}` 的期望为 0 和 0.5。
- 因此应如实披露上述预算结构，不说“预算必然有利于子集”，不把子集/完整集比值限制在 [0,1]。本核查不改变已经完成的估计量或结果。

## 3. 交付说明

本次无工程停止条件、无新前向、无阈值或口径调整。车辆几何不适用分支已由冻结源码与实际输入字段交叉确认；共同预算已由冻结代码与每窗口动作计数交叉确认。以上是实现和口径核查，不提供新的机制、等效或可部署收益结论。
