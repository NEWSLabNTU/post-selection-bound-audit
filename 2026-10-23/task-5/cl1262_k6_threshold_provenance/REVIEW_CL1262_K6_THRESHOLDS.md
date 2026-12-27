# CL1262 | DenseTNT 与 NDPNet 正对照的 5、10 mm 从何而来 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 13:06 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

**结论［协调判断］**　建议保留每轴 5 mm 作为合成输入的设计参数，暂缓把 5、10、5 mm 作为两模型共用的放行标准。它们依次限制空效应、最低响应和打断残余。现有证据能解释这些数怎样选出，不能证明它们控制误报、漏报或代表论文关心的最小效果。我在 CL1261 把第三个数按最低响应的一半补入了待签稿。这个理由只给出了两个区间之间的距离。我撤回按该组数立即送签的建议，保留初稿原件 [C23][C24][C25][C26][C27][C29][C31][N01]。

## 1　沿着登记和提案回查

下文 C 编号对应文末原文件、路径及 SHA256，行号从 1 起。证据来自原条款、已经交回的结果摘要与静态源码。本轮没有重新运行研究程序，没有读取评估源或修改登记 [C01][C02][C03][C12][C13][C22][C30][C31][C32][N01]。

| 问题 | 已核出处与含义 |
|---|---|
| 登记要求什么 | R3 合同第 76 行 K6 要求每个模型另行批准，在首次主读取前绑定最终读取器、适配和配置，预定植入关系、独立复算和打断对照，完成逐种故障证据、全规模合成干跑、两种策略的嵌套拟合、逐颗与联合报告。原 AutoBot 的程序不能替代。CL1084 第 2、9–11、14 行要求事前定量，CL1090 第 12 行只接收设计。三处均未给出 5 或 10 mm 判线 [C01][C03][C04]。 |
| 论文用哪个尺度 | R3 第 56–57、61 行和 WOMD 补充 04 第 389–392 行规定，W4 是 N6 相对 C-eval 的收益，W2 是 S 相对 N6 的收益。主分析用全部最终场景，真实 W2 无预设方向。Δ_W 用通过可用性门的各种子原生 Top-1 ADE 场景均值的平均乘 1%，只过一颗时不判状态。K6 的诊断尺度不决定论文状态 [C01][C02]。 |
| 5 mm 原先是什么 | CL1053 的 ACCEPTANCE 第 3、7、9 行和生成器第 10、53 行把每轴噪声设成 −0.005 到 0.005 m 的连续均匀分布。合成菜单每窗只有一个外部候选。P0 看 W4 下界，P1 和 P2 看方向与幅度次序，理想路径恢复比只报数。派发第 47–50 行也没有 5 mm 空效应界 [C14][C15][C16][C41]。 |
| 5 和 10 怎样成为判据 | 两张 CL1257 决策单第 11、17 行都把每帧每轴微扰改成只取 ±5 mm，各占一半，并建议 P0 两项绝对值各不超 5 mm、独立增量至少 10 mm。两份 CL1261 执行方修订稿第 15 行明说数值来自微扰及其两倍，留待定值。CL1261 协调签字稿第 21–25 行又建议打断残余上限为 5 mm。三者均未校准 [C23][C24][C25][C26][C27]。 |

**定义［已核］**　P0 在原轨迹上加按速度层变化的纵向偏移和微扰。P1a、P1b 再加可预测方向的横移。P2 用纵向偏移寻找本窗最接近的真实候选，空菜单仍用 P0。a、b 是两个 P1 相对 P0 的 W4 增量，c 是 P2 相对 P0 的 W2 增量。B 限 P0 的两项绝对值，M 是 a 与 c 的下限，另要求 b 大于 a 且 S 选中分支实际触发。R 限分层打断后相对原 P0 的三个增量的绝对值。它们都是全场景配对点值，另拟的百万分之一毫米是复算一致性容差 [C23][C24][C25][C26][C27]。

## 2　AutoBot 当时怎样做

**第一层［已核，nuPlan 开发集原阳性对照］**　CL134 冻结稿第 409 行 Q5、CL221 晨报第 54 行和 CL156 原登记第 194 行，先把三颗 S0 Top-1 ADE 日等权均值的平均乘 1%，得到 Δ = 3.1852250056378315 mm。五个登记策略中三系统平均 U 的最大值须严格大于 Δ。CL231 第 111 行记录最大值来自 H_cv，约 0.5313 mm，原阳性对照未过 [C05][C06][C07][C08][C09]。

