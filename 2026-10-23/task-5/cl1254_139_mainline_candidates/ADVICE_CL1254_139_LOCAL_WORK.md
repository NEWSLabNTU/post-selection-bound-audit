# CL1254 | 139 可接任务与 MTR WOMD 诊断候选 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 11:57 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 卡位

**已核。** 电脑台北 11:55:50 收到 139 快照，主机钟 11:52:15。GPU0 空闲 32,109 MiB，利用率 0%，本账户 GPU 进程 0。上一件 NDPNet 诊断已退出 0。当前五条线里未找到可直接启动的已批 139 GPU 队列。卡留在本组，不用空转进程占位 [C01][C02][C03][C04][C05][C18][C19][C20][C24][C25][N01]。

## 优先选 MTR WOMD 的原机诊断

已核。07 的 5,858 窗、3,150,786 对动作两侧都由 139 生成，首选编号变化 1,472 次。08 取零基序号小于 3,645 的部分，两侧同为 139，有 2,031,875 对动作、1,148 次首选编号变化。其余 08 证书来自 133，排除出同机诊断。对同一首选编号，最大二维位移分别为 48.500 和 67.502 毫米，足以证明至少一个分量越过 1 毫米。没有新前向即可定位到既有同机范围 [C06][C07][C08][C09][C10][C11][C12][C13][C14]。

**先用已有输出缩小范围。** 原始两套账本存了 64 路，C10 第 95、107–120 行只对各自首选的轨迹做距离汇总。MTR 设计第 293–296 行与修订 03 第 1、3 节另有同编号坐标和概率要求。先确认现存回执是否已有完整统计。缺项时建议在 139 原地按相同窗、动作、输入、检查点和原序配对。逐动作核对 64 路同编号前 30 帧最大单坐标差，按原 0.1 与 1 毫米线分别计数。变号项核两侧前两名概率间隔和最大概率差，正式侧间隔超过两倍最大差即按原完整性条款停报。仅用旧预测即可完成，CPU 可做，不以此充作占卡任务。不能把两侧各选不同首选时的轨迹间距当成同编号误差 [C06][C07][C09][C10][C11][C12][C13][C14][C27][C28][N01]。

**真正需要 GPU 的部分。** 建议在 07、08 各固定两个同机实例，分别取同编号最大单坐标差和变号时正式侧概率间隔最大的动作。并列按原窗序、动作序取首项，重复只做一次。此为有意挑选的定位例，不估总体比例。仅原生产环境和原检查点，先核每个例子的两种原输出能否各自复现。若能复现，用同一目标动作比较原批、单行动作和同一批内的目标行交换，交换保持所有行的多重集不变。按相同有效对象和查询身份在内存比较各层，只出首个非零差所处的模块、数量级、形状和最终概率变化。若观察改变输出、重放不符或身份缺失，原样停报，不换例。首次差异只定位到模块，不能直接归因于特定算子 [C06][C07][C10][C14][C15][C16][C27][C28][N01]。

该项针对尚未解决的坐标线问题。CL1239 在 241 已见行号和批长影响，当时位置实验把目标复制到另一行，未保持行的多重集。这里把两行交换，可以补齐这个控制。既有 139 正式输入、权重、生产环境目前是否仍在，须在授权范围核依赖，不假定已有的 NDPNet 环境可用。建议 GPU 预算 30 分钟，超时交已得证据，预算不是实测预测。按 CL1220 核每项、单一服务器 tmux，若更高优先级工作就绪，在独立例的边界停止。本页不放行新读盘作业或前向 [C01][C05][C09][C11][C15][C21][C24][N01]。

## 其他候选

- 次选是 NDPNet 08 在 139 同卡的确定性定位。输入和运行依赖刚验过，原机两遍本身已有数值差。若另批，单独找首个出现差异的模块，保留原设置。即使找出原因，也不能据此替换 243 的原账本或改变判据。现阶段 243 的 06 零幅逐动作检查已有队列，优先等回执，避免重复前向 [C03][C04][C05][C17][C23][N01]。
- DenseTNT 的 118 与 133 数值不同，未获准加第三份参照。Wayformer WOMD 08 已在 241 自动接续，nuPlan 的开发准备是 CPU，留出前向按既定主机。AutoBot 只批了离线准备。没有可直接移给 139 的上述正式段 [C03][C17][C18][C19][C20][C22][C25][C26][N01]。
- MTR WOMD 主比较继续暂停，08 的 1,358 窗不并入。任何候选只用于排程讨论，不拟合、不评分、不改登记或容差，不作跨机替代，不启动作业 [C03][C04][C06][C11][C14][C24][N01]。

