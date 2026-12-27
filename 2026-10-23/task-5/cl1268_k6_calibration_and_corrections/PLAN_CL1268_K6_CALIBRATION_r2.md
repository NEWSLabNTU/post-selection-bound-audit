# CL1268 | DenseTNT 与 NDPNet 正对照校准方案 r2 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 14:22 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

**结论　当前不能以真正的 Δ_W 做首读前校准。** DenseTNT 和 NDPNet 都没有可据以取出 E7 数值的已签完成回执。K6 是 T1 的前提，Δ_W 却在三颗 T1 后才可得。这里给出条件方案，停在设计，不执行、不签发、不拟合、不以 5/10/5 mm 代填 [C01][C02][C03][C14][C26][C32][N01]。

## 1　读数与访问的先后 [C01][C02][C03][C14]

- 合同 WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md:56–62、76、101，WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md:389–392。分别对模型 m 取 D = Δ_W(m) = 0.01 × 该模型过可用性门各颗在最终场景上等权的原生 Top-1 ADE（mm）的算术平均。三颗均通过用三颗，两颗通过用两颗，少于两颗为 NA。各模型只取一个固定 D，不随视图、W4/W2 或重抽改变 [C02][C03]。
- DenseTNT 证据为 CL1157 #7614 与 CL1257 #9375 的输入接线，NDPNet 证据为 CL1169 到站与 #9375 的逐颗 A1–A5、S0/F0。后者的回执摘要已逐颗纠正。二者都没有最终场景上的 ADE 或通过集合。CL1194 的训练侧登记摘要同样不能提供 D [C14][C26][C27][C28][C29][C30][C31][C34]。
- **访问账。** 本次计划新增 0。假如 T1 已依法完成且许可结果含 D，使用既有获准汇总、原输入和人工未来可完成下述各步，另开 0 次。按现行三颗路线，取得真实 D 的来源是每模型 3 次 T1，两模型共 6 次，每颗一次，没有另批的取尺度捷径。它们目前都不能提前开。若在此前另算同一量，须取得最终支持、原生 ADE 和 CV 门，沿用逐颗口径会额外涉及 3+3 个读取生命周期，不能称作无访问或用事后的 T1 补签。本方案不请求这种例外 [C01][C02][C03][C14][N01]。
- K6 要验证读前程序。若坚持逐档以真实 D 生成，须先另定科学顺序。保留现顺序的备选是先另签一个与结果无关的物理剂量表做读前正对照，再用 T1 已授权汇总换算无量纲读数。它没有满足“按真实 D 倍数事前植入”，不得混称、不得倒调。两条路都不在本单执行。AutoBot 的 Δ、模拟 ADE、候选分歧和训练误差都不能冒充 D [C01][C02][C03][C04][C05][C14][N01]。

## 2　原始登记和实跑脚本 [C05][C06][C07][C08][C20][C21][C22][C23][C24][C25]

已将实跑 V1_3_FINAL2_FILE_SHA.txt:4、9、11、14 的四条与本机相应脚本逐条核对。下列是历史口径，B₀ 表示历史抽次，避免与新空效应界 B 混淆 [C20][C21][C22][C23][C24]。

