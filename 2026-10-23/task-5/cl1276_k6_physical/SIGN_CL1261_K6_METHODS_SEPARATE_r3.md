# CL1276 | K6 读前物理剂量与判读选择单 r3，供复审 [N01]
Tier 3 - An unsupported assertion invalidates the decision. Retain evidence and withhold further action on failure.
Action: none

科研（9） · 2026-12-15 15:24 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

**未签，不执行。** 本稿整体取代 r2 的 D 定档办法。仅讨论合成正对照的方法，真实 T1、校准、计时及发布均未启动。两个模型的决定分开，审查方先读独立意见 [C01][C02][C15][C16]。

## 1　冻结条款与独立决定 [C01][C02][C03]

R3 第 76 行要求在首次主读放行前，把正对照、独立复算、打断和故障证据绑定到最终读法，覆盖两策略、各折、门、逐颗与联合。第 61、62、101 行和附录 04 第 389–392 行把 D＝Δ_W 定义为过门种子的最终场景 S0 误差均值再平均的 1%，至少两颗，读后一次确定。未见要求 K6 在 T1 前以 D 为单位的条款。附录 04 第 514–516 行要求按未舍入量比较。读前量均用 mm，不能用读后表现回改 [C02][C03]。

| 模型 | 方法决定 | 主视图与敏感性 | 构造流 |
|---|---|---|---|
| DenseTNT | □ 同意　□ 修改　□ 暂缓 | F0-29，F0-36 对原生六项做稳定 softmax | 125706 [C08][C09][C11] |
| NDPNet | □ 同意　□ 修改　□ 暂缓 | F0-29，F0-36 对六项 sigmoid 除以其和，采用逐颗更正件 | 125705 [C08][C10][C12][C13] |

每模型分别判 W4＝N6−C-eval、W2＝S−N6。每一项按 06、07、08、联合和两视图分列，逐窗过门、校正、支持、弃权按最终读法。联合须同一支持、同一组至少两颗通过者，先逐场景均种子再同索引重抽。单颗与联合不互相抵扣。主账环境若换，原校准不得顶替新账本的证据 [C02][C04][C08][C09][C10][C11][C12]。

## 2　预先固定的物理剂量表 [C01][C05][C09][C10][C16]

用 u=t/30，t 从 1 至 30。z 为 S0 首选末帧横向符号，零取正。P0 取 S0 加 P3 速度层纵向 −20、0、+20 乘 u 及各帧各轴独立等概率 ±5，共用同抽背景。CL1053 原为连续均匀，CL1257 改为两点，未记录动机，此处匹配验收背景。P1 是横向 z·u，P2 用相同 z 决定纵向搜索方向，跨轴是明文规则，**无记录动机**。在纵向目标 z·300u 上取与目标 30 帧均距最小的首选替换轨迹，并列取物理首项。实际植入为该轨迹减 S0 的二维向量，空菜单置零 [C09][C10][C13][C16][C17]。

以 300 为两条阶梯的目标上端，100 为下锚。100/300＝1/3，沿同一比例向下外推一次得 100/3，100 与 300 之间取算术中点 200。固定四个非零目标，低锚以下探一档、锚间插一档。此为覆盖设计，无既定检测功效。严禁按读后收益补档 [C01][C09][C10][N01]。

| 档 k | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| 目标末帧 mm | 0 | 100/3 | 100 | 200 | 300 |
| W4 横向 30 帧平均绝对剂量 mm | 0 | 155/9 | 155/3 | 310/3 | 155 |
| W2 实际平均剂量 mm | 0 | A₂/9 | A₂/3 | 2A₂/3 | A₂ |

W4 的 31/60 来自 u 均值。每颗在拟合前按固定全支持计算每窗 P2 向量的 30 帧欧氏长度均值 Aᵢ，A₂ 为含零场景的均值。先记非零支持、零质量、四分位、均值、最大值与菜单距离。W2 以固定比率缩放同一向量，逐窗分布也同比缩放，不能把搜索目标 300 当成兑现位移。A₂ 未测，不能代填。仅第 4 档保持原菜单，前三档不作为原 P2 验收。A₂ 为零或不可算则停。两轴均报告实际有符号分量，P2 另报纵向。P1a、P1b、P2 的独立验收流另保留 [C01][C09][C10][C11][C12][C16]。