```claims
C01 | sha | T5\cl1248_cross_host_numerical_status\queues_133_139.sh | c5b759bba533dc625df20f7c6327fda14b55a11ba175154617233da99f891b62
C02 | sha | T5\cl1248_cross_host_numerical_status\queue139_candidate.txt | 779f81324b41d016e957da61489e1b94bb61ef1350118d6ea2f6e9ad5fec115b
C03 | sha | T5\cl1248_cross_host_numerical_status\GATE_CL1248A_139_AND_QUEUES.md | 88d06df6bdb447eb1b4c2f93abbcb28b5d4fb71c83bc5ca33faf507f5ad10d63
C04 | sha | T5\cl1249_ndpnet08_host_placement\RECORD_CL1249A_OWNER_AND_243_ZERO.md | abb461c9d1e767ca77fcd8d6675992f46931243249bbb5a89d204a101ee3ec2c
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\REPORT_CL1201_NUMERICAL_139.md | a94763c2a6740ff136600cfe424cc9fa30e8219f348aafa2b428ed50de7250a6
C06 | sha | T5\cl1244_mtr_womd_formal_single_compare\REPORT_CL1244_MTR_WOMD_FORMAL_SINGLE_r2.md | ecff35989fe612ba9484e51a18e9cde09e2faa17a9d10915c12de48feddf08d5
C07 | sha | T5\cl1244_mtr_womd_formal_single_compare\TABLE_CL1244_SOURCES.tsv | 552120e70d9629c131827bb1e42f990168e50ab96273df9e0ff7c2e5717df5f4
C08 | sha | T5\cl1244_mtr_womd_formal_single_compare\TABLE_CL1244_ALL.tsv | 9af205d74c308344a8eae805c8fdf3b068aaf63900176596ded6521e75c6da45
C09 | sha | T5\cl1244_mtr_womd_formal_single_compare\RECEIPT_CL1244_139.txt | 17af5ebb59613dda42ecd2698fe64ca2bfed08542b8b098fcbe71aecb4beb14f
C10 | sha | T5\cl1244_mtr_womd_formal_single_compare\pair44.py | 01edd0b72001fb1c3e051dddc1bc67c09bf38e1b9645a93d388df69ec888e7a3
C11 | sha | T5\cl1244_mtr_womd_formal_single_compare\PLAN_CL1244_EXISTING_PAIRS.md | 9ba15dd2463b666e7a1d4c0f866fd5e0027729661aa39372bf3666690755d2b0
C12 | sha | T5\cl1244_mtr_womd_formal_single_compare\roots07.json | da0775179b0d173ce31f1ae820de14fd31787cd120d9cfb681673d8ed583cda9
C13 | sha | T5\cl1244_mtr_womd_formal_single_compare\roots08.json | dd3b16885e0aa0f41f8dd531eca63ca33f4d8868189307f63236ba2a10b1c6dc
C14 | sha | T5\cl1245_mtr_womd_primary_path_draft\DRAFT_CL1245_MTR_WOMD_ANNEX_W.md | 980b1d09e3782e26d61441f4df525b024a1a299831aa7ebcc43c9dadfded1f0e
C15 | sha | T5\cl1239_mtr_position_length_241\REPORT_CL1239_POSITION_LENGTH.md | ac5db3ad6c49aa1c133460cfdd436bddd3334619f81651f893d9ec66ee103c7c
C16 | sha | T5\cl1238_mtr_womd_batch_provenance\REPORT_CL1238_MTR_S_N6_BATCH.md | 3ee2c1a60823cb168a03b349ae65ca6220f011de7727e182427301c3acc43071
C17 | sha | T5\cl1241_cross_family_batch_noise\REPORT_CL1241_CROSS_FAMILY_BATCH_NOISE_r2.md | e295ffb5c815e32ff7f5fdc03ef7efdaac3abb868cb6425ed38f9780245f6c20
C18 | sha | T5\cl1247_wayformer08_p7_gate\GATE_CL1247_WF08_241_DEPLOYMENT.md | 339fd06cae2808b5df70db39b30a1c34187efea5c1cd75583e57b4b1b9a023ed
C19 | sha | T5\cl1230_cl253_q6_interfaces\WALK_CL1230B_HO_MULTI_20261215_r2.md | 96aaefdfec25ca706fc768d0a7a260071540c2cee00343f4ebfb59d88c294475
C20 | sha | T5\cl1226_wf_unknown_exit_and_B\SIGN_CL1226_B_241_FIRST.md | 56c6692315eb04ae45bcf5e2d9b66b5df2b3d02b8b8c31b2c997c226d105e237
C21 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C22 | sha | T5\cl1248_cross_host_numerical_status\GATE_CL1248_CROSS_HOST_NUMERICS.md | 27254c9cf2b9c34df64220fc4664d81c570b154b8a789a2ec61d8c22392c0818
C23 | sha | T5\cl1249_ndpnet08_host_placement\ADVICE_CL1249_NDPNET_WOMD08_HOST_r2.md | 36130c7eca1ba1ae8879c17bd2a3f5c1819cf858260a34c0ec76404d6b11ecfc
C24 | sha | T5\cl1250_mtr142_mig_io_readiness\OWNER_CL1250_PAUSE08.txt | 5b2c6b4221028981badf66006c953153514036bea029d572ccad2e9a6b389b8d
C25 | sha | T5\cl1082_mainline_priority_and_card_schedule\MAINLINE_PRIORITY_AND_CARD_SCHEDULE_20261213.md | 35d7e357d0a7239689e0838ee5ecfb80b34691f780f26e99bd196fe51e07ea0e
C26 | sha | T5\cl1165_approval_wf_nuplan_subset60_243_and_xarch_ruling\APPROVAL_CL1165_WF_NUPLAN_SUBSET60_243_BY_SHA_AND_XARCH_RULING.md | 3b7d984094ee334ec8a113552349eb8fccfe305ba7b4665ee77f1465043368d2
C27 | sha | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
C28 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
