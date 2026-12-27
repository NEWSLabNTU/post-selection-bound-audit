# CL1268 | K6 选择单 r2，分模型判读与披露 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 14:00 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

**负责人阅稿。** 本页替代 CL1261 选择单的判读提议，撤回固定的空效应、最小增量及残余数值，不送签未校准数值。未授权校准、全量植入、正式拟合、访问或评分。原归档不改 [C01][C19][C32][C39][N01]。

## 1　分别决定，分开填数 [C01][C02][C15][C16][C39]

| 模型 | 独立的方法选择 | 主视图 | 敏感性视图及原生六权重 |
|---|---|---|---|
| DenseTNT | □ 接受文字　□ 修订　□ 暂缓 | F0-29 | F0-36，原生对数分数在 S0 内做稳定 softmax，构造流常数 125706 [C15][C17] |
| NDPNet | □ 接受文字　□ 修订　□ 暂缓 | F0-29 | F0-36，原生 sigmoid 分数在 S0 内除以六项之和，构造流常数 125705。按 CL1268 逐颗摘录区分回执 [C16][C18][C26][C29][C30] |

下表每个空白项将按 06、07、08、可比较的联合四栏各列，并将两视图分列。B、M、R 以本模型 D＝Δ_W 的倍数填写，另列稳定恢复输入档 k* 和相应实得输出。空白表示尚无可用校准，不作零值判定。D 在本模型内固定，取得 D 与 K6 前置的顺序矛盾见 PLAN 第 1 节，解决前不得启动 [C01][C02][C39][C40][N01]。

| 模型 | 收益差 | B | k* | M | R |
|---|---|---|---|---|---|
| DenseTNT | W4＝N6 − C-eval | | | | |
| DenseTNT | W2＝S − N6 | | | | |
| NDPNet | W4＝N6 − C-eval | | | | |
| NDPNet | W2＝S − N6 | | | | |

## 2　先核实现，再判方向和恢复 [C01][C02][C04][C17][C18]

1. 独立程序重作原折 P10 校正、空层 P3 回退、嵌套调参、严格出手、弃权回退与外折兑现。键、CV、选择、弃权、支持相同，逐窗与汇总毫米量相差不超过百万分之一毫米。不符停报。保留原故障条件及正反分支，取消重复的恢复率条件 [C04][C15][C16][C17][C18][C19]。
2. 以独立程序在相同最终场景上的全窗配对均值计算 a＝W4(P1a)−W4(P0)，b＝W4(P1b)−W4(P0)，c＝W2(P2)−W2(P0)。单位 mm，分别以 a/D、b/D 和 c/D 对照相应栏，不能用菜单上限或输入剂量替代兑现收益 [C01][C17][C18][C39][N01]。
3. **优先查反向。** 对应门出手且 a/D ≤ −M₄ 或对应门出手且 c/D ≤ −M₂，含负边界，记“疑似程序或符号错误”，先停报查因。相应增量严格介于 −M 与 M 之间，记“证据不足”。门未出手、CV 未过、支持不齐、分支未触发，分别报缺口，不从零输出认定成功。此处的方向约束只用于合成信号 [C01][C17][C18][C39][N01]。
4. 分别要求 |W4(P0)|/D ≤ B₄、|W2(P0)|/D ≤ B₂。W4 要 a/D ≥ M₄ 且 b>a，W2 要 c/D ≥ M₂ 且 S 确有选中替换。正边界可取等。还需相应打断、独立一致性和故障条件通过。B、R 非负且各自小于对应 M。无阈值不作通过判定 [C01][C04][C17][C18][C39][N01]。
5. 分别报告每颗每视图。联合先逐窗平均，再共同配对重抽。两侧相同场景、相同过门种子且至少两颗才可对比。单颗不足不得由联合掩盖，敏感性不补主视图，两模型不抵扣 [C02][C17][C18]。

## 3　输入幅度和覆盖表，仅描述 [C01][C15][C16][C26]

令 u=t/30，t=1…30，平均 u=31/60。z 为原生 S0 首选末帧横向坐标的符号，零为正。每模型、每颗、每视图均按下列三行列出点值、方向、出手数、分母与实际幅度。不以该比值评判恢复 [C01][C15][C16][C17][C18][N01]。

| 增量 | 对 P0 的植入 | 每窗 30 帧平均有向幅度（mm） | 实际幅度另报 |
|---|---|---|---|
| a | P1a 横向 | z × 100 × 31/60 ≈ z × 51.667 | 横向有向均值及绝对均值 [C15][C16][N01] |
| b | P1b 横向 | z × 300 × 31/60 ＝ z × 155 | 同上 [C15][C16][N01] |
| c | P2 纵向搜索 | 搜索目标 z × 155 | 最近替换与 S0 的纵向逐帧差均值、绝对差均值，空菜单置零，列全窗及有资格两种分母 [C15][C16][N01] |

