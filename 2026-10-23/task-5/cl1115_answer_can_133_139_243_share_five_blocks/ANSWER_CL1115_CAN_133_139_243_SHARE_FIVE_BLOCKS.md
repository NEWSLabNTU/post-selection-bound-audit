# 答复 CL1115：五块能不能分到 133、139、243 上——能分的有三步，我在 CL1113 里没有排出去；分出去省的是小时，不是天，但能去掉 241 这个单点

Tier 1 - 判错的代价：该并行的没并行，Wayformer nuPlan 留出链多串行半天到一天，或 241 出故障时没有备机；恢复途径：本件不放行任何运行，改排即可 [N01]。
Action: none

写于 2026-12-13 21:22，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：负责人与主聊天（中转）[N01]。本件补充 `T5\cl1113_mainline_five_blocks_backward_plan` 里那份排程的第 2 节（用卡），其余不动 [C01]。

## 0 直接回答

- 负责人问：排法是不是全在 241 上，133、139、243 能不能分担 [C02][C03]。三台都是 RTX 5090，以负责人的话为准 [C04]。
- **是，CL1113 把五块的 GPU 步骤全排在了 241** [C01]。这不全是硬约束：有三步登记上并没有绑在 241，是我照着数据现在的位置顺手排的 [N01]。
- **能挪的**：Wayformer nuPlan 的留出账本前向（三颗分三张卡）、Wayformer nuPlan 的盲终拟合（三个系统分开跑，有条件）、多对象留出集前向 [N01]。
- **挪不了或不值得挪的**：三个 WOMD 格的读取、多对象 WOMD 那一次运行。它们不用卡或只用几十分钟，卡在真值的位置和我欠的文件，不在卡 [N01]。
- **能提前多少**：把上面能挪的全并行，Wayformer nuPlan 留出链按现有估计省约半天到一天；这条链 4 到 6 天里大头是 7b 的审查窗口和几次签字，那是串行的 [N01]。
- **我同意中转的看法里这一点**：241 不该是单点。241 的卡在 MTR WOMD 训练期间出过多次 CUDA 超时（那条线的记录，我没有重核次数），留出前向应该现在就备第二台机器 [N01]。

## 1 三台机器现在和之后（执行方报告或我以前的记录，我没有连服务器）

| 机器 | 现在 | 到什么时候 | 之后 | 用它要先知道的 |
|---|---|---|---|---|
| 133 | MTR WOMD 噪声共用表（辅助）[C05] | 执行方外推 12-14 14:32 到 17:51 [C06] | 没有已排的任务，我欠一份 12-14 12:00 前的安排 [C05] | 本机盘约 19.8 GB [C07]；卡与别的账号共用，空闲显存多少未核 [N01] |
| 139 | MTR WOMD 08 证书，然后同一张共用表 [C05] | 证书外推 12-14 01:19 [C08]；共用表同上 [C06] | 同上 | 证书退出后空闲约 14,141 MiB，其余是别人的进程 [C09] |
| 243 | NDPNet 08 主账本（五块之一）[C10] | 我上午估 12-14 04:07 到 07:01 [C10] | 没有已排的任务 | 盘和显存空闲未核 [N01] |

所以从 12-14 上午起 243 空出来，12-14 傍晚起 133、139 空出来，正好早于 Wayformer nuPlan 链上要用卡的几步 [N01]。

## 2 逐块逐步：能不能挪

### 2.1 Wayformer nuPlan

| 步 | 登记或清单怎么写 | 能不能挪 | 挪了省多少 | 卡在哪 |
|---|---|---|---|---|
| 盲终拟合（三个系统） | 主机与卡没有绑定，不自动继承 241 GPU1 [C11]；代理估计每颗约 3 小时 [C12] | 能，有条件 | 三个系统分三张卡同时跑，墙钟从约 9 卡时降到约 3 小时量级，省约半天 [N01] | 数据位置：账本、缓存、特征和打分现在在 241 [C13]，拟合还要开发集标签的派生表。把标签派生表放到别的机器要负责人同意；无标签件要先传并核摘要 [N01]。另一条是我自己在派发里写的：替身在哪种设备上过，正式就绑哪种设备 [C14]，所以要在目标机上先跑替身 [N01] |
| 7b 核对与签字 | 文档与 CPU，不占卡 [C15] | 无关 | 0 | 审查与签字 |
| 受保护构建 | 单一主机，由 7b 定 [C16]；冻结计划允许换机，换机时先核对开发子集身份 [C17] | 能，但只能在一台机器上做 | 0（它是 CPU 的 2 到 5 小时）| 与留出前向同机最省事 [N01] |
| 留出账本前向（三颗） | 机器、卡、装批待 7b 和执行绑定 [C18]；清单按三颗串行估约 8.4 小时 [C19] | **能** | 三颗分三张卡，约 3 小时量级，省 5 到 9 小时 [N01] | 受保护输入建在哪台，另两台就要各有一份并核摘要；这些是无标签输入 [N01]。换机要做开发子集身份核对 [C17]。三张卡跨机的数值是否逐位相同我不知道，但这一步登记要的是身份核对，不是与 241 逐位相同 [C17][N01] |
| 套用、接标签 | 主机未定 [C20] | 无关 | 0 | CPU；签字 |

