# A 输入候选 lidar 过滤匹配规则 v2

合同：SF-OBS-BOUNDARY-20261026-v1  
状态：本地实现规则；不授权真实运行、A 批次、K 冻结或 Y_A 读取。

## 1. 科学口径不变

本规则实现用户已采纳的“方案一收窄版”：

- A 提取产物仍只是 input-only 候选库存，A_future_read=false；
- K 占用只计入保存的 lidar 时间线能够证明理想 [-2 s,+3 s]
  窗口完整的候选；
- 不读 future pose、target、DB、地图或数值特征数组；
- K 冻结后的正式 A 仍须按完整位姿与实际不重叠规则复筛，且不据此
  重选 K；
- 当前既有回执只有数量，只能称“数量初步相符”。K 冻结前的正式
  逐条 lidar-vs-full 比较尚未执行；如需服务器 anchor 或排除记录，
  必须另行逐项批准。

formal_a_lidar_filter_v2.py 相对被复审 140 判 BLOCK 的 v1 只做
fail-closed 加固，不改变上述科学解释。

## 2. 候选和时间线身份

候选只允许三个身份字段：

- record_id
- parent_log
- anchor_timestamp_us

record_id 必须等于 canonical JSON
{"parent_log": ..., "anchor_timestamp_us": ...} 的 SHA-256。

保存的 timeline 必须来自 skillformer_nuplan_timeline_probe_v2，合同号
匹配。每个 recording 的 metadata_check 必须：

1. 字段集合完整；
2. 能由保存的 city、shards[*].log_rows 和 shards[*].log 逐项重算；
3. 重算结果与保存结果相同；
4. metadata_verified=true。

缺失、失败或不一致一律拒绝，而不是作为普通排除项。

## 3. 网格原点与匹配

网格原点不信任保存值，必须由 segment bounds 重算：

1. 按保存顺序找到第一个长度至少 2 秒的连续 segment；
2. origin = segment_start + 2 s；
3. 保存的 origin_us 必须与重算值完全相同；
4. 理想网格为 origin + k*5 s。

实际 lidar anchor 映射到最近的理想网格；距离相等时选较早网格；
绝对偏差必须严格小于 150,000 μs。同一父日志的同一 grid_index
最多对应一条候选，即使实际 anchor 和 record_id 不同也不允许重复。
该唯一性在单次列表以及跨 parent-stream chunk 上都保持。

## 4. lidar 完整性

仅当理想网格点的 [t-2 s,t+3 s] 完整位于同一保存 segment 内时，
候选才可计入 K occupancy。segment 之间必须以大于 150,000 μs
的间隙分开。保存的 grid_points、valid_k_ranges、有效数和无效数
都从 segment bounds 与重算原点重新计算后核对。

尾点、历史不足、未来跨断档、anchor 落在断档内均输出确定性原因；
结构、身份、SHA、重复网格或时间线自洽性错误则整体失败关闭。

## 5. 文件边界

- 输入是绝对路径、普通非符号链接文件，逐文件 SHA-256 必须匹配，
  单文件上限 128 MiB；
- candidate index 必须是 canonical JSON；
- 输出必须是现有普通目录下的新绝对路径，以排他创建写入；现有文件
  或悬空 symlink 均拒绝；
- 报告固定写
  formal_lidar_vs_full_rule_comparison =
  NOT_PERFORMED_REQUIRES_SEPARATE_PRE_K_EVIDENCE。

## 6. 审查身份与执行顺序

- 决定文本建议者是 Claude；fresh Codex 的决定文本审查 139 按项目
  口径记为跨模型。
- 代码作者是 Codex；fresh Codex 代码审查 140 及后续 Codex 复审只
  能记同模型 provisional。
- 代码的跨模型复审留给 Claude；不能用同模型复审替代。
- 先完成过滤是当前执行顺序，不是用户科学决定中新加的 A 硬门槛。
  若修复仍卡住，须回报用户，不自动判定 A 批次被禁止。