**P2 跨轴。** 两份 DECISION 第 11、13 行明确取横向 z 决定纵向搜索正负。撰写方回查亦确认文字有意如此规定，未记录选此符号的科学动机。目标取自 S0 而非 P0，在候选首选轨迹中按 30 帧平均欧氏距离取最近者，同距取物理首项，故实际纵向幅度可能异号或远小于目标。不私改为纵向符号 [C15][C16][C26][N01]。

## 4　BREAK 记录与裁决 [C01][C15][C16][C17][C18][C39]

按原折 × P3 层 × 资格组，字典序做非零循环位移，单例不动。置换相对 P0 的整条向量，拟合、调参和评分共用该次映射。每层每抽报总窗数、供受窗编号不同数、单例未动数、实际向量有变数、位移窗中供受 z 同号数及比例。分母为编号确已位移的窗数，零分母记 NA。另列 P2 实际纵向符号和零向量数，避免把同号或空替换算成有效破坏 [C01][C15][C16][N01]。

与同一 P0 比，W4 要 max(|a_BREAK|, |b_BREAK|)/D ≤ R₄，W2 要 |c_BREAK|/D ≤ R₂。超过 R 但低于 M 记残余未清，达到 M 记同向保留或反向异常，均不认证。菜单不匹配也会造成衰减。实际未打断、方向不可辨或分支缺失就报告证据不足，不能以衰减单独认定没有混杂 [C01][C17][C18][C39][N01]。

负责人意见及日期　____________________　　数值校准和执行另议 [C01][N01]。