| 事项 | AutoBot 原规则与实际 | 文件和行号 |
|---|---|---|
| 剂量 | 按窗内中心化信号 f，全 2,915 窗零扩展、三级聚合各窗可得正最大值得 A(f)。aₖ=kΔ/A(f)，Δ=3.1852250056378315 mm。第一族独立置换槽与候选，派生响应贯穿训练、选择与打分 | POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md:22–34，planted.py:28、45–48、101，run_planted.py:272–276 [C05][C21][C22] |
| 全部档 | G_direct 主形式 0、2、4、8、16；P_del 0、2、4、8。G_direct 稀疏形式速度严格超过第 90 百分位，4、8、16，另算系数。负对照为主形式 8 档系数乘逐窗符号，实际大小未必为 8Δ | ADDENDUM_05.md:31–34，driver_planted.py:32–33、83–105，planted.py:45–48 [C05][C20][C21] |
| 抽次 | 抽次 0 恒等校验另计。第一族抽次 1 全档，两策略共享 1 至 19 号零档，第二抽另做 G_direct 主形式 4 档。若按阶段 1 名义工作量外推超过 168 小时，零档改 9 次。实跑 E₁=19.70 小时，外推 85.26 小时，取 19。第二族按角色独立且按策略判可行，当次两项均不可行，未跑 | ADDENDUM_05.md:34、38–45，ADDENDUM_06.md:19、32–36，driver_planted.py:83–152、521–533，REPORT_CL800.md:10，READING_CL800_READOUT.md:11 [C05][C06][C08][C20][C25] |
| 读法 | U>max(Δ,零档 U 最大值) 且 V>max(0,V_ref)。V 看植入组动作捕获，V_ref 用同抽次零档动作在同面上算。抽次 1 的恢复档向上封闭，最低恢复档 L₁ 在抽次 1–3 均恢复，低一档三个抽次均未恢复，才报 L*。缺失、反常或边界不一致不报 L* | ADDENDUM_05.md:50、60–67，driver_planted.py:106–131，readout.py:97–118、179–210、386–399 [C05][C20][C23] |
| 实际结果 | 主形式 L₁=8，但 4 档第二、三抽恢复，边界不一致，无 L*。稀疏与删除各 L*=4。未把 8 或 4 直接转给新模型 | READING_CL800_READOUT.md:29–35 [C07][C08][N01] |

## 3　四条独立校准线 [C01][C02][C04][C15][C16][C17][C18][N01]

DenseTNT × W4、DenseTNT × W2、NDPNet × W4、NDPNet × W2 分列。每条按种子、F0-29 主视图、F0-36 敏感性和合格联合分别保留读数。门、物理动作、折、校正、共同场景、弃权和联合次序照原程序。联合须有相同且至少两颗通过及相同场景；不以联合掩盖单颗失败 [C02][C04][C14][C15][C16][C17][C18][N01]。

**拟采用的映射。** 两个终点都用主格 0、2、4、8、16。W4=N6−C-eval 用 P1 的横向方向，W2=S−N6 用 P2 的实际菜单位移。W4 不涉及删除，故不硬套 P_del 的短阶梯。稀疏、翻号和第二族是历史设计说明，本轮不追加这些实验。新设计没有真实收益表置换，不能称已复刻原始人群的噪声分布 [C01][C02][C05][C06][C15][C16][N01]。

1. 用各自未过滤序号、原折与合成资格掩码。令 u=t/30，z 为原生 S0 首选轨迹末帧横向坐标的符号，零取正。P0 是原生 S0 加 P3 速度层的纵向 −20、0、+20 mm 乘 u 及同一抽次共用的每轴微扰。P1 取 z·u 横向模板，P2 固定在 z·300u mm 纵向目标上按 30 帧均距选最近的真实首选替换，取它与 S0 的完整向量差，空菜单为零。并列沿用物理顺序 [C15][C16][C17][C18][N01]。
2. 对拟议校准阶梯，定义 A 为模板逐帧二维长度均值在固定全场景上的均值，无资格贡献零。用 kD/A 缩放向量，A 非正或输入缺失即不得定档。此处以可控输入位移标剂量，区别于 AutoBot 直接在动作收益上加值的 A。P2 缩放可能离开菜单；逐档列实际到最近菜单的距离及实际捕获，离开菜单的剂量不能替代原 P2 的验收。正式拟验收的 100/300/300 mm 锚点仍按原定义独立验证，未命中稳定可辨范围则标不足，不把锚点强改为整档 [C01][C05][C15][C16][C17][C18][N01]。
3. 每个 k、抽次 j 以同一经批准程序从校正到门后兑现重新拟合。U 为人工未来 Yₖ 上的全场景配对 W，I=U−W₀ 为与同抽次 P0 的增量。固定该次外折两臂的实际输出及选择，记 G(π,Y) 为同一对输出在 Y 上的配对收益。V=G(πₖ,Yₖ)−G(πₖ,Y₀)，V_ref=G(π₀,Yₖ)−G(π₀,Y₀)。只换人工目标，不再拟合。这一差中差比较同一信号下的捕获，另报 U、I、V−V_ref、U−V。V 不是因果分解，原生菜单最优值也不等于策略能拿到的量 [C01][C04][C05][C17][C18][C23][N01]。
4. 19 组零档共用在本模型的 W4、W2 和配对各臂内。校准专用随机流与原验收流分离。拟以 PCG64 的 SeedSequence 在原模型常数 125706 或 125705 后附 1268、用途号、抽次号及原序号，微扰用途 1 接种子序号、未过滤序号，打断用途 2 接种子序号、折、层、资格位。拟在批准前固化流，禁止根据表现换抽次。原 CL1257 的固定验收流保持独立 [C01][C15][C16][N01]。