**第二层［已核，后来补做的灵敏度实验］**　CL156 补充 05 第 21、27–34、50、60–67、71 行和补充 06 第 19、32–39 行，只对 G_direct 和 P_del 做。置换窗内原收益，在置换背景上加入经窗内中心化的可学习信号。按全部 2,915 窗、含无机会窗、三级聚合，把能取到的最大正植入量定在 kΔ。主替换看 0、2、4、8、16 倍，删除到 8 倍。另有稀疏形式及符号翻转负对照 [C10][C11]。

恢复要求同时满足两条。三系统平均总兑现 U 严格超过 Δ 与同策略同族零档最大值中的较大者。选择动作实际捕获的植入部分 V 还须严格超过 0 与零档拟合动作在同一面上捕获的 V_ref 中的较大者。前者挡背景，后者核实是否捕获了放进去的信号。旧稿的 M 代表零档最大值，与新提案最低响应 M 含义不同 [C10][C13][C25][C26][N01]。

**实测［已核］**　CL800 门禁第 9、16–20 行和首次读数第 11、18、29–35 行记载，61 组完成，第一族每策略 19 次零档，第二族不可行未跑。零档最大值分别是 0.11808 和 0.09503 mm，均低于 Δ。主替换首抽 8Δ、16Δ 恢复，4Δ 首抽只部分恢复、另两抽恢复，故没有一致边界。稀疏替换和删除的已测边界为 4Δ。即使同一模型、同一量纲，信号形式已影响可恢复程度。4Δ 也不能当成新策略平均增量的阈值 [C10][C12][C13][N01]。

**适用范围［已核］**　AutoBot WOMD 的正式终态记录确认三颗完成。CL1036 第 17 行确认 14 槽旧路径基准与委托输出一致，Wayformer 设计第 22 行也区分历史复现和已知效应植入。这些证据不能推出两个 31 槽新模型对 10 mm 的灵敏度 [C01][C20][C39][C40][N01]。

## 3　现有证据能否推出数值

- **空效应［推导］**　CL1053 连续均匀微扰的单轴方差为 25/3 mm²，CL1257 两点分布为 25 mm²，相差三倍。后者每帧二维模长固定为 5√2 ≈ 7.071 mm。W 是两条策略的平均误差之差。即便固定两条输出路径，反三角不等式给出的保守扰动界也是每臂 5√2、两臂合计 10√2 mm。这只是上界示例，不能替代重拟合后的空效应界。若两臂都退回同一校正路径，差值又恰为零 [C01][C02][C15][C16][C22][C23][C24][N01]。
- **最低响应［推导］**　末帧 100、300 mm 按帧号除以 30 线性增长，三十帧平均绝对植入量是 51.67、155 mm。拟合折内的逐坐标中位校正可能吸收信号，N6 还受方向、步幅和出手门影响。P2 的 300 mm 只用来找候选，S 要超过同窗的 N6。轨迹可达、实际出手和收益都不能由目标幅度推出 [C01][C03][C23][C24][C35][C36][C37][C38][N01]。
- **分母［条件推导］**　两模型各颗过滤前均有 5,858 窗，3,247 窗有替换。WOMD 补充 04 第 343 行和 CL1257 第 18、40 行规定无资格窗两臂都回到基线。假设全部保留且两侧支持相同，全窗 10 mm 要求有资格窗的平均配对增量达到 10 × 5858 ÷ 3247 ≈ 18.04 mm。这里仍包含有资格但未出手的窗。这只是换算，不是正式分母、实测增益或新门槛 [C01][C02][C22][C44][N01]。
- **打断［判断］**　R 取 M 一半保证达到下限的正信号与允许的残余相隔至少 5 mm。这个间隔不控制误判概率。组内非零循环位移仍可能保留相同方向，P2 位移也可能脱离接收窗的候选集合。打断后变小不能单独证明原关联已辨明 [C23][C24][C25][C26][C27][C28][C31][N01]。
- **历史合成证据［已核］**　CL1053 高幅 W2 为 +35.135 mm，违反原方向假设，停止。CL1056 保留判据、把两轴分开，P1 两幅理想路径恢复比约 0.574 和 0.573，P2 约 0.888。CL1061 与 CL1084 第 16 行将其局限于合成构造和分层中位数。CL1114 第 25 行的大信号接线也未校准新模型的小增量 [C03][C17][C18][C19][C21]。

## 4　两模型共用到哪一步

