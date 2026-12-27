# 派发 CL1054：合同 r3 第二轮终审意见的取舍，与冻结前最后一版候选的改动清单

Tier 1 - 判错的代价：把第二轮终审指出的矛盾带进冻结的合同，或把评审建议里没有出处的句子当成登记写进去；恢复途径：本件只放行在 PC 上改出新候选并过门，不冻结，可以重做 [N01]。
Action: none

写于 2026-12-12 23:32，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
本件取代未发出的 `DISPATCH_CL1054_CONTRACT_R3_SECOND_REVIEW_EDITS.md`（审查门因一处行号未带标签而拒绝，只改了第 4 节表中一格的写法，实质未变）[N01]。
收件：交付 `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\REPORT_CL1049_POST_REVIEW_CANDIDATES_R3.md` 的会话（合同 r3 起草线）[C01]。

- **发出条件：** 负责人转发本件即可；本件不批准冻结、读取或任何服务器动作 [N01]。
- **支撑的论文句：** NDPNet 与 DenseTNT 在 WOMD 评估集上的各项读数，按这份合同定义、读取和表述 [N01]。
- **检查纪律 v4** 随附 [C02]。可以用子代理或工作流；代理的结论不直接采用，进入交付的每一点由你保存的脚本重新得出并打印观察值与期望值；交付附代理工具调用的范围记录；代理同样受纪律第 13 条与本件访问块约束 [N01]。

下文 M 指合同候选 [C03]，R 指 R1 规格候选 [C04]，数字是这两份文件的行号；“终审”指第二轮终审意见 [C05]。

## 1 终审意见我怎么核的

- 终审意见的摘要与来信一致；它的回执末行通过，记录的摘要等于盘上文件 [C05][C06]。正文到 claims 块之前我全文读了 [N01]。
- 结论是“改完列出的几行后可以冻结” [C07]。
- 下面第 2 节每一条，我都对着合同、R1 规格和登记原文核过它指出的矛盾是否存在；核到的出处写在各条里 [N01]。
- 设计页的勘误（终审 B 节）是我的事，我另出设计页新版本，不在本件范围 [N01]。

## 2 要改的八处

每条给：要达到的性质；它防的是什么；终审给的英文条文在哪一行。条文以终审的英文为底稿，可以为了与上下文衔接做最小改写，性质不能变 [N01]。

| 编号 | 位置 | 性质 | 防的是什么 | 我核到的 |
|---|---|---|---|---|
| H-1 | M119 末句 | 缺一件噪声产品，绝不免除 T3 或 T4 的访问条件；只对已合法取得的结果，把依赖它的量记为不可用。M103 的整组闸不动 | 有人按 M119 的字面，在十二件少一件时给另外两颗开噪声读取 | M119 现文无条件 [C08]；M103 要三颗各四件 [C09]。终审条文 [C10] |
| H-2 | M73 首格与末格 | 原 T 只用主读取的记录算；S、T′、S′ 用主读取与噪声读取的记录算。原账本或原赢家被牵涉时，第 9 项与第 10 项的判读都扣住，等负责人处置，并追到每个受影响的量，包括已报的主读取结果 | 原赢家错绑时，有人以“搜索比值不直接依赖”为由先发第 9 项的句子 | 登记原文写的是先有裁定才能作任何判读，范围含搜索的比值 [C11]；旧读取器同时扣住搜索与重测 [C12]；M73 现文是“dependent interpretation” [C13]。终审条文 [C14] |
| H-3 | M103 首句与末格，R12 同步 | 每颗的主读取完成且过可用性门，这个检查在任何噪声读取的访问之前。跨种子只用已保存的、获准的键和标量 | R12 现文“才评分”可以读成先取真值再判门 [C15]；M103 写“只用标量”，R12、R13 写的是键和标量 [C16] | 终审条文 [C17] |
| H-4 | M104 与 R12 的例外 | 本颗省略噪声读取时默认不开曲线读取；负责人另裁次序时，这个例外不改变任何别的门（过门、本颗自己的非空具名封存范围、三颗回执、独立放行与访问记录） | 借“另裁次序”让没过门的种子进场，或把别颗的曲线清单当成本颗的 | 终审条文 [C18] |
| H-5 | M102 披露句，R14 随引用 | 先后关系只对两件都发生过的事报告；没发生的读取，写明哪件没有发生及原因，不为它建访问条目 | 过门失败的种子没有噪声读取，“早于或晚于”填不出 [C19] | 终审条文 [C20] |
| H-6 | R11 的“或”，R13 首句 | 主读取入口的检查对每颗保留的种子都做；走事前的两颗后备时，另外还要有入账的决定与签核，不是二选一。R13 的“三颗收齐”只适用于三颗路径 | 后备签核顶替了保留种子的产品核验 [C21]；两颗后备永远等不到第三份状态 [C22] | 终审条文 [C23] |
| H-7 | M84、M103、M104、R12 的出处 | 这几处不再绑我的派发 CL1049。M84 是抄录约定，用 N 标签或我的把关记录 [C24]。M103、M104 按终审第 56、57 行列的登记行与负责人原话分别绑 [C25][C26]。逐颗跳过、原闸怎样分到各次读取、缺读例外这三样在登记和负责人的话里都没有原句，正文里写明是本合同的适配，由负责人批准最终字节的记录来承担 | 冻结件把一份派发当成登记或负责人的依据 | 这一处是我在 CL1050 把关时漏的 [N01] |
| H-8 | M1、R1 标题，M7、M9 | 标题不带任务编号和“candidate”以外的状态词；删去“Document review is complete.”；候选阶段仍标候选，冻结记录里写批准的文件与回执 | 冻结件自称评审已完成、标题指向旧任务 | 终审条文与标题写法 [C27] |

