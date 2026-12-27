# 派发 CL1116：Wayformer nuPlan 账本前向的跨机数值比对（先 243）——不碰标签；逐位相同才把留出前向分出去

Tier 1 - 判错的代价：把数值不一致的机器用到留出前向上，三颗留出账本出自不同数值路径，那一次留出读数的可比性受损且不能重读；恢复途径：本件只做无标签的开发集小样比对，不放行留出前向，可以重做 [N01]。
Action: run ssh_log.py [C02]

写于 2026-12-13 21:26，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\wayformer_posttraining_ports\policy31\cl1019_fit\REPORT_CL1019_WF31_FIT_r2.md` 的会话（Wayformer nuPlan 执行）[C01]。
转发即可执行。本件不含读真值、读留出、占用别人正在用的卡的任何授权 [N01]。

## 0 为什么做，判据是什么

- 负责人 21:20 定：要分担，先测过数值没有差异 [C03]。背景是今天上午 NDPNet 的账本在没有测过的情况下被发现两次运行不逐位相同 [C04]。
- 我在 CL1115 里提出把留出账本前向的三颗分到 241、243 和 133 或 139 三张卡上 [C05]。本件是它的前置 [N01]。
- **判据：逐位相同** [N01]。已冻结的登记对“换机”写了判据的地方是构建：换机时在新机重建开发子集，对比字节及哈希 [C06]。对“前向换机”登记里没有容差条款 [N01]。冻结计划里那组 1e-4 米、1e-3 米的界是噪声零幅对原生参照的 R 闸，不是跨机判据，我不借用 [C07]。
- **处置（我的决定）**：三颗都逐位相同，且 241 自己重跑也逐位相同，这台机器才进 7b 的备料，由负责人随 7b 签 [N01]。有任何一行不同，这台机器不用，留出前向留在 241 串行跑，代价按清单的估计是多 5 到 9 小时 [C08]；差异的数字我报给负责人，不在这里定容差 [N01]。
- 次序：你手上 CL1025 的盲终拟合替身在先 [C09]。本件的第 1 步是只读，今晚可以穿插做；第 2 步以后排在替身之后，或用子代理并行 [N01]。
- 允许用子代理和工作流。代理的结论要由保存下来的脚本重新推出才能写进交付；交付附代理工具调用的范围记录 [N01]。

## 1 第 1 步：只读，先把事实报齐（不写任何东西）

一次读完，一并写进交付 [N01]：

1. 三颗开发集正式账本各自是哪台机器、哪张卡、哪个运行产出的：路径、运行身份记录、装批大小与次序、所用检查点、代码与配置的摘要。从本线已有记录里列，给文件与行 [N01]。
2. 243 上：卡型与驱动、此刻每张卡的占用（谁的进程）、NDPNet 08 主账本进程在不在、可写位置的可用空间、有没有能跑 Wayformer 前向的环境 [N01]。
3. 241 上：两张卡此刻的占用 [N01]。
4. 从 241 到 243 的传输路径（直连、经 PC、经实验室盘），按本线或别的线已有记录写，不试连没有记录的路径 [N01]。

243 的连法如果本线记录里没有，停在这一步报我，我向 NDPNet 账本线要 [N01]。

访问范围的两点说明 [N01]：
- 243 上的写入目录是我指定的新目录名，我没有核过该账号在 243 的家目录路径。实际家目录不同的话，在家目录或该账号已有的数据盘目录下建同名末级目录 `cl1116_wf_xhost`，在交付里写明实际路径，算工程问题 [N01]。
- 三颗开发集正式账本与检查点（都不含标签）若不在访问块列出的 241 路径下，按它们在本线已交付记录里的路径只读使用，在交付里列出路径和所据记录的文件与行。标签目录照旧不碰 [N01]。

## 2 第 2 步以后：比对

期望值由你的验收计划从记录和原始输出读出，我只写性质 [N02]。

| 编号 | 性质 | 它保护什么 | 检查要能判为不过的情形 |
|---|---|---|---|
| X-1 | 目标机上用的检查点、代码、配置、输入窗口，与产出那一颗开发集正式账本时用的逐个摘要相同 | 比出来的差只可能来自机器，不来自输入 [N02] | 换一个配置字段；换一颗的检查点 [C30] |
| X-2 | 比对子集在运行之前按规则定下并记摘要：三颗都有；包含一个不满批的尾批；包含槽位最多的窗口；总量以目标机上几分钟到十几分钟的前向为度 | 子集不是看了结果再挑的 [N02] | 无 [N02] |
| X-3 | 装批大小与窗口次序和正式账本那次相同 | 差异不被装批掩盖或制造 [N02] | 把批大小改成另一个数时检查报出不符 [C30] |
| X-4 | 比对对象是目标机前向的输出与已存正式账本里同一批行的全部存储数组，逐位比；报不同的行数、最大绝对差（米）、Top-1 改变的行数、模态概率最大差 | 逐位判据 [N02] | 把参照的一行改一个浮点位，比较器报出；调换两行，比较器报出 [C30] |
| X-5 | 对照：同一脚本、同一子集在 241 上重跑一次，也与已存账本逐位比 | 分清“跨机不同”和“同机两次就不同”。上午 NDPNet 的问题是后一种 [C04] | 无 [N02] |
| X-6 | 全程不打开标签表、正式打分表、留出与封存的任何文件；输入只有无标签的缓存与账本 | 不耗任何一次读取 [N02] | 路径落在受禁目录时脚本拒绝 [C30] |

硬约束 [N01]：
- **243 的卡在 NDPNet 08 主账本进程退出之前不用**。那是主线任务，我上午的估算是 12-14 04:07 到 07:01 结束 [C10]。判断它退出用进程表，隔开读两次。在那之前可以做不占卡的准备（传输、环境、CPU 上的装载检查），nice 19，不超过 4 线程 [N01]。
- 241 上的对照只在某张卡的空闲显存不少于你记录的本前向峰值加余量时跑；不给任何进程发信号 [N01]。
- 写盘前看可用空间；不动别人的进程；不用 sudo [N01]。
- 133、139 本件不做。243 的结果出来后，我再定是否用同一脚本对它们做，并与 MTR WOMD 线协调让卡 [N01]。
- 盲终拟合换机本件不涉及：它要把开发集标签的派生表放到别的机器，负责人还没有同意 [C05]。

## 3 要交的

1. 第 1 步的事实表 [N01]。
2. 验收计划（上表每条一行；摘要记在第一次运行之前）[C30]。
3. 比对的原始输出：每颗一行结论，逐位相同或不同；不同则给四个数 [N01]。
4. 241 对照的原始输出 [N01]。
5. 留出前向若分到这台机器，还要传哪些无标签输入、多大、现在在 241 哪里 [N01]。
6. 自行修复清单 [N01]。

交付位置：`T5\wayformer_posttraining_ports\policy31\cl1116_xhost\` [N01]。交付末尾附 claims 块并通过 commit_gate。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪几行。出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C11]。

**工程问题** [N01]：路径、环境、传输、你自己的脚本和检查的毛病，自己修了接着做，逐次列出。停下来报的只有：比对结果不是逐位相同（照报，不重跑到相同为止）；要碰受禁目录；243 连不上或没有可写位置；原因说不清。

## 4 我读了什么

- 读了：负责人原话；留出登记里换机的条款；冻结计划第 5 节与噪声闸一行；Wayformer nuPlan 到 12-29 的服务器清单任务表；派发 CL1025 全文 [C03][C06][C07][C08][C09]。
- 没读：三颗开发集正式账本的生产记录（第 1 步请你列，我回头核）；243 的任何现场记录；前向入口的代码；NDPNet 上午那份报告的原始输出 [N01]。所以上面没有写任何路径、批大小或期望的行数 [N01]。

SUPERSEDED-OK ssh_log.py 同目录较新的 ssh_log_cl447_s15.py 是 CL447 专用的变体，不是取代关系

```access
READ   | pc  | T5\cl1116_dispatch_wf_nuplan_cross_host_forward_check
READ   | pc  | T5\cl1025_wf_nuplan_postfit_three_segments
READ   | pc  | T5\cl443_wayformer_plan_v0_3\out
READ   | pc  | T5\cl1001_wayformer_s07_s08_f3_scoring_prep
READ   | pc  | T5\cl471_wayformer_training
READ   | pc  | T5\cl704_wayformer_line_roadmap
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\wayformer_posttraining_ports
WRITE  | pc  | T5\wayformer_posttraining_ports\policy31\cl1116_xhost\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_runtime_cl1015
READ   | 241 | /home/thsxw/cl788/full01_20261130_s05/full/cache
WRITE  | 241 | /home/thsxw/cl788/wayformer_nuplan_xhost_cl1116
FORBID | 241 | /home/thsxw/cl788/wayformer_nuplan_policy31_formal_20261211_a01/labels
WRITE  | 243 | /home/thsxw/cl1116_wf_xhost
FORBID | 142 | *
FORBID | 118 | *
```

```claims
C01 | sha | T5\wayformer_posttraining_ports\policy31\cl1019_fit\REPORT_CL1019_WF31_FIT_r2.md | 4baf65a4a2552d7139feed36a0b533ffca2a1b8d7420131f84aed638e21c55eb
C02 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C03 | line | T5\cl1116_dispatch_wf_nuplan_cross_host_forward_check\USER_INSTRUCTION_20261213_2120_TEST_NUMERICS_BEFORE_SHARING.md | 7 | contains "要先测试过数值不会有差异才行"
C04 | line | T5\cl1082_mainline_priority_and_card_schedule\MAINLINE_PRIORITY_AND_CARD_SCHEDULE_20261213.md | 81 | contains "两次运行之间的差最大 1.74 微米"
C05 | sha | T5\cl1115_answer_can_133_139_243_share_five_blocks\ANSWER_CL1115_CAN_133_139_243_SHARE_FIVE_BLOCKS.md | b19c8858378dac2b08d624b3518c8a831fb1397eea8f9a56448dc37762f2b19c
C06 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 339 | contains "对比字节及哈希，不读性能"
C07 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 272 | contains "Top-1 改变不通过"
C08 | line | T5\cl704_wayformer_line_roadmap\WAYFORMER_NUPLAN_SERVER_CHECKLIST_TO_20261229.md | 30 | contains "三颗串行约 8.4 小时"
C09 | sha | T5\cl1025_wf_nuplan_postfit_three_segments\DISPATCH_CL1025_WF_NUPLAN_POSTFIT_THREE_SEGMENTS_r3.md | 577b4dafa1c35afbce2eb15d574a911110282874213884499750a79d3dfc90f8
C10 | line | T5\cl1082_mainline_priority_and_card_schedule\MAINLINE_PRIORITY_AND_CARD_SCHEDULE_20261213.md | 77 | contains "12-14 04:07 到 07:01"
C11 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C30 | plan | CL1116.X-1:X-6
N01 | nocode | 统筹的决定、判据、要求、范围、硬约束与阅读说明
N02 | nonacceptance | 此句说明性质的用途或分工，不是验收条目
```
