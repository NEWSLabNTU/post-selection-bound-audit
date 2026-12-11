# AutoBot WOMD 负责人讨论材料与一页设计
Tier 1 - 讨论影响后续选择，可按冻结登记重核；本页本身不批准任何执行。
Action: none
依据 CL635、research-core 与 v5。科学对象为三个冻结 AutoBot WOMD checkpoint 的最终合格场景。[C01][C04][C05]

## 决定与方法

建议保留三颗各一次的访问机会。当前适合讨论下一阶段在 241 用真实无标签输入配合合成标签走一遍三个种子和 joint；正式访问另议。已有候选替身证据应直接计入。完成上述工作还涉及最终候选和配置绑定、停步口径、一次最终跨家族审查以及正式访问的独立决定。[C04][C05][C14][C15][C16][C19][C20]

## 科学设计和理由

主论文问题是一次前向定步长修正 N6 在 WOMD 上能否优于按评估折训练的修正 C-eval（W4）。关键次要问题是换对象策略 S(F0) 在 N6 之上还能增加多少收益（W2）。W1 比较 S(F0) 与 C-eval；W3 比较训练偏差表 C-train 与不修正。保持同一批场景可核 W1=W2+W4。W2 比较完整策略，不能把差值单独归因于对象身份。[C04][C13]
对照包括已知答案的替身和独立重算、零幅度整账本复现、正幅度扰动复测、同方向信息的一次前向臂，以及用供体残差重算菜单的安慰剂。机会大小、改善是否来自方向先验、选择是否在已有修正上增益，分别由 oracle、修正臂、W2 回答。供体只作描述。S1 用损失侧 L 判断符号，不把几何上保证的收益侧一致率当独立证据。[C04][C05][C07][C08]
分辨率为通过种子原生平均 ADE 的 1%，按种子等权得到 Δ_W。W1–W4 用配对场景重抽 20,000 行的边际 95% 带。同批次的前 2,000 行供原登记项使用。两颗通过须标“三颗登记种子中两颗通过”；一颗只列该颗，零颗只列门与缺失。搜索与扰动复测的读法另需三颗通过。[C04][C05]
| 区域 | 可写的研究结论 | 后续解释 |
|---|---|---|
| 甲：下端正、点值达到 Δ_W | 策略提高收益，点值达到登记尺度 | W4 或 W1 可按冻结原句称复现；核 W2 是否还有增量。[C04] |
| 乙：下端正、点值低于阈值、上端达到阈值 | 有正收益，达到登记尺度仍有可能 | 报点值与区间，不把规模定论。[C04] |
| 丙：下端正、上端低于阈值 | 正收益小于登记尺度 | W2 落此格时说明换对象策略的额外收益上界较小。[C04] |
| 丁：下端非正、上端低于阈值 | 排除达到登记尺度的优势；整带为负时报告参照更好 | 对照 W4 与 W2，保留负方向。[C04] |
| 戊：下端非正、上端达到阈值 | 数据分辨不了零和有意义的改善 | 报支持与区间，暂缓机制归因。[C04] |
S1 的站点平均 L 达到 0.80、介于 0.50（含）与 0.80、低于 0.50，分别依冻结措辞报告确认、部分确认、未确认；查看切换分层与种子限定语。[C07][C08]
本次审查者独立概率按可用带条件写入单独目录，只供事后校准。承诺摘要（连续拼接两段）为 78bd93a2e3b2186b5daaeeaa017abc80 5de70613af6f09fea20d47592470207a。原登记预测维持原事件、原层级与判分规则。[C04][N01]

## 主要风险与会改变决定的证据

最昂贵的错误是三颗都花掉读取后，才发现 joint 因并列停步、字段泄露或主表比较错配。仅核总数会漏掉动作身份或方向反接，仅核区间水平会漏掉主带来源错配。可改变当前判断的证据包括同键自比较和独立重算、显式正并列处置、三颗及 joint 实际加载身份、早于受保护查找的访问记录、失败边界记录、145 遮蔽与 222/225/228/229 的最终出口对账。[C05][C12][C15][C19][C20]
工作量可界定为一套候选和环境绑定、一次三种子加 joint 的无标签整链、一次最终证据审阅。正式访问另需三次种子读取。合成规模产物约 6.47 GB，内存规划值 13 GiB；真实无标签整链的耗时、现场余量与实际生产耗时仍未知。等待使 WOMD 的跨数据集论文判断延后，课程用数的隔离条件也继续有效；已有训练、账本和冻结登记可保留。[C04][C14][C15][C16]
负责人本轮确认 12 月 3 日日志改动出自 Wayformer（5）。两个会话任一方准备写前，都由负责人先排定次序；需先记后读的作业连访问一起等待。[N02]

## 一个备选