另加一处，出自终审 C 节，我决定写进合同：

| 编号 | 位置 | 性质 | 说明 |
|---|---|---|---|
| H-9 | K6（M76）末尾加一句 | 每个模型的第一次主读取放行之前，把它最终的读取器、适配器、配置绑定到两样证据：逐种接错的故障证据；在获准的无标签输入上、用合成结果做的正式规模干跑。植入关系、独立参照、打断信号的对照都事前写定 | 终审条文 [C28]。负责人的话是“先排正对照方案” [C29]，没有说过这是放行的硬条件；这一句由负责人在批准字节时一并决定，我会单独指给他看。正文里把它标为本合同的适配，不标成负责人裁定 |

## 3 不改的

- 不恢复 K3b 原来那句短句；引用 A04 第 1a 步已经够 [C32]。
- R1-4 不补回“曲线不进读法” [C30]。
- M11、M61、M71、M101、M107 不动 [C33][C34]。
- 不新增“三颗主读取全部完成”作为第一颗噪声读取的前提 [C17]。
- M103 里这几句保留原意：三颗不全过门就不出第 9、10 项的读法；两颗后备另算；不重开真值；每次获准的读取只跑一次，失败即停，不改代码重跑 [C09]。

## 4 我的封存看法与终审的对照

送审前我写了看法并封存 [C31]。现在路径给你，供核对，不需要你做什么 [N01]。

| 问题 | 我封存的看法 | 终审 | 现在 |
|---|---|---|---|
| 能否冻结 | 可冻结或只需小改 0.55 | 改几行后可冻结 | 采纳；改动比我预想的多 |
| 把派发当出处 | 会被指出 | 指出，给了替代出处 | 采纳，H-7 |
| 标题与 M9 的状态句 | 会被指出 | 指出 | 采纳，H-8 |
| 设计页不完整 | 0.6 | 指出多处漏项 | 采纳，我另出新版本 |
| 正对照挡在哪 | 不挡冻结，挡第一次主读取放行；终审同意 0.6 | 同意 | 不变，H-9 |
| H-1、H-2、H-3、H-5、H-6 | 没有预见 | 指出 | 采纳；这五处是我在 CL1050 把关时没看出来的 |

## 5 统筹的错

- CL1050 把关时没有指出候选把我的派发当出处绑定，也没有看出 H-1、H-2、H-6 这三处矛盾 [N01]。
- 我给终审的补充 01 把三项植入检查合称“20 个合成窗”。实际只有经过拟合的那一项是每颗 20 窗；收益反号那一项是每颗 35 窗里改一个动作；对比算式那一项直接用三个标量 [C05][N01]。

## 6 交付与约束

- 新文件名，旧候选与回执都留着。相对 M 与 R，改动只落在第 2 节点到的位置；给差异文件，并说明每一处对应哪个编号 [C03][C04]。
- 新写进去的数，登记或代码里的值与你要写的不同：停下列出，不改数字 [N01]。
- 第 2 节哪一条照做会与登记原文或合同别处矛盾：指出文件与行，那一条先不做，其余照做 [N01]。
- 需要访问块以外的出处：一次列全，其余照做，不用停 [N01]。
- 两个候选都过 v6；被拒的回执留着。不送审、不冻结、不连服务器、不读真值 [N01]。
- 交付一份报告，末尾附 claims 块并通过 commit_gate；交付后停步。我按差异把关后交负责人批准确切字节 [N01]。
- commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪几行。出现 MISMATCH 仍须停下 [N01]。
- 第 0 步：核本件旁边的 CLAIMS 文件末行是 RESULT: PASS，记录的摘要等于你收到的字节 [N01]。

## 7 我读了什么

- 全文：终审意见正文（claims 块之前）；它的暂停记录与确认记录 [C05][N01]。
- 部分：终审的 claims 块只读 A 节与 C 节用到的条目；A04 只读本件引到的行；旧读取器只读两处 [N01]。
- 没读：终审的核对脚本、它的原始输出和扫描记录 [N01]。
- 终审 B 节（设计页）的各条我读了，还没有逐条对登记原文核；那是我出设计页新版本时要做的 [N01]。