## 4　无量纲门槛怎样由观测填入 [C01][C05][C17][C18][C23][N01]

**B 空效应界。** 每组独立计算 19 个 |W₀ⱼ|/D 的上侧经验分位数。取 95% 单侧预测秩 ⌈(n+1)×0.95⌉，n=19 时为第 19 小到大次序统计量，即最大值。理由是独立可交换且无并列时，再来一抽超过最大值的秩概率是 1/20；并列按严格超过算。不声称总体 95% 分位的置信上限、跨格同时保证或实测精度。若缩为 9，最大值也只能给 1/10，不能沿用 95% 说法，本轮不减抽次 [C01][C05][C20][N01]。

**M 可辨档。** 抽次 1 从低到高，在独立复算一致、门和相关分支实际可用时，要求 U/D>max(1,B)，I>0 且 V>max(0,V_ref)。上方所有档也须恢复。各颗、各视图及联合的最低档与相邻低档可能不同。取需补档的并集，补抽 2、3，同组已有则复用。W2 主格 4 档第 2 抽单列且计入并集，不重复计算。零档本身无植入，不算恢复。上档三次全过且邻低三次均不过才确定最低稳定恢复档 k*，否则 M 留空。W4 与 W2、每模型和视图不得借用彼此的 k* [C01][C05][C17][C18][C20][C23][N01]。

**区分输入与输出。** 按要求以该最低稳定档作为 M 的来源，列 k* 和该档三次实得 I/D。提议对用于 a、c 的输出门槛取该档最小实得配对增量 M=minⱼ I(k*,j)/D，同时列名义输入 k*D。这样避免把输入毫米数直接当成策略兑现毫米数。三抽下包络只是描述数，不能保证将来恢复。若坚持用 k* 本身当收益倍数，缺少输入到兑现一比一的依据，须停在此处另定。未得到稳定档或 B≥M 时不认证 [C01][C05][C17][C18][C32][N01]。

**R 打断残余界。** 按原折、P3 层和资格组内的非零循环位移，把相对 P0 的整条植入向量换给接收窗；单例不移。每抽共用同一映射贯穿拟合、调参与打分。按拟验收锚点，W4 对每抽取 max(|a_BREAK|,|b_BREAK|)/D，W2 取 |c_BREAK|/D。每项取 19 次同样的 95% 上侧秩，W4 先取最大可防同一对锚点分开选择。报告移位数、单例、同号率和可辨支持。R≥M、打断不可辨或有效运行不全均不得认证。分层同号与菜单错配能各自削弱诊断，未通过不等于发现泄漏 [C01][C04][C15][C16][C17][C18][N01]。

## 5　微扰取舍和成本 [C01][C09][C10][C13][C14][C26][N01]