## 3　校准、验收与打断 [C01][C04][C05][C07][C11][C12]

1. 沿用原验收流。独立校准流用 PCG64 SeedSequence，按模型常数、1268、用途、抽次、键排列。用途 1 接零起种子序号及未过滤 UTF-8 字典序号，用途 2 接种子序号、折、层、资格位。相同 j 的所有剂量共享 P0。19 组零档共用，每格独立取 B=maxⱼ |W₀ⱼ|。仅在下一次同分布可交换且无并列时，严格超出最大值的边际秩概率为 1/20，有并列则不超过此值。不能作为多格同时保证 [C05][C06][C07][C16]。
2. 每档拟合两策略并经原门，U=W(人工目标 Yₖ)，I=U−W₀。固定该次实际两臂输出 π，G 为同支持的配对收益。V=G(πₖ,Yₖ)−G(πₖ,Y₀)，V_ref=G(π₀,Yₖ)−G(π₀,Y₀)。整格须 U>B、I>0、V>max(0,V_ref)，不得按四舍五入判。各档抽次 1 先核恢复向上封闭。候选最低档 k* 及以上三抽均恢复，邻低档三抽均不恢复，零档天然不恢复。低档反常、缺证或未恢复则不认证。各格取并集，复用同次计算 [C01][C05][C07][C16]。
3. L* 为 k* 的实际场景平均植入长度。M=minⱼ I(k*,j)，仅为三抽的描述下限。M≤B 不认证。独立程序重作原折 P10 校正、P3 回退、调参、门、兑现。键、选择、CV 门、支持和弃权精确一致，连续量逐窗和汇总绝对差≤10⁻⁶ mm。此数来自两份 CL1257 决策单第 15 行和两份 CL1261 提案第 11 行，是复算容差提议，未见校准或登记推导，不借用概率和容差，不用于认定效应 [C01][C09][C10][C11][C12][C15]。
4. 独立验收要求 |W₀|≤B。取 a、b 为 P1a、P1b 的 W4 相对 P0 增量，c 为 P2 的 W2 增量。出手且 a≤−M₄ 或 c≤−M₂，先报疑似程序或符号错误。落在开区间 (−M,M) 记证据不足。要求 a≥M₄、b>a、c≥M₂，S 确有选替换，支持、原故障项及正反分支齐。逐颗逐视图并列三项和实际幅度，只描述，不按幅度比判定 [C01][C04][C11][C12][C15]。
5. BREAK 在原折×P3×资格层内做非零循环位移，打乱相对 P0 的整条向量。单例不动，报实际移位窗、单例数、层内同号比例和空菜单。打断归零指残余落在事前规定的界内。W4 每抽取 max(|a′|,|b′|)，W2 取 |c′|。两种预算择一，缺覆盖、仍可辨或分支未测均不认证。打断衰减可能来自接收窗菜单错配 [C01][C09][C10][C11][C12][C16]。

| 选项 | 读前规则 | 每模型上限 |
|---|---|---|
| □ 完整 | 三锚各 19 抽，逐格最大残余记 R，R<M 且独立打断验收≤R | 19+24+57+7＝107 [C01][C16] |
| □ 节约 | 三锚各 3 抽，逐格最大残余只作描述，每抽及独立打断均须≤B | 19+24+9+7＝59 [C01][N01] |

节约 48 组每模型，但三抽最大值即使可交换也只有单次 1/4 的超越秩，且 B 来自零档水平，打断量是配对增量，二者无同分布保证。此方案只作固定反例筛查，不能替代残余分布校准。完整方案也不能把 1/20 扩成联合保证。拟保留完整项，先由实测时间决定是否接受信息损失，再在看恢复结果前签定 [C01][C05][C16][N01]。

## 4　机时与读后报告 [C01][C02][C03][C08][C18][C19]

