# A 输入候选 lidar 过滤与匹配规则 v1

状态：本地实现规则，等待 fresh Codex 同模型代码复审及后续 Claude 跨模型代码复审。它不授权服务器动作、A 批次、K 冻结或 Y_A 读取。

## 依据与边界

本规则落实 `AMENDMENT_REQUEST.md` 末节已采纳的“方案一收窄版”及用户后续执行澄清。A 提取仍只是候选库存，`formal_data_extract_v5.py` 不改，`A_future_read=false` 不变。

过滤器只接受：

1. A 候选的 `record_id`、`parent_log`、`anchor_timestamp_us`；
2. 已保存的 `skillformer_nuplan_timeline_probe_v2` lidar 时间线摘要。

它不接受或读取 future pose、Y_A、DB、地图、agents/matrix 数组或排除文件。当前实现与测试只用合成数据；没有对真实 A 候选运行。

## 逐条匹配

1. 用 `(parent_log, anchor_timestamp_us)` 重新计算 `record_id`，不一致、重复或父日志缺失均 fail closed。
2. 以保存时间线的 `origin_us` 为 k=0，每 5 秒一个理想网格点。
3. 实际 anchor 匹配到最近理想网格点；距离相等时取较早点。绝对距离必须严格小于 150,000 微秒，否则 fail closed。
4. 时间线的 segment、`grid_points`、`valid_k_ranges` 和有效计数全部从 segment bounds 重新计算并与保存值核对，不能直接信任摘要计数。
5. 只有理想 lidar 窗口 `[t_k−2 s, t_k+3 s]` 完整落在一个相邻帧间隔不超过 150,000 微秒的保存 segment 内，候选才可计入 K 的 A occupancy。其余候选保留结构化排除原因，但不进入 occupancy。

这个 lidar-only 判定不是完整 A 有效性。K 冻结后读取 Y_A 时仍须按实际 anchor 的 lidar、pose 和实际窗口不重叠规则重新筛选；K 不重选，并报告两个总体及低于 `n_min` 的 cell。

## 证据口径

现有回执没有逐条 anchor，因此 Claude 已存的数量只能写“数量初步相符”，不能作为本过滤器与完整规则的正式差异报告。正式逐条比较在 K 冻结前另做；若需要服务器 anchor 或排除记录，必须先取得用户对该次服务器读取的单独批准。

## 失败与 A 批次

先实现过滤是当前执行顺序，不是用户决定中新加的自动硬门槛。若实现、测试或复审卡住，执行者必须停止并询问用户，不得自动把 A 批次判为禁止。

## 复审身份

- 决定文本建议者：Claude；fresh Codex 对决定文本的审查记为跨模型。
- 过滤代码作者：Codex；fresh Codex 代码复审记为同模型 provisional。
- 过滤代码的跨模型复审：留给 Claude，不能用 fresh Codex 代码复审替代。