CL1053 的 generate.py:10、53 使用 U(−5,+5) mm，CL1257 两决策单第 11 行改为等概率 ±5 mm。同期材料与撰写方回查均没有给出变更动机，不能把后来的解释写成原理由。两者每轴方差为 25/3 和 25 mm²。校准拟沿用与将被验收的 CL1257 相同的两点分布，防止校准与验收的背景方差相差三倍。理由是协议相配，不是证明两点更真实 [C09][C10][C15][C16][C26][C32][N01]。

**r2 更正预算。** 首稿把不同颗和视图需要复核的相邻档当成同一对，低估了上限。以一个模型的一组含三颗、两视图、两策略、完整嵌套拟合、联合与独立复算计。同一 k、同一抽次只计一次。各颗和视图的复查档取并集，两条阶梯各至多 4 个正档 × 3 抽。W2 主格 4 档第 2 抽已在其中。零档 19 组共用作 P0，三项 BREAK 各 19 组。校准上限 19 + 2×4×3 + 3×19 = 100 组。原验收另计 P0、P1a、P1b、P2 与三项 BREAK 共 7 组。合计上限每模型 107 组、两模型 214 组，实际取并集去重并按停点缩减，故障项目和等待时间另计。数值门槛均未选定。原稿按历史来源保留，预算以本页为准 [C01][C04][C14][C15][C16][C20][C39][C40][C44][C45][N01]。

**卡位与时间。** 按负责人新安排优先留 118，先做无评估源的身份核对。14:15 的 118 记录与 241 原表相比，窗口索引摘要相同，解释器摘要不同，指定目录未见六份 R9 的原落点。当前不能宣称两机可置换，未迁移或执行。若核准可在 118 的 CPU 上逐模型做完整作业，不将同一模型分散到两机，不占 241 的 7b 时段、139 的 CL1266 或 142。原候选入口使用 CPU，无需让 GPU 空转占位。CL1257 只测到输入阶段，CL1114 用短步，均不足以外推整组吞吐。若每组含独立复算需 t 分钟，每模型串行上限为 107t/60 小时，t=10、30、60 分钟的容量情景分别为 17 小时 50 分、53 小时 30 分、107 小时。两模型串行分别为 35 小时 40 分、107、214 小时。均为预算示例，无批准不试跑 [C01][C13][C14][C25][C41][C42][C43][N01]。

SUPERSEDED-OK PLAN_CL1268_K6_CALIBRATION.md 保留供追溯第一版预算，生效提案以本次 r2 为准 [C44][C45][N01]。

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
C39 | sha | T5\cl1268_k6_calibration_and_corrections\SIGN_CL1261_K6_METHODS_SEPARATE_r2.md | 1e010bc5c2bf693f6801104bda2256dd9c26590a268255ea4934f5f1eb4d9858
C40 | sha | T5\cl1268_k6_calibration_and_corrections\CLAIMS_SIGN_CL1261_K6_METHODS_SEPARATE_r2.txt | 014dc78fbd5d722c25b1762e8fdb7b42b650242bcdc1bf07f9ad4ca44e8a7642
C41 | sha | T5\cl1271_wayformer_b_issuance\OWNER_CL1271_B.txt | 6758d85b7ec89c3fbf1f23dbc83781236a4d95c99aa3698b08ed4e720349b017
C42 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1272_118_k6_metadata | 812ffd051978fc95f0a10d1559dda94daa154044ddb88223ed804b0237119ab8
C43 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\BY_HOST.tsv | d7c404346cc0ae7f7e9cfef8e9d3ceefe7efe1500203377de2be91ff45707386
C44 | sha | T5\cl1268_k6_calibration_and_corrections\PLAN_CL1268_K6_CALIBRATION.md | 3d701ab800eb82d0997118ce2303374ea19e8a0408c2e73da32198969c2f8583
C45 | sha | T5\cl1268_k6_calibration_and_corrections\CLAIMS_PLAN_CL1268_K6_CALIBRATION.txt | 0a99da437b3264cce7eb7ba496bba5671236d3e7e97d94c347a2dbbf2220a004
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