暂缓真实无标签整链，保留当前无标签产物和一次访问机会。此时可以讨论冻结假设及合成规模证据，WOMD 上的效应、种子可用性和正式发布资格继续待定。[C04][C05][C14]

```claims
C01 | sha | T5\cl841_research_core_current_copy\SKILL_research-core_20261201_1301.md | 4707a609a3fc1fe63df82a892e0b4533b7b2e82e5424aeb6893d99bca7be6d38
C02 | sha | T5\cl250_womd_eval_ledger_forward\REPORT_CL250_PHASE_B.md | 2f6c753a09625a085ff405bc6173f2cc6ed1142136ac9703791b1bf4d9d1f958
C03 | sha | T5\cl250_womd_eval_ledger_forward\REPORT_CL250_SEED3.md | b7226958c4ff6e08f40595b324c80a7ca354df6075c5206e5215149417a40ec8
C04 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C05 | sha | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12
C06 | sha | T5\cl435_gate_reader_spec_v0_3\GATE_RECORD_SPEC_WOMD_READER_v0_3.md | 9737471fbce3298569f2e2d888ddc5c10e3d225c6f1ced8a001839f91f1cd890
C07 | sha | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md | f5aae6b79b695585723f73264277580261a5439ca072968f9debd9e7c2f8eb3b
C08 | sha | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b
C09 | sha | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\FREEZE_RECORD_PROJECTION_SIGN_v0_10.md | 3fb122e495c6e212b006673f8f90e2275ccc200184d2c27892f4bac2fb454bbf
C10 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de
C11 | sha | T5\cl641_cl308_wave2_final_gate\GATE_CL308_WAVE2_FINAL_AND_SEED08.md | 10df092afd6ad60fd9ee7bd6d2784a70ac0c76d0d985d9b045d325c3a235ac01
C12 | sha | T5\GATE_CL436_TABLE_DESIGN_R3.md | 2638a75e2eccd7205e7ff556770deee5ee11f91d9744339a3a41a071c91123ac
C13 | sha | T5\cl436_results_table_design\WOMD_METHODS_AND_TABLE_LEGENDS.md | e7973ef67892c8dcd17b8bbdaf11d48fcb4fa24079e6d8d2289542ecce02624e
C14 | sha | T5\cl436_womd_reader_implementation\s12\records\cl298_after_ssh\report12_candidate_and_originals\FREEZE_CANDIDATE_CL436_dev33_CODEX.md | b546c97c6d5de780126fc80d6938ae8c1f7cfc7d215d3775c685d2428f455f57
C15 | sha | T5\cl436_womd_reader_implementation\s12\records\cl298_after_ssh\report12_readback\CL298_REPORT12_EVIDENCE_AND_GAPS_r2.md | 554f6f71493f83b03cb8561bc5b777ff116c06c9a4ace3029c4d38f8536148cc
C16 | sha | T5\cl436_womd_reader_implementation\s12\records\cl298_after_ssh\report12_candidate_and_originals\REPORT12_CANDIDATE_AND_ORIGINALS_r2.md | 1c0f4601831c5bdd8deffe6d0becc2dfbfe9c788d8e814b42cfb2a6abb42ea94
C17 | sha | T5\cl436_womd_reader_implementation\s12\records\cl298_after_ssh\CL298_DEV33_STATUS.md | 372ba992e0a584b2f285bb89cb0db3ea6cbd1beb8832ef82a2f3307a214aa862
C18 | sha | T5\cl547_cl436_attempt_paths\ADVICE_CL436_ATTEMPT_AND_FAILURE_PATHS.md | d084d2005d5f2bc36bf5c376af4481e2c1d445c0842e5d6f64e9b1718549c5e7
C19 | sha | T5\cl549_cl436_s35_r2\RULING_CL436_S35_AND_NEXT_MATERIAL_r2.md | d149216eaf14b2260ef3a031c3b3dbe29697e25db20268d654c7fad2dc390951
C20 | sha | T5\womd_projection_s1_local_audit\WOMD_PROJECTION_S1_LOCAL_AUDIT_r2.md | 84a9aa712e3f86aad4c180ef796438df490a2bf8bf00659ffbb77cd326fbaf91
C21 | sha | T5\HANDOFF_CLAUDE_RESEARCH_HQ.md | ae9f11c9101354c7b16c3a2a22c207a77d91d7c086c9bd0dcf3fd28054e218b4
C22 | sha | T5\HANDOFF_CLAUDE_RESEARCH_HQ_20261125_ADDENDUM_05.md | 4ffe89042681790b646307ef65518975631d6c6f07b793f1c01b61853f1b664e
N01 | nocode | 当前审查者独立的盲态主观概率与加盐承诺；无代码行为断言。
N02 | nocode | 负责人本轮指定的共享日志协调规则。
```