计划每模型一组完整 CPU 计时，以同配置的三颗、两视图、嵌套、联合及复算为一组，t_D、t_N 均未知。两方案工作量上限分别为 107(t_D+t_N)、59(t_D+t_N)，故障、等待及不可复用的计时另列。首选原六颗 R9 和已核解释器所在的 241 CPU，排在 7b 及其演练窗口之外；如改账，先换同源输入。118 不充当替代评分环境，不占双卡。只起草，未运行 [C01][C08][C18][C19]。

T1 后在每模型可定义 D 时另列 L*/D、B/D、M/D、R/D。L*/D>1 时给 E7 的该量级陈述标“分辨不足”。≤1 也不保证所有真实信号可辨。D 不可用则记 NA。不改 E7 状态线，不倒调，所有数值栏保持待测 [C01][C02][C03]。

```claims
C01 | sha | T5\cl1273_wayformer_full_standin\OWNER_CL1273.txt | 8d2d4ba958a0d17c3561a3d9f2799d8c93d1585743abfea4dcef2c7d299c9dca
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C03 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C04 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\CONTROL_E9_r2.md | 0869806a0110d307b8070cb5f804c6c9e93e21ee5e247055bb6490f12261c3cf
C05 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | dcd7b4bc21eae945ad4af6d9cb3ef4cf82164aff4f6d9751096ae8035e51a40e
C06 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_06.md | 866ddea830b271cbc5ae1003dd87eb105aaba2e1ac1cad61e16dae095144a1dc
C07 | sha | T5\cl800_cl739_real_run_dispatch\READING_CL800_READOUT.md | 0ee9fc5d8fba9f7a839807a90e95e5bb109fed02896368aecd0c194dd83498a2
C08 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\REPORT_CL1257_r3.md | bfb4844247cb9bd211b911ca4d50582870ab3cee55acda50fb725f4b1f76f078
C09 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\DECISION_DenseTNT_r2.md | 1372cc595ae9027ac39c2e460503b256a793a85c300adb3c103845c7bd40bb69
C10 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\DECISION_NDPNet.md | 5f607f5bd441d3f48d5ef5e8cb2a177acc27b2715009a9a470c98d4ddcfca24e
C11 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\cl1261_e9_text\K6_DenseTNT_PROPOSAL.md | 995fbc408b67994489a5867811aae78af914c373dad086793a3773d2f9bc864b
C12 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\cl1261_e9_text\K6_NDPNet_PROPOSAL.md | 0d6d1b79bc8234010ea8659803111abe52e04ab48663e4d6e84cfe06ec445dbb
C13 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\cl1268_fix\REPORT_CL1268_NDPNET.md | e8a58453e3b048076cd0838de14ad7e5f5adb55c5ee3816e344feb6477ec7eef
C14 | sha | T5\cl1262_k6_threshold_provenance\REVIEW_CL1262_K6_THRESHOLDS.md | 84e69517ee229cd7df3e5a1efdb79792c2cc0b64569105c04992492ee5b58825
C15 | sha | T5\cl1268_k6_calibration_and_corrections\SIGN_CL1261_K6_METHODS_SEPARATE_r2.md | 1e010bc5c2bf693f6801104bda2256dd9c26590a268255ea4934f5f1eb4d9858
C16 | sha | T5\cl1268_k6_calibration_and_corrections\PLAN_CL1268_K6_CALIBRATION_r2.md | f64573f41c77b1c60564227d1178d4ad1db32c6653c4a37ad7213ea60a67ca2e
C17 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\generate.py | e2cb5fe9e072e016b1fb248e9f2239b4a672bbefa7be76e629dc98e433ae6b5f
C18 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\BY_HOST.tsv | d7c404346cc0ae7f7e9cfef8e9d3ceefe7efe1500203377de2be91ff45707386
C19 | sha | T5\cl1272_118_status_and_k6\REPORT_CL1272_118_N2_AND_K6.md | 685d5e68eb3642e9fff183c787a6053c7448c9a4642895ec61069271591abca8
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