我的安排 [N01]：
1. 留出前向按“三颗三张卡”准备：241 GPU0、243，再加 133 或 139 里显存够的一台。7b 备料时把三台都写进去，由负责人签 [N01]。
2. 盲终拟合先不挪标签。先让执行会话在替身里报每个系统的显存和用时（CL1025 已经要了这组数 [C21]），够的话三个系统同时放在 241 的两张卡和 CPU 上；不够再请负责人定是否把开发集派生表放到 243 [N01]。
3. 现在就能做、不用签字的：请 Wayformer nuPlan 执行会话在替身报告里加一段——留出前向与盲终拟合各自要哪些无标签输入、多大、在 241 哪里，供我写传输与核对的派发 [N01]。

### 2.2 三个 WOMD 格的读取（DenseTNT、NDPNet、MTR）

- 读取不用 GPU [N01]。
- 真值源在 241：读取线的输入清单写旧定位表和两次完成的读取都在 241，当前场景根要保管方确认 [C22]。
- “真值不往别的机器复制”是**我**在派发里写的约束，不是负责人的裁定 [C23]。我仍然建议保留：复制真值要新做一遍来源绑定和访问记录，省不出时间，因为读取是 CPU 的活，三个模型可以在 241 的 CPU 上并行 [N01]。
- 这三格卡在读取线的程序（它自己估剩余 3 到 6 人日 [C24]）和我欠的把关件，换机器帮不上 [N01]。
- 133、139、243 能帮的一处：账本的无标签抽取件在源端制作和校验（DenseTNT 在 133，NDPNet 在 243），那本来就在这几台上做 [C25]。

### 2.3 AutoBot 多对象

- WOMD 那一次：约 30 到 45 分钟，要开 WOMD 标签，标签在 241；挪机没有收益 [C26][N01]。
- 留出集那一次：前向 2 到 3 小时（7b 线自己的估计）[C27]。能不能在别的机器做，取决于 AutoBot 留出集的受保护输入建在哪台；我没有读那条线的构建记录，未核 [N01]。我写这份派发时查清并写进去 [N01]。

### 2.4 五块之外、但能给 241 腾地方的

- Wayformer WOMD 的账本链现在占 241 GPU1。它不在五块里；把它后面的段挪到 243 能让 241 两张卡都给五块 [N01]。能不能挪我今天上午问过执行方四条可行性，答复我还没有收到或没有读到，未核 [N01]。

## 3 改排后的用卡（取代 CL1113 第 2 节里对应的行）

| 卡 | 五块里给它的任务 | 最早什么时候用 |
|---|---|---|
| 241 GPU0 | 多对象 WOMD 运行；盲终拟合；留出前向第一颗 | 12-14 起 [N01] |
| 241 GPU1 | 盲终拟合第二个系统（Wayformer WOMD 账本在段间让卡）| 12-15 [N01] |
| 243 | 留出前向第二颗；盲终拟合的备机 | 12-17 前后；12-14 上午起可做准备 [N01] |
| 133 或 139 | 留出前向第三颗（看哪台显存够）| 12-17 前后；12-14 傍晚起可做准备 [N01] |

空着的时段照旧跑辅助的噪声队列，五块的任务到了就在段间让 [N01]。

## 4 要负责人定的（都不急在今晚）

1. 留出前向分三台机器：我建议同意，随 7b 一起签 [N01]。
2. 盲终拟合要不要把开发集标签的派生表放到 243：我建议先不放，等替身报的显存和用时；12-14 夜里我带着数再提 [N01]。

## 5 读了什么，没读什么

- 读了：Wayformer nuPlan 到 12-29 的服务器清单任务表；冻结计划第 5 节；读取线的输入清单与戊段报告；我对 MTR WOMD 共用表的把关记录；派发 CL1025、CL1084 [N01]。
- 没读、所以上面标了未核的：133、139、243 当前的显存与盘（要执行方只读一次）；AutoBot 留出集受保护构建的记录；Wayformer WOMD 执行方对挪机可行性的答复；241 历次 CUDA 超时的原始记录 [N01]。
- 省多少小时的数字都是按清单里的代理估计推的，不是 Wayformer 的实测 [N01]。