```access
READ  | pc | T5\cl1054_dispatch_contract_r3_second_review_edits
READ  | pc | T5\cl1051_design_contract_r3_and_second_review
READ  | pc | T5\cl1052_own_view_contract_r3_second_review
READ  | pc | T5\cl1053_dispatch_reader_positive_control\USER_INSTRUCTION_20261212_2308_POSITIVE_CONTROL_PLAN.md
READ  | pc | T5\cl1050_gate_contract_r3_post_review_cl1049
READ  | pc | T5\cl1049_dispatch_contract_r3_post_review
READ  | pc | T5\cl1048_own_view_contract_r3_final_review
READ  | pc | T5\cl1047_dispatch_contract_r3_final_review
READ  | pc | T5\cl1046_gate_contract_r3_candidate_cl1045
READ  | pc | T5\cl1045_supp_cl1043_two_source_files
READ  | pc | T5\cl1043_ruling_contract_r3_candidate_tags
READ  | pc | T5\cl1041_gate_contract_r3_draft3
READ  | pc | T5\cl1035_contract_r3_review_draft2_three_reads
READ  | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\*
READ  | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep
READ  | pc | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md
READ  | pc | T5\cl1017_ndp08_243_and_118_reuse
READ  | pc | T5\cl337_noise_addendum03
READ  | pc | T5\cl428_womd_addendum04_freeze
READ  | pc | T5\cl275_noise_controls_v0_2
READ  | pc | T5\cl436_womd_reader_implementation
READ  | pc | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md
READ  | pc | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md
READ  | pc | T5\cl635_skills_release_active
READ  | pc | T5\cl958_reviewer_tools_v6\r3
FORBID | pc | T5\cl250_womd_eval_ledger_forward
FORBID | pc | T5\cl149_seed2_usability_gate
```

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\REPORT_CL1049_POST_REVIEW_CANDIDATES_R3.md | d6437f9082d847cf4047ca2902c31b49d1e78681c63fc6511de3c812c4bceb95
C02 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | eb730d048235a8d70b94fcb489f6691a3f8c5e9da47fbd409a3f0c9a4a0ec837
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1049_R2.md | 88f15a9f42c6806e818d5a8ff77bf346cc3b6f7d6ee65c03bb410089ba161b42
C05 | sha | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 272e60ae34a719c46190b81bfcbe9a1382ba7ccef9fecf028c034da479e7d2fa
C06 | output | T5\cl1051_design_contract_r3_and_second_review\review_out\CLAIMS_REVIEW_CL1051_R3_r2.txt | regex ^RESULT: PASS$ | exactly 1
C07 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 8 | contains "改完列出的几行后可以冻结"
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 119 | contains "A missing noise product limits its own comparison"
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 103 | contains "require the exact four T2 reading-subset products for each registered seed"
C10 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 24 | contains "A missing product never waives a T3 or T4 access requirement."
C11 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 231 | contains "包括搜索的比值；这种情形须先有用户裁定，才能作任何判读"
C12 | line | T5\cl436_womd_reader_implementation\code\womdr\readings.py | 334 | contains "for k in ('search', 'retest'):"
C13 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 73 | contains "hold all dependent interpretation for owner disposition"
C14 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 32 | contains "withhold both item 9 and item 10 interpretations pending owner disposition"
C15 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1049_R2.md | 12 | contains "本颗主读成功并过可用性门后才评分"
C16 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 103 | contains "Use saved scalars only for cross-seed work"
C17 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 38 | contains "Use only saved permitted keys and scalars for cross-seed work."
C18 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 42 | contains "A sequence exception changes no other gate."
C19 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 102 | contains "preceded or followed its own main read and its own noise read"
C20 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 46 | contains "Report before or after only for pairs of events that occurred."
C21 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1049_R2.md | 11 | contains "或负责人事前入账的后备与签核"
C22 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1049_R2.md | 13 | contains "三颗主读成功收齐后只用签收的主产物"
C23 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 50 | contains "Apply T1 checks to every retained seed."
C24 | sha | T5\cl1046_gate_contract_r3_candidate_cl1045\GATE_CL1046_CONTRACT_R3_READ_r3.md | acbc39ce2c19368ef69ef2dfefd8973f26df58fa53227447b03b1b0c6131ab60
C25 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 54 | contains "不用 CL1049 的 C449 充当登记或负责人依据"
C26 | ruling | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md | 5 | contains "同意曲线另读一次真值"
C27 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 59 | contains "CL1041 留在版本史"
C28 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 147 | contains "bind its final reader, adapters and configuration to the fault evidence and a full-scale dry run on authorized unlabelled inputs with synthetic outcomes"
C29 | ruling | T5\cl1053_dispatch_reader_positive_control\USER_INSTRUCTION_20261212_2308_POSITIVE_CONTROL_PLAN.md | 5 | contains "先排正对照方案"
C30 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 69 | contains "R1-4 不必补回"
C31 | sha | T5\cl1052_own_view_contract_r3_second_review\OWN_VIEW_CL1052_CONTRACT_R3_SECOND_REVIEW.md | 49bf199df6ed6c3147d8d3d54eb18c0a90297cfbb3d5e143784d00fce0adffd5
C32 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 28 | contains "不恢复旧的短句"
C33 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 67 | contains "M11、101 的主读优先和至多三读保留"
C34 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 68 | contains "M61 已规定点值在带外时也按首个命中"
N01 | nocode | 统筹的取舍、派发要求、范围、阅读说明与自己的错
```
