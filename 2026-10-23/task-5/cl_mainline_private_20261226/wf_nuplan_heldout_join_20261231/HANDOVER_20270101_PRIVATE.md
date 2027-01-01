# 跨年交接复核与 Wayformer nuPlan 留出读数

Tier 3 - 错把演练写成实测或重开留出会破坏证据。复用已保存的正式汇总，保留原始记录。[C01][C02][N01]
Action: none

**私件，限负责人和主线总表（二）。** 台北时间 2027-01-01 11:21。本文是第七版总表的读数附页，不修改底本、登记或权限。本次按 12 月 31 日的简化指示复核。[C03][N01]

## 先看论文判断

**Wayformer 在这批 nuPlan 留出录制上，相对 N6 有正向增量，相对独立调参的 CG(F0) 尚未分出高下。** 这两个问题的答案要分开写。三颗的 S − N6 点值同向，合并的两条描述带都在零以上。S − CG(F0) 的 07 与 06、08 方向相反，合并两带都跨零。不能把 WOMD 对主对照的领先写成已在 nuPlan 留出复现，也不能据此判定两类策略等效。[C01][C04][C05][C08][N02]

### 同一批留出录制上的四项比较

三秒首选轨迹平均位移误差（Top-1 ADE），单位为毫米。每一行“左减右”指右臂误差减左臂误差，正值有利于左臂。窗口在录制内等权，录制在车日内等权，车日等权。合并以共同车日上的三颗系统等权统计。三颗使用相同录制。[C01][C07][C27][C28]

| 比较 | 06 | 07 | 08 | 三颗合并 | 城市分层车日带 | 车辆标识与日期双向聚类带 | 原件 |
|---|---:|---:|---:|---:|---:|---:|---|
| N6 − C-med | +0.173 | +0.259 | +0.926 | **+0.453** | [−0.300, +1.206] | [−0.179, +1.085] | [C01] |
| S − N6 | +1.117 | +0.139 | +0.676 | **+0.644** | [+0.106, +1.182] | [+0.061, +1.227] | [C01] |
| S − CG(F0) | +0.601 | −0.096 | +0.565 | **+0.357** | [−0.176, +0.889] | [−0.324, +1.038] | [C01] |
| S − CG_S | +3.450 | +3.289 | +3.036 | **+3.259** | [+2.427, +4.091] | [+1.985, +4.532] | [C01] |

四项均含 243 个车日。两带均为名义 98.75% 描述带，未针对这些比较验证覆盖率，不作显著性检验。车日带按 10,000 次重抽计算。两条 CG 比较用单列随机流。原件的四行各有三颗及合并，共 16 组点值和 32 条带。此次逐组核了可用性、端点次序、车日数及无效重抽计数。四个合并点与三颗点值均值之差均小于 10⁻⁹ 毫米。带取自原输出，未重抽，未平均端点。[C01][C07][C13][C28][N02]

- **原主终点 N6 − C-med** 的合并点为正，两带含零。**关键次要终点 S − N6** 的合并点为正，两带不含零。两项的点值均未超过开发集锁定的 Δ_WF = 2.488 毫米，两项的两带上端也均低于该参照。判读用全精度。Δ 是开发集误差的 1%，不代表最小有用改善。[C01][C04][C05][C06][C07]
- **论文主对照 CG(F0)** 独立选参。**CG_S** 沿用 S 的参数，三颗对它的点差均为正，合并两带在零以上。两行共用 S，每颗对 CG_S 的点差都比对 CG(F0) 的大。这个结果支持把对照如何调参写清楚，不能以同参结果替换主对照，也没检验两项差值之差。两条比较均为构建启动后、看本格留出评分前补定的描述项。[C01][C08][C27][N02]
- **三成预测待判。** 四行给出了全体合格窗上的 S − CG(F0)。还需要可替换窗上相同支持、相同权重的原生相对 CG(F0) 收益 G 和允许不换的原生事后上界 H。先核 H 为正及 G/H 严格小于 0.30，才用未舍入的全窗差值判方向。四行里没有这两个量，不能按点值正负提前记命中。后续先找获准留存的汇总，不调用标签副本。[C01][C09][C13]