**建议［未签］**　共用生成原则、三十帧单位、配对分母、独立复算、故障分类和打断读法。按模型分别说明 W4 解析修正和 W2 候选选择各要辨别多大的响应、容忍多少空效应与残余。允许同数，不要求硬拆不同数字。两者可替换窗数相同，赢家轨迹、方向可学性、校正后的残差和实际候选相对 N6 的可得收益未证相同。原生首最大都先取，只有六权重敏感性视图的归一化分别为稳定 softmax 和除以总和。不能靠该归一化差异推断主视图必须采用不同阈值 [C01][C22][C23][C24][C25][C26][C35][C44][N01]。

**处置［未改变登记］**　若负责人要两条管线都能识别同样大小的人工信号，可将这组数逐模型明定为事前验收目标，承认没有检出率保证。若要称为经校准的共同科学界限，现有材料不足。先保留两份待审稿和各模型对应的复算、故障证据。程序不符要查错，程序一致而信号不足记证据不足，两者都不能据此通过 K6。无须为了补这个解释新增评估访问、重跑 AutoBot 或另设测试。参数未定前不运行全规模植入，不按观察结果改线。正式论文判据不变 [C01][C02][C03][C22][C25][C26][C27][C42][C43][N01]。

**独立意见［已核］**　Claude 的 CL1261 原文第 37–41 行质疑两数依据。其空菜单率猜测与本轮相同覆盖数不符，不能据此分门槛。OpenAI 本轮用 gpt-6.3-astra 收到一次完整回复，原文第 3、25、27、40 行允许同尺度目标，保留按模型、按对比判断。两份独立意见均未作为运行授权，不采纳与本问题无关的附加检查 [C22][C28][C29][C30][C31][C32][C33][C34][N01]。

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C02 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C03 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\CONTROL_E9_r2.md | 0869806a0110d307b8070cb5f804c6c9e93e21ee5e247055bb6490f12261c3cf
C04 | sha | T5\cl1090_gate_cl1084_reader_stage_e_return\GATE_CL1090_CL1084_READER_STAGE_E_RETURN.md | d5f897b5d613bac0726da2edd57c7651698ba98cd7e3f1180ccbb9e8fc6b1e8e
C05 | sha | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd
C06 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de
C07 | sha | T5\cl221_seed1_unattended_chain\MORNING_SUMMARY.md | 3cf4c669777f8c42589c1d6f769694b0ee3901ad70f9dcb2657aae669d07f531
C08 | sha | T5\cl231_policy_stage_real_run\REPORT_CL231.md | acd8d4e5eb064f62def7ae2ebcb0c5dbb544f4bb7eb009e3ff684c859934447f
C09 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md | 68e134b9880cf4da4bcd5ef12dd8fd5c95231022673e5e39feb64009de5493bc
C10 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | dcd7b4bc21eae945ad4af6d9cb3ef4cf82164aff4f6d9751096ae8035e51a40e
C11 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_06.md | 866ddea830b271cbc5ae1003dd87eb105aaba2e1ac1cad61e16dae095144a1dc
C12 | sha | T5\cl800_cl739_real_run_dispatch\GATE_CL800_REAL_RUN_DELIVERY_r2.md | f5a78823f5e2e1a7ec1a3b46a286de24618816264d1ad5e1bc17959b17450b04
C13 | sha | T5\cl800_cl739_real_run_dispatch\READING_CL800_READOUT.md | 0ee9fc5d8fba9f7a839807a90e95e5bb109fed02896368aecd0c194dd83498a2
C14 | sha | T5\cl1053_dispatch_reader_positive_control\DISPATCH_CL1053_READER_POSITIVE_CONTROL.md | c59f5830098627b720103f359c412881595504be20d34aa50b3970c1736279d0
C15 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\ACCEPTANCE_CL1053.md | c8d12fcb70a86523d70042226960fbf84ca57f7cb7aa28bb9ed2ac2f89ea446c
C16 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\generate.py | e2cb5fe9e072e016b1fb248e9f2239b4a672bbefa7be76e629dc98e433ae6b5f
C17 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1053_e\REPORT_CL1053_PC_STOP_R3.md | 8dbc3132303d2c16f1ae1e98316032c47fbf3f397971a9055f541fd788e88de4
C18 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\REPORT_CL1056_ORTHOGONAL_POSITIVE_CONTROL_R3.md | 0f9c183f801f95a01237eeb8903316576b84fb0182655456b6544156f60c4e9a
C19 | sha | T5\cl1061_gate_cl1056_reader_positive_control_pc\GATE_CL1061_CL1056_READER_POSITIVE_CONTROL_PC.md | 7869eacb123dc4954c9da97afaaef418b5448e1be9365cc9ef2a9ee47f64c65f
C20 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\REPORT_CL1036_D.md | cfde9557184d0c2d7a833e546e975a7aea6d4b208ec4f609ac9cf427fd8617e7
C21 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\REPORT_CL1114_H_r3.md | c61d6a42658ef94e04cfd8fcd8542807189ca9869632d22877347c8506d8b9e1
C22 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\REPORT_CL1257_r3.md | bfb4844247cb9bd211b911ca4d50582870ab3cee55acda50fb725f4b1f76f078
C23 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\DECISION_DenseTNT_r2.md | 1372cc595ae9027ac39c2e460503b256a793a85c300adb3c103845c7bd40bb69
C24 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\DECISION_NDPNet.md | 5f607f5bd441d3f48d5ef5e8cb2a177acc27b2715009a9a470c98d4ddcfca24e
C25 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\cl1261_e9_text\K6_DenseTNT_PROPOSAL.md | 995fbc408b67994489a5867811aae78af914c373dad086793a3773d2f9bc864b
C26 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\cl1261_e9_text\K6_NDPNet_PROPOSAL.md | 0d6d1b79bc8234010ea8659803111abe52e04ab48663e4d6e84cfe06ec445dbb
C27 | sha | T5\cl1261_womd_e9_scientific_review\SIGN_CL1261_K6_METHODS_SEPARATE.md | 6a569af3c9b4a27149fa5394998c1ef67525fe3f17fa212b5b8fceb5ca1ff7a7
C28 | sha | T5\cl1261_womd_e9_scientific_review\RAW_CL1261.md | 4f797b025eba4cfa1959a525396e8526c415153e9eede88cd992ffe00d363b3e
C29 | sha | T5\cl1261_womd_e9_scientific_review\REVIEW_CL1261_E9_BEFORE_SIGNATURE_r3.md | 444d6a3795ca5567f4cba9b430451096733e16720fef526a360a10538eaf6ddf
C30 | sha | T5\cl1262_k6_threshold_provenance\QUESTION_CL1262.md | 457c73baabf7204adadfb9b8b96773fcd23cce4bd35b8b391a3e69557f525a30
C31 | sha | T5\cl1262_k6_threshold_provenance\RAW_CL1262.md | 6182a77769d98e4076e8105f3480b97d0d3bd81b592ff624e247f5d739688c15
C32 | sha | T5\cl1262_k6_threshold_provenance\RECEIPT_CL1262.txt | bde4a08460017eeb7ab387f38ca89ba19e3533874c0923a7b57d6e0c3f860abf
C33 | sha | T5\cl1262_k6_threshold_provenance\PLAN_CL1262_OPENAI.md | 32820bdc06e272a5678da900e7bb053c04ad411732cc28f189273e2edceeb804
C34 | sha | T5\cl1262_k6_threshold_provenance\CLAIMS_PLAN_CL1262_OPENAI.txt | ecb76de1a756dbf3badf5c9e278d519ede66b2e604bac56b3757ea3b7350352f
C35 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\primitives.py | dc1d4e3e00c6c16630af6f109266d9063ad707f03efe3262d1db48801ecf7bbb
C36 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\analysis_core.py | 7f1d6e0349f81cf6af88cc50285bd141653e4ee1f1f3b572018a802ecba66267
C37 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl244_core.py | 97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c
C38 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl243_core.py | 5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8
C39 | sha | T5\cl978_keyan3_gate_cl436_formal_terminal\GATE_CL978_CL436_FORMAL_TERMINAL.md | ff60744e43d2838fe1ee7031e36f0ab78f5069465fbefb20f0a45866b8e9a69f
C40 | sha | T5\cl992_wayformer_womd_training_package\DESIGN_WAYFORMER_WOMD_20261206_r2.md | 2619bb9f33a6d32714459705594328f75aae92cbe4f51a90e5d0f531c482bf0d
C41 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1056_f\generate.py | e2cb5fe9e072e016b1fb248e9f2239b4a672bbefa7be76e629dc98e433ae6b5f
C42 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\DenseTNT_E9_REVIEW.json | a46c184cd3f683a15f4ba78bdeb041b8e31aa3809b6d6ee74da2cad2f92711c9
C43 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\NDPNet_E9_REVIEW.json | 59c2c623672813821629b598a6f37b75b2f764a9a90b7a0c19b796b727bc753a
C44 | sha | T5\cl1256_original_sites_and_nuplan07\GATE_CL1256A_MAINLINE_RECEIPTS.md | 6e55f385fa9c5006365a2afe22b304c578cbeaa8e7e820f28b8dbff98a59e096
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
