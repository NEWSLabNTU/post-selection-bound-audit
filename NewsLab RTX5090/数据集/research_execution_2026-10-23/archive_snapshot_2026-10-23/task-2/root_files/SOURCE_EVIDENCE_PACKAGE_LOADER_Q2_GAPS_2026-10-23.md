# Source evidence package：loader、Q2复用边界与开放缺口

**本地只读核对｜2026-10-23。** 未连接服务器、未控制转换进程、未运行模型或新增统计实现。本文件不是冻结修订；用户对 `D` 与连续估计的认可仅是方向性意见，正式 STAT D3 仍须在 7b 前审阅冻结。

## 1. UniTraj loader 的实际时间索引

核对版本：`base_dataset.py` SHA256 `baddda02d5e6082d139b5b40b1a9fd67a9dc01f61f828febfcfc84c1e4c69b24`；`config.yaml` SHA256 `78211573b3ecc847cb02903a9e2f7aea014361e484e3aefaa534656c66feb7fc`；Wayformer/AutoBot 文件哈希分别为 `3946d8af...0789d7`、`530427fc...68f30`。

- `config.yaml:14–16` 当前默认 `starting_frame:[0]`、`past_len:21`、`future_len:60`。`base_dataset.py:158–165` 令 `total_steps=81`、`ending_frame=starting_frame+81`，并生成以 `past_len-1=20` 为当前时刻的频率 mask；183–196 对每条轨迹补到 ending frame 后切片 `[starting_frame:ending_frame]`，再把 validity 乘 frequency mask；313 将 `current_time_index=20`。
- 因此，一个输入 ScenarioNet scenario 在当前配置下只产生一个时间中心：其当前时刻是该 scenario 切片第20帧（即 `starting_frame+past_len-1`），不是在同一 scenario 内自动滑动出多个 anchor。`process_data_chunk:120–146` 每源 scenario 只调用一次 `preprocess/process/postprocess`；最终可因多个预测目标输出多个 H5 group，但不是多个时间 anchor。
- `process:361–380` 将 `0..20` 作为历史、`21..80` 作为未来。`get_agent_data:589–596` 从原 validity 得到60帧 `center_gt_trajs_mask`，缺失 future 被置零并保留 mask；650–672 只要求预测目标在当前帧有效且类型在配置白名单。`trajectory_filter:991–1031` 还检查类型、全轨迹 `valid_ratio>=0.5`、车辆移动距离至少2m、当前帧有效；它计算首个 future invalid 的位置但当前未用该值排除目标。故“目标被选中”不等于未来60帧全有效。
- Wayformer/AutoBot 都直接把配置的 `future_len=60` 作为输出长度（`wayformer.py:35`；`autobot.py:175–176`）。ego +3秒评分可以在下游只读取前30个 future steps，但 loader/模型仍要求其输入与张量接口具备60步槽位，并须按 mask 评分；不能由“只评3秒”推出源数据只需+3秒。
- **81帧 anchor-centered scenario 可不改 loader 接入的必要条件，不是PASS结论**：每个待评 anchor 必须被物化为独立 scenario；所需历史落在索引0..20、anchor在20、未来在21..80；metadata、ego/目标轨迹、validity、map crop与 `starting_frame=0` 的语义一致；缺帧/mask和目标过滤满足正式规则；scenario ID/anchor identity 不冲突。当前源码不会从一个长 recording/scenario 自动枚举冻结绝对时间 grid，也不会自行证明源到ScenarioNet映射正确。

## 2. 旧Q2实现可复用部分与新定义缺口

以下仅是 SF/WF 探索实现证据，不能直接当成新 Wayformer/AutoBot 正式链验证。

| 部分 | 旧Q2可定位实现 | 新 signed-response / G_direct 缺口 |
|---|---|---|
| 动作与特征 | `features.py:7–53` 固定 one-swap `(o<K,i>=K)`；`shared120` 含rank、history16的成对值/差/绝对差、ego上下文和当前状态；`build184` 再拼 frozen future16 成对描述。文件 SHA256 `f34ca786...f7988`。 | 正式新链逐维特征白名单、future辅助特征是否允许及其来源、WF/AutoBot native pool/slot映射仍未锁定。旧 future16 不得自动移植。 |
| 目标/损失 | `upstream/train.py:18–43` 使用 exhaustive cached gain `D`；过滤 `|D|>epsilon` 后做 `2×BCE(sign(D))+RankNet`。SHA256 `8be472b5...d0ed`。 | signed-response 与 G_direct 的精确标签、回归/分类目标、loss和epsilon均未正式定义；旧目标不是 G_direct 的当然定义。 |
| 交叉拟合/选步 | `train.py:63–98` 有 outer/inner group隔离、三seed和固定checkpoint；`choose.py:11–27` 用 inner-validation recording等权 raw U 选step，三seed合并。 | 新协议要求按 vehicle-day grouped 5-fold，并区分A线OOF与B线40-day最终拟合；旧recording/group划分与新人口不能自动等价。 |
| 弃权 | `features.py:68–76` / `train.py:47–55`：最大score `<=0` 则no-op，否则argmax；`PROTOCOL.md:11` 同样写定。 | 新 signed-response/G_direct 的score校准、阈值来源、tie及三seed逐策略动作规则仍待锁定，不能沿用0阈值而不修订。 |
| 规则基线 | `make_actions.py:10–15` 实现3秒常速度最近距离 `H_cv`；27–43处理结构no-op及旧策略动作。SHA256 `ba70c254...ce3c`。 | 可作代码参考，但仍需新模型的候选身份、K、输入历史和动作空间契约；旧SF/WF运行不能证明新链正确。 |

## 3. mode-forward 与 larger-K 证据状态

在限定的 `q2_supplement_v3`、既有 outputs 和报告目录中，未找到可将“24/457”和“0.188”连成正式结果的 `mode_forward_v1 r5` 第二轮报告。搜索命中的大量 `0.188...` 是单行 ADE/score 数值，不能当作18.8%机制结论。因此两项数字仍标**来源未核实**；若后续找回原报告，至少需核对文件hash、分母457的资格定义、24的事件定义以及计算脚本。

用户所述旧分解应明确记录为“先切换”项：`R_slot = ADE(y0[m0]) - ADE(y0[m1])`；它与现协议在动作输出上先固定原slot算几何项的分解不是同一中间estimand，不得直接拼接。

索引纠正：2026-10-16 研究日志§三十一的“改K”是研究决定/计划，不是已完成压测结果。现本地能核实的是后续登记文本中的 larger-K 选择规则及源码槽位限制；不能再把“未找到压测结果文件”写成旧决定不存在，也不能把该决定升级为实测证据。

## 4. 待写入执行日志的偏离事实

父协议 `EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md:45` 要求在正式转换 pilot 前冻结并核实配置文件、代码版本、历史/未来长度、采样频率、缺帧判据以及源数据到ScenarioNet的映射，并明确 mini 的21/60帧不能未经核对直接作为本轮配置。当前实际 pilot 已推进，而上述 source→ScenarioNet 映射及历史/未来/缺帧口径尚未以完整证据闭合；这是**待写入日志的前置条件偏离**。它不追认原 Gate F 或科学门已经通过，也不授权改变正在保留的产物；后续应以15-recording绝对时间覆盖诊断和正式配置锁闭合。