**英文讨论句候选** [C01][C07][C08][N02]

> On the Wayformer nuPlan held-out recordings, the mean signed gain of S over N6 was +0.644 mm. Both descriptive bands lay above zero. Against the independently tuned direct correction CG(F0), the corresponding gain was +0.357 mm, and both bands included zero. The comparison with a correction using S’s own parameters answers a separate question about tuning.

## 九项交接逐项核收

GPT Dot 列出的九项都有完成依据。它们包括接管前已经完成的工作，也包含模拟和工程收尾。以下按产物核收，不按接手者计功。[N01]

| 项 | 核定结果 | 依据与限制 |
|---|---|---|
| 1　Wayformer 正式评分 | 12 月 31 日 21:47:31 起跑。访问登记从 21:50:31 到 21:59:18，读取 4,817 窗，预测进度 4,817/4,817。主结果 22:35:47 落盘，整项 23:00:27 退出 0。 | 访问起点在文件摘要核验之前，不能当成精确打开数据集的时刻。现有记录为一次读取。[C33]第 9 次状态查询的换行错误发生在查询端，第 10 次已见读取完成。[C01][C02][C03][C11][C12][N03] |
| 2　Wayformer 四项汇总 | 正式汇总取自 primary.pickle，私域回读结束于 23:35:41，表见上。 | 输出与该次日志摘要相符，原评分日志另记八臂误差留存通过。未重开标签或逐窗文件。[C01][C02][C13][N03] |
| 3　MTR 策略冻结 | 12 月 31 日 17:58:06 锁定 Δ_MTR，三颗各 2,915 个开发窗。1 月 1 日 own、additive、loso_mean 依次于 00:05:06、02:32:04、04:39:06 通过，04:39:06 封存结束。 | 三种拟合模式和三颗种子是不同维度。[C34][C35]三种模式均退出，另有三颗施加记录。[C14][C15][C19][N03] |
| 4　开发 06 清理 | 04:44:43 完成。2,591 个文件各去除 5 个硬链接名，共 12,955 个。保留 324 个多链接分片及源端 2,915 件。 | 原授权只及这些同一文件的别名，未把替身目录名当成真实 08。清理前后卷可用空间净增约 40.0 GB。该批次已经结束。[C16][C36][N04] |
| 5　留出 08 正式账搬入 | 06:03:54 结束，06:11:39 完成两端核对。 | 两侧各 4,817 件，四个文件摘要及目录名单核符。四项摘要对应作业、表头、账本和结果，并非逐个分片的内容摘要。[C17][C32][N03] |
| 6　MTR r4 施加 | 初次 06:39:07 在读取已封存的 06 模型交接件时权限不足，退出 2。修复后 07:46:40 成功，三颗齐，4,817 窗，不读留出标签。 | 正确封包在 apply_output_r2/package。#13218 少写一层目录，#13219 已按正确位置核回摘要和三颗目录权限。实际成功的是第二次无标签施加。[C18][C19][C20] |
| 7　DenseTNT P12 | 12 月 31 日 23:31:16 业务与包装退出 0，23:31:17 前台返回。原岗核回 4/4 世界、19/19 阶段。 | 合成目标演练。[C21][N05] |
| 8　NDPNet P12 | 12 月 31 日 20:57:45 已完成，早于交接。原岗核回 4/4 世界、19/19 阶段。 | 合成目标演练。复用第 13 号结果。[C22][C37][N05] |
| 9　登记和动作摘要 | 12 月 31 日 21:46:42 推送完成，21:46:52 远端核回。今晨按提交号重取两件并逐字节核对一致。 | [提交 19cbc01](https://github.com/NEWSLabNTU/post-selection-bound-audit/commit/19cbc01e1e4dbbcf00bf25846cfb359069e84a64) 是两格共用的预测登记及 Wayformer 动作摘要。这次提交不含 MTR 动作摘要。[C09][C10][N03] |

## 从哪里恢复

**证书账的接续空档约为 7 小时 32 分。** 118 上三本正式账已逐颗闭合，每本 4,817 窗、4,975,485 个动作。证书 06 在 1 月 1 日 03:33:40 正常退出，03:33:43 的结束标志只对应旧队列。11:03:43 我在原机见旧窗口已因信号 1 退出，后两颗没有进程和输出。原岗用同一双卡命令在新会话接回余下两本。11:05:54 接续，11:05:57 收到 07 的启动事件，两卡各 8 名工人。[C26][N06]

**已确认实际计算。** 台北 1 月 1 日 11:20:40 在 118 的 07 记录中已见首批 3/4,817 窗、21,951/4,975,485 个动作写回。08 与 07 在同一队列，等 07 完成后接续。[C26][N06]

按 06 的全程 37,220 秒及同样的动作总数估算，每本平均每秒 133.7 个动作。双卡连续且速度相近时，07 预计 1 月 1 日 21:26 左右完成，08 约 1 月 2 日 07:47 完成。这个时刻只算前向，不含索引、全量演练、走查或真实评分。前段先处理动作多的窗，不能按初期窗速线性外推。[C26][N06]

| 工作 | 当前可用的部分 | 下一步和责任 |
|---|---|---|
| MTR 241 | 原岗已核三份正式索引、施加成功包及开发集锁。跨盘版共 25 件，本机已重核。4,817 窗的模拟输入已备。 | 06 证书索引 11:16:27 退出 0，4,817 窗和 4,975,485 个动作齐。241 已绑定 4/6 份索引，07、08 各自闭合后原岗逐份补齐 [C38]。正式账用 241 本地件，证书账从 Lab Drive 直读。六账齐后用合成目标跑一遍全量。r2 的正式绑定仍为空，另行核定真实入口和走查后再请批。[C14][C19][C20][C23][N07] |
| MTR 补充 04 | 两条 CG 已有。多未来选择和修正另需冻结两套动作。本次 r4 封包未交入这份策略，不能根据三颗施加成功判定它已完成。 | 补充 04 原岗并行补 201、101 份的开发选参、终拟合与冻结交付程序。不得用留出标签调参。主线齐备时若尚未验收，依签页记未做。[C08][C23][C24][C25][N07] |
| P12 首两格 | Wayformer WOMD 与 AutoBot 可先准备各自走查。 | CL1328 负责首读缓冲、原轴与门位来源，CL436 负责首读对件、抽号和历史，统筹归并实际配置及保护写端。两格分别送审。[C29][C30][N05][N07] |
| P12 后两格 | NDPNet 与 DenseTNT 原模拟有效。 | 科研（11）已接上六工人的原点值回调和训练下界修正。CL858、CL993 分别接正式机制计算、同批输入、保护写回与回读。真实机制结论仍待第二次读取。[C21][C22][C31][N05][N07] |

**本次边界。** 未开原始或封存标签、未从原窗口重新评分、未执行任何删除。私有交付保留在本人账户，未推送。MTR 留出接标签和机制读取各格仍须单批。下次汇报仍按台北 12、18、24 时，列前向实绩、实际卡点和接手人。[C03][N01][N07]

## 复核索引

原始四项表在同目录 [私有取回件](coordinator_takeover/ssh_log/0003_10.4.42.241/stdout.txt) 第一行，键为比较名、系统编号或 average、point_mm、day 和 cluster。每项核三颗点值的算术均值及两种带的下上端相对 0、Δ 的位置。审批、取表与执行范围分别见 [原批准](APPROVAL_WF_NUPLAN_HELDOUT_JOIN_20261231.md)、[走查](WALK_WF_NUPLAN_HELDOUT_JOIN_20261231.md)、[证据清单](EVIDENCE_WF_NUPLAN_HELDOUT_JOIN_20261231.md)。下方为本机绑定，T5 指本任务工作区。[C01][C03][C13][N02]

```claims
C01 | sha | T5\cl_mainline_private_20261226\wf_nuplan_heldout_join_20261231\coordinator_takeover\ssh_log\0003_10.4.42.241\stdout.txt | 51cdf4d3f0aafeed2c6c875b7ed9b3e9fa7cc3ab4183c7a4c6afe3200531ea4c
C02 | sha | T5\cl_mainline_private_20261226\wf_nuplan_heldout_join_20261231\ssh_log\0012_10.4.42.241\stdout.txt | 64013d468f53fe2974abd6c915fafba4f64fcae148d7b37ce51b60ac1163cf95
C03 | sha | T5\cl_mainline_private_20261226\wf_nuplan_heldout_join_20261231\APPROVAL_WF_NUPLAN_HELDOUT_JOIN_20261231.md | 427192c995656a1638d75d737c36f3dc9a80c205e25669c3da4258e1a7b721f8
C04 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 160 | contains "主终点，双带"
C05 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 161 | contains "关键次要，双带"
C06 | line | T5\cl1330_keyan10\wf\approval22\issue13_r3\SCOPE13.md | 70 | contains "Δ_WF 原锁 2.4881979157507845"
C07 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C08 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_CG_ON_NUPLAN_HELDOUT_20261229.md | 7c1efebb95ec9503dbd27361239b4e627767bf415f0ab4fe3bc8916d5d66f861
C09 | sha | T5\cl1331_wf_nuplan_142\primary_29a\score_31h\release_31h\REGISTRATION_NUPLAN_CG30_20261231.md | a7730a1d830e91bdcb62ddfeea3a757148ee47251c1ead6299c09cf03acad8de
C10 | sha | T5\cl1331_wf_nuplan_142\primary_29a\score_31h\release_31h\WAYFORMER_NUPLAN_STAGED_20261231.sha256 | d8e35adc0c911fca4eae0aa1f27df48061de8457536338a1a02cd467b590d5bf
C11 | sha | T5\cl1331_wf_nuplan_142\primary_29a\score_31h\release_31h\launch241.py | e1c9d72c471c150ea7c45b812e65be5b56511f6b79b9355a7963d6731f827c64
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_label_join_20261212\r2\code\ho7b_join_reader.py | e0839712c4903cbac6d68dc09974bba038a839ebfdcc3b022b518279926f99b5
C13 | sha | T5\cl_mainline_private_20261226\wf_nuplan_heldout_join_20261231\coordinator_takeover\read_formal_aggregate.req | 38b4e5fab91baab08806ec5bb860a649116c70565fa5c02c0ac0df555cf50039
C14 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_SCORE_31A03\ssh_log\0015_10.4.42.241\stdout.txt | 2 | contains "DELTA_LOCKED"
C15 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\13221_10.4.42.241\stdout.txt | 3b1b4dea976baf8333c4f181553bc4627d09f41b39660eca737d4f10ca155691
C16 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\13184_10.4.42.241\stdout.txt | f1d65a02b878c448c45b4e3e938e5929f0d8662068780bf51a12cb009456c152
C17 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\13189_10.4.42.241\stdout.txt | 43194a92d2f352b048ead50e1db701d1d7d0a415f8f4d26592d0356b87314d12
C18 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\13207_10.4.42.241\stdout.txt | e781aed10af6e781592799aeaa882c2165e2a26983661851964b4752da0c3d2c
C19 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\13217_10.4.42.241\stdout.txt | f803e835a5cb58300aef2365d623e146f691fc2e9f5b0ef8b4c6b24aef3d82c2
C20 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\13219_10.4.42.241\stdout.txt | 836f7f3677498da68cd8e417b8b5c922e9dcc6213ff5e49ed2e6b104a01eee12
C21 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_dt_q13r\active_31b\records\biz31b.post | 0c841fcd5d24303b015cd1c582842d34ff89eda3ca4ae10af32a30b8f2d0c879
C22 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\step_q6\step_q7\step_q8\bind8\c30\r2\issue\fix_f\q08\l\records\dispatch13.txt | ae8f9816fa84afd633593af8b361c13b80063d5325ab9f0c4d93f5d2c9948ac9
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_label_join_20261212\r2\code\join_mtr.py | a25d0f06ce256ef23069ec752168ee5f766b553e2796f1e9e554522fe799750f
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_label_join_20261212\r2\code\join_o.py | 58c53a25e8ec813706e6d991ca8c3abd3a755987d4f1e1f900e214114deb0041
C25 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261229_FINAL.md | 44057ae45b5a944d65c5ed7ac6639ac36386c955c5b235a22f9841b44cc0afc5
C26 | sha | T5\cl1332_mtr_nuplan_118\exec\heldout_31118\tools\dual31\chain_prod_held31.sh | 0068296aace2c6254d034ec7b5657c3aed9e1ddee002a631f22cd991c5af1ef5
C27 | sha | T5\cl1331_wf_nuplan_142\primary_29a\score_31h\release_31h\points.py | 9e486f4e05d504fc7d94657ee3b2c77b495858b415c4cf0a8afd163f47b07e2a
C28 | sha | T5\cl1331_wf_nuplan_142\primary_29a\score_31h\release_31h\day_bands.py | d91eb7176272f7fbed52396d4769c62340b104ec1f41b26928c97c8359349efa
C29 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\ready_31f\cl1328_wf_origin\p12_29h\fit_h\29i\entry_i.py | 90 | contains "def wayformer_31f"
C30 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\ready_31f\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\seed_main.py | 390 | contains "def run_autobot_mechanism"
C31 | line | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\aim_31f\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\packet_fields_j.py | 445 | contains "original=observer.original"
C32 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\13190_10.4.42.241\stdout.txt | 2 | contains "06:03:54"
C33 | line | T5\cl_mainline_private_20261226\wf_nuplan_heldout_join_20261231\ssh_log\0005_10.4.42.241\stdout.txt | 2 | contains "TMUX_SENT"
C34 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_SCORE_31A03\policy31_fit31c.sh | 28 | contains "lock=json.loads"
C35 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\13180_10.4.42.241\stdout.txt | 2 | contains "SEALED"
C36 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\13184_10.4.42.241\request.txt | 4 | contains "SEALED"
C37 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\step_q6\step_q7\step_q8\bind8\c30\r2\issue\fix_f\q08\l\q13r\pack13.py | 156 | contains "len(r['stages'])==19"
C38 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\13234_10.4.42.241\stdout.txt | 3 | contains "windows 4817 actions 4975485"
N01 | nocode | 本件归并已交材料，权限、主线总表与登记均不变。研究技能版本为本机 research-core 2c40ce9e 与 research-analysis c1a08d44。
N02 | nocode | 作者根据车日汇总核三颗算术均值、区间位置及措辞。没有按新样本重算带或推断跨数据集的差异。
N03 | nocode | 原统筹 01a278fd-4f4d-72d1-9018-7cd1f5bd5826 的交接与今晨按提交回读。原执行时间区分服务器时钟、访问和读取。Wayformer 同目录 ssh_log 的第 5、9、10、12 笔与 coordinator_takeover 第 3 笔。
N04 | nocode | 统筹会话本人答复 01a2cbde-d572-7cf2-a988-4caa732df1f4 的第 1 项。容量依据 13180 和 13184 中同卷的可用字节之差。
N05 | nocode | 统筹接回回合 01a2cf2e-46b3-7672-87f5-bf44cb86a0e9，及 Q13 和 31B03 两原岗行政终收。计数由受托岗回读，主线核本机退出记录。
N06 | nocode | 本会话 118 现场只读进度与 118 原岗回合 01a2cf34-2356-74a0-91ec-8c2dba3a48ae，时间为台北。按上一颗实耗作条件外推。
N07 | nocode | 本轮 241 交接 01a2cf30-e60f-7e32-824e-c6af5c03947a，补充 04 原岗 01a2cf3f-db40-70d0-9520-818966480f78，统筹接续 01a2cf3a-33bf-72c0-8128-a9df7ff14a8b。只列本轮任务边界。
```