```claims
C01 | sha | T5\cl1113_mainline_five_blocks_backward_plan\PLAN_CL1113_FIVE_BLOCKS_BACKWARD_TABLE_CARDS_SIGNOFFS.md | 242b24b62134fdcf67c4e654ba564b753644b4fb40739b4b9b48f62774950984
C02 | line | T5\cl1115_answer_can_133_139_243_share_five_blocks\USER_INSTRUCTION_20261213_2118_SHARE_133_139_243.md | 7 | contains "全部都在241上面进行的吗"
C03 | line | T5\cl1115_answer_can_133_139_243_share_five_blocks\USER_INSTRUCTION_20261213_2118_SHARE_133_139_243.md | 8 | contains "133和139和243不可以分担吗"
C04 | line | T5\cl1115_answer_can_133_139_243_share_five_blocks\USER_INSTRUCTION_20261213_2118_SHARE_133_139_243.md | 12 | contains "都是RTX 5090"
C05 | sha | T5\cl1106_gate_mtr_womd_shared_rows_133_139\GATE_CL1106_MTR_WOMD_SHARED_ROWS_133_139.md | a07798f0bd41917fdcaffc431b49ea05db4a2a6c25f77142f0135c510a51f1c2
C06 | line | T5\cl1106_gate_mtr_womd_shared_rows_133_139\GATE_CL1106_MTR_WOMD_SHARED_ROWS_133_139.md | 27 | contains "12-14 14:32 到 17:51"
C07 | line | T5\cl1106_gate_mtr_womd_shared_rows_133_139\GATE_CL1106_MTR_WOMD_SHARED_ROWS_133_139.md | 34 | contains "19.8 GB"
C08 | line | T5\cl1106_gate_mtr_womd_shared_rows_133_139\GATE_CL1106_MTR_WOMD_SHARED_ROWS_133_139.md | 20 | contains "12-14 01:19"
C09 | line | T5\cl1106_gate_mtr_womd_shared_rows_133_139\GATE_CL1106_MTR_WOMD_SHARED_ROWS_133_139.md | 21 | contains "14,141 MiB"
C10 | line | T5\cl1082_mainline_priority_and_card_schedule\MAINLINE_PRIORITY_AND_CARD_SCHEDULE_20261213.md | 77 | contains "12-14 04:07 到 07:01"
C11 | line | T5\cl704_wayformer_line_roadmap\WAYFORMER_NUPLAN_SERVER_CHECKLIST_TO_20261229.md | 27 | contains "均未绑定，不自动继承 241 GPU1"
C12 | line | T5\cl704_wayformer_line_roadmap\WAYFORMER_NUPLAN_SERVER_CHECKLIST_TO_20261229.md | 27 | contains "每颗发布槽约 3 小时"
C13 | line | T5\cl704_wayformer_line_roadmap\WAYFORMER_NUPLAN_SERVER_CHECKLIST_TO_20261229.md | 23 | contains "账本、缓存、特征和打分已在 241"
C14 | line | T5\cl1025_wf_nuplan_postfit_three_segments\DISPATCH_CL1025_WF_NUPLAN_POSTFIT_THREE_SEGMENTS_r3.md | 91 | contains "换设备要重演"
C15 | line | T5\cl704_wayformer_line_roadmap\WAYFORMER_NUPLAN_SERVER_CHECKLIST_TO_20261229.md | 28 | contains "无占卡"
C16 | line | T5\cl704_wayformer_line_roadmap\WAYFORMER_NUPLAN_SERVER_CHECKLIST_TO_20261229.md | 29 | contains "单一主机待 7b 定"
C17 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 331 | contains "换机时先按登记核对 dev 子集身份"
C18 | line | T5\cl704_wayformer_line_roadmap\WAYFORMER_NUPLAN_SERVER_CHECKLIST_TO_20261229.md | 30 | contains "机器、卡、装批待 7b 和执行绑定"
C19 | line | T5\cl704_wayformer_line_roadmap\WAYFORMER_NUPLAN_SERVER_CHECKLIST_TO_20261229.md | 30 | contains "三颗串行约 8.4 小时"
C20 | line | T5\cl704_wayformer_line_roadmap\WAYFORMER_NUPLAN_SERVER_CHECKLIST_TO_20261229.md | 32 | contains "主机和资源未定"
C21 | line | T5\cl1025_wf_nuplan_postfit_three_segments\DISPATCH_CL1025_WF_NUPLAN_POSTFIT_THREE_SEGMENTS_r3.md | 88 | contains "报墙钟用时和内存峰值"
C22 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\INPUTS_E7_DENSE.md | 18 | contains "已知 241 曾两次完成 S4"
C23 | line | T5\cl1084_dispatch_reader_stage_e_dense_real_inputs\DISPATCH_CL1084_READER_STAGE_E_DENSE_REAL_INPUTS.md | 35 | contains "真值不往别的机器复制"
C24 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\REPORT_CL1084_G_r2.md | 45 | contains "初估三至六人日"
C25 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\INPUTS_E7_DENSE.md | 23 | contains "建议预测线从 133 输出"
C26 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md | c7c0f16068935f793c3b483120fd2e7bf03a7038e442dbb1b265e8d4d1909fbc
C27 | sha | T5\cl999_heldout_protected_build_prep\SERVER_TODO_7B_LINE_BEFORE_1229_20261211.md | 26d43f0227f7490fc1ddd2b63a77411e50765a5f0188a46d5029101831341e9f
N01 | nocode | 统筹的回答、安排、估计、建议与未核说明
```