```claims
C01 | sha | T5\cl1266_mtr_womd_highest_139\OWNER_CL1266.txt | 7c4f3522bfa1eba777b3232ee32f17154027180339f14bda6a9b7708afdca55c
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C03 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C04 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\CONTROL_E9_r2.md | 0869806a0110d307b8070cb5f804c6c9e93e21ee5e247055bb6490f12261c3cf
C05 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | dcd7b4bc21eae945ad4af6d9cb3ef4cf82164aff4f6d9751096ae8035e51a40e
C06 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_06.md | 866ddea830b271cbc5ae1003dd87eb105aaba2e1ac1cad61e16dae095144a1dc
C07 | sha | T5\cl800_cl739_real_run_dispatch\GATE_CL800_REAL_RUN_DELIVERY_r2.md | f5a78823f5e2e1a7ec1a3b46a286de24618816264d1ad5e1bc17959b17450b04
C08 | sha | T5\cl800_cl739_real_run_dispatch\READING_CL800_READOUT.md | 0ee9fc5d8fba9f7a839807a90e95e5bb109fed02896368aecd0c194dd83498a2
C09 | sha | T5\cl1053_dispatch_reader_positive_control\DISPATCH_CL1053_READER_POSITIVE_CONTROL.md | c59f5830098627b720103f359c412881595504be20d34aa50b3970c1736279d0
C10 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\generate.py | e2cb5fe9e072e016b1fb248e9f2239b4a672bbefa7be76e629dc98e433ae6b5f
C11 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\REPORT_CL1056_ORTHOGONAL_POSITIVE_CONTROL_R3.md | 0f9c183f801f95a01237eeb8903316576b84fb0182655456b6544156f60c4e9a
C12 | sha | T5\cl1061_gate_cl1056_reader_positive_control_pc\GATE_CL1061_CL1056_READER_POSITIVE_CONTROL_PC.md | 7869eacb123dc4954c9da97afaaef418b5448e1be9365cc9ef2a9ee47f64c65f
C13 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\REPORT_CL1114_H_r3.md | c61d6a42658ef94e04cfd8fcd8542807189ca9869632d22877347c8506d8b9e1
C14 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\REPORT_CL1257_r3.md | bfb4844247cb9bd211b911ca4d50582870ab3cee55acda50fb725f4b1f76f078
C15 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\DECISION_DenseTNT_r2.md | 1372cc595ae9027ac39c2e460503b256a793a85c300adb3c103845c7bd40bb69
C16 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\DECISION_NDPNet.md | 5f607f5bd441d3f48d5ef5e8cb2a177acc27b2715009a9a470c98d4ddcfca24e
C17 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\cl1261_e9_text\K6_DenseTNT_PROPOSAL.md | 995fbc408b67994489a5867811aae78af914c373dad086793a3773d2f9bc864b
C18 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\cl1261_e9_text\K6_NDPNet_PROPOSAL.md | 0d6d1b79bc8234010ea8659803111abe52e04ab48663e4d6e84cfe06ec445dbb
C19 | sha | T5\cl1261_womd_e9_scientific_review\SIGN_CL1261_K6_METHODS_SEPARATE.md | 6a569af3c9b4a27149fa5394998c1ef67525fe3f17fa212b5b8fceb5ca1ff7a7
C20 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\code\cl162\driver_planted.py | 2b9c5cebbe0b6d390b1450be5fbe3420f42a34abf39e066aca7bd99935c5066b
C21 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\code\cl162\planted.py | ecec6b75b43ae2ca20b370277a640bc4948647bf1ca4ab8759bb46ff71bf46a7
C22 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\code\cl162\run_planted.py | d5f5ab0d031cec553afdb3496a1e06ec9c5648c3c8672622405a1fea496fb2b5
C23 | sha | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\code\cl162\readout.py | 092f2c96af339916d68d66b858ac19726f95194227930b81da83cf8a64933c3e
C24 | sha | T5\cl800_cl739_real_run_dispatch\fetch\real_v13\V1_3_FINAL2_FILE_SHA.txt | 1ee6babe824118bd815d90d90a2bfdb976490634cc3d9f80409963b7aa912d2a
C25 | sha | T5\cl800_cl739_real_run_dispatch\REPORT_CL800.md | f08b84e6d4e55a96469dd8e8188286d95ff2264ff9a409c00a4b964384935630
C26 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\cl1268_fix\REPORT_CL1268_NDPNET.md | e8a58453e3b048076cd0838de14ad7e5f5adb55c5ee3816e344feb6477ec7eef
C27 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\cl1268_fix\CLAIMS_REPORT_CL1268_NDPNET.txt | 658bd74754a70c239883fef46813cc1714fdb9ea2f04761d7be78c9e789a2c86
C28 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\cl1268_fix\review_inputs.py | 54e99168713f86f2b8213597188bd056b2f213eecc0cd1e73acdf66f8b6a022f
C29 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\cl1268_fix\NDPNet_E9_REVIEW.json | fa9f3a3f27c6dfcd21fd6685244194d33a557f41bd7c95e9be6835c0b0a260a3
C30 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\cl1268_fix\SEED_EXCERPTS.json | f94cacb8dbb4791ba69ef9f86a55e20ba7f3e66f2210f6e511c5aa7f1ae5c2f6
C31 | sha | T5\cl1268_k6_calibration_and_corrections\GATE_CL1256A_MAINLINE_RECEIPTS_r3.md | 9b18e34e38983cde998548f431fa5658a7740087c0385c9dff34883d20727de7
C32 | sha | T5\cl1262_k6_threshold_provenance\REVIEW_CL1262_K6_THRESHOLDS.md | 84e69517ee229cd7df3e5a1efdb79792c2cc0b64569105c04992492ee5b58825
C33 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\REPORT_CL1060_CONTRACT_R3_PUSH.md | 3faa3ac920f4772eb372c2451e272b6a97807b1b97f17899b34925678567e9c6
C34 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9375_10.4.42.241\stdout.txt | 38e1b1d8ffcd00e4ae464cbd43b3add11ea6322a7333721dc753eb087dae4739
C35 | sha | T5\cl1261_womd_e9_scientific_review\REVIEW_CL1261_E9_BEFORE_SIGNATURE_r3.md | 444d6a3795ca5567f4cba9b430451096733e16720fef526a360a10538eaf6ddf
C36 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\primitives.py | dc1d4e3e00c6c16630af6f109266d9063ad707f03efe3262d1db48801ecf7bbb
C37 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\analysis_core.py | 7f1d6e0349f81cf6af88cc50285bd141653e4ee1f1f3b572018a802ecba66267
C38 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\records\run03_DenseTNT\DenseTNT.json | 9ca052758b6c10cec012b075377b5ee28adf02043631f5bff51c5df3a942ba19
C39 | sha | T5\cl1268_k6_calibration_and_corrections\PLAN_CL1268_K6_CALIBRATION.md | 3d701ab800eb82d0997118ce2303374ea19e8a0408c2e73da32198969c2f8583
C40 | sha | T5\cl1268_k6_calibration_and_corrections\CLAIMS_PLAN_CL1268_K6_CALIBRATION.txt | 0a99da437b3264cce7eb7ba496bba5671236d3e7e97d94c347a2dbbf2220a004
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
