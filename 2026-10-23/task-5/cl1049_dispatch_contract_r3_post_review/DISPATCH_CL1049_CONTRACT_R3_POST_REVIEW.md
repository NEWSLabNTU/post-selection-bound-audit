# 派发 CL1049：合同 r3 终审意见的取舍，与最终候选的改动清单

Tier 1 - 判错的代价：把终审指出的缺口带进冻结的合同，或把评审建议里与登记不符的句子抄进去；恢复途径：本件只放行在 PC 上改出一个新候选并过门，不冻结，可以重做 [N01]。
Action: none

写于 2026-12-12 22:33，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\REPORT_CL1045_ORIGINAL_SOURCE_BINDINGS.md` 的会话（合同 r3 起草线）[C01]。

- **发出条件：** 负责人转发本件即可；本件不批准冻结、读取或任何服务器动作 [N01]。
- **支撑的论文句：** NDPNet 与 DenseTNT 在 WOMD 评估集上的各项读数，按这份合同定义、读取和表述 [N01]。
- **检查纪律 v4** 随附 [C02]。可以用子代理或工作流；代理的结论不直接采用，进入交付的每一点由你保存的脚本重新得出并打印观察值与期望值；交付附代理工具调用的范围记录；代理同样受纪律第 13 条与本件访问块约束 [N01]。

## 1 终审意见我怎么核的

终审意见的摘要与来信一致，回执通过 [C03][C04]。意见正文我全文读过 [C03]。它引的读取器代码我逐处打开核了，下面几处与它说的一致 [N01]：

- 原联合入口的必需产物清单里有两份扰动账本的文件，缺了就停 [C05]；N2 与第 1a 步排在第 11 项和汇总之前 [C06]。
- 读内的动作数检查写死了旧槽位数，它在访问记录写下之后才运行 [C07][C08]。
- 读前检查和打分都要求六个分数之和为一 [C09][C10]。
- 候选数对齐版在读前和打分两处都写死了旧的前缀长度 [C11]。
- 第 9 项高支的句子直接取 A04 原句 [C12]。

这些都是旧读取器（K14）的代码。它们说明的是：R1 规格里“走原联合路径”“只改一处 reshape”这类写法按字面执行会出什么事 [C13][N01]。

**主读数会不会被噪声产物卡住：** 按 R1-5 现在的字面，会。新读取器候选在丁段验收里，联合只打开主目录下的九件 [C14]。所以要改的是 R1 规格的文字，使它与已验收的准入次序一致；读取器候选的准入次序不用动 [N01]。主读取要多存哪些量（下面 G-7），是读取器下一段的事，我另发给读取器那条线 [N01]。

## 2 两个待定问题：对照我的封存看法

我的看法在送审之前写下，现在给出路径 [C15]。

| 问题 | 我封存时的看法 | 终审意见 | 现在的判断 | 变没变，为什么 |
|---|---|---|---|---|
| 1 有种子没过可用性门 | 通过的种子可做噪声与曲线读取，只报数值，读法不适用；没过门的那颗不再读。估计与终审一致的概率 0.65 | 相同；另指出产品闸仍按三颗核，主读取中途失败按停止条款、不算没过门 | 采纳终审的条文 | 没变。两处补充我没想到，采纳 [C16][C17] |
| 2 本颗没做噪声读取 | 默认不能读曲线，除非负责人另裁。估计一致的概率 0.5 | 相同；另区分“未封存”与“已封存但未列名”，不开空读取 | 采纳终审的条文 | 没变 [N01] |

被否掉的做法：问题 1 里“有一颗不过门就整项不读”，因为登记要报通过种子的数值 [C16]；问题 2 里“曲线只作展示所以可以独立读”，因为读取次序是负责人同意的那一条，没有跳步的话 [C18]。

这两条不需要负责人单独裁定：问题 1 的条文照登记原文，问题 2 比现条文更严。负责人批准确切字节时我会把这两句单独指给他 [N01]。

## 3 最终候选要达到的性质

终审意见里的英文句是底稿：可以为衔接上下文调整措辞，不改实质；每个新句子照把关 CL1043 的做法在句内绑到登记或代码的行 [C19]。

**合同正文**

| 编号 | 位置 | 性质 | 出处 | 判为不过的情形 |
|---|---|---|---|---|
| G-1 | T3 | 三颗路径上，只有自己主读取过了可用性门的种子才进噪声读取、再进曲线读取；报它们的数值；三颗不全过就不出第 9、10 项的读法。产品闸与封存照旧按模型核三颗，没过门的那颗也不免。主读取中途失败按停止条款，不算没过门 | 终审 B1 [C03][C16][C17] | 没过门的种子做了噪声读取；或有一颗没过门时整项都不读 |
| G-2 | T4 | 一颗的曲线读取只在它自己获准的噪声读取成功完成之后；没做噪声读取就不评分、不产生曲线访问条目，除非负责人明确准许别的次序 | 终审 B2 [C03] | 没有噪声读取记录却开了曲线读取 |
| G-3 | T1、T3 | T1 不依赖任何噪声产物。读法子集就是每颗四件；三颗各四件都封存并列名之后才开第一颗的噪声读取；清单少列一件不能开门；不开空范围。“缺一件只影响自己的比较”限于已合法取得的数据和判读层 | 终审 A3 [C03] | 清单只列三件而通过；空清单通过 |
| G-4 | K2、T2、T4 | 曲线的展示形式照登记：每颗、每个幅度的那几类量和带，三颗都过门时另报三颗算术平均的点值，否则该平均记不可用，不拿子集平均 [C20][C21]。候选数对齐版在最终评分窗里取 L 不小于 32 的窗，输入名单里的窗数是过滤前的数；并列的 U32 用原来那一行和它的带 [C22] | 终审 A4 [C03] | 逐颗展示时不给三颗平均；把输入名单的窗数写成最终支撑数 |
| G-5 | K3b、T3、T4 | 第 1a 步照 A04 原有的先后：任一幅度上的完整性停止之后，第 10 项一句都不出；写明原因的输入缺失不是停止；牵涉原账本或赢家时先请负责人处置 [C23] | 终审 A5 [C03] | 一个幅度上赢家键错绑，另一处仍出了重测句 |
| G-6 | E7 | 状态按甲到戊的顺序取第一个满足的 [C24] | 终审 A6 [C03] | 点值落在带外时甲、丙同时成立而没有规定取哪个 |
| F-1 至 F-5 | 见把关 CL1046 第 3 节 | 照那一节 | [C25] | 照那一节 |

**R1 规格**

| 编号 | 位置 | 性质 | 出处 | 判为不过的情形 |
|---|---|---|---|---|
| G-7 | R1-3、R1-5 | 主读取存下：带键的逐场景各臂收益、门的结果、折号与最终次序的身份、共用重抽的身份、比值所需的分子分母 [C26]。主联合只用签收的主产物，含 W、可解读的种子对、第 11 项、有定义的原 T、投影汇总；噪声的联合在每颗都有成文的处置之后另算。不再写“走原联合路径” | 终审 A1 [C03][C05] | 三颗主读取齐而噪声产物未到时，主联合停下 |
| G-8 | R1-1 | 读前、读内的计数与种子对连接全程用 K31 的物理名单；N1b 每抽核 31 个角；候选数对齐版的检查和打分用同一批 K2 指定的抽次。原生分数只核有限值与第一个最大值，不做和为一的检查；保留逐模态 ADE 与 minADE；旧的概率类输出仍不可用 | 终审 A2 [C03][C08][C09][C11] | 读内才发现槽位数不符而停下，那次读取作废 |
| G-9 | R1-3、R1-4 | 各阶段分别核它适用的闸回执与摘要绑定；共用的比较要求与 T1 相同次序的最终场景与动作身份 | 终审 A3 [C03] | 沿用整包检查，T1 等噪声或 T3 等曲线 |
| G-10 | R1-4、R1-5 | 第 9 项高支的句子从本合同的 K31 写法取，不从 A04 原句取；A04 其余句子不变 | 终审 A6 [C03][C12] | 输出的句子里仍是旧槽位数 |

终审“不建议改”的各项我同意，不动 [C03]。

## 4 交付与约束

- 新文件名，旧候选与回执都留着。相对 `WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1045_R2.md`，改动只落在第 3 节点到的行；给差异文件，并说明每一处对应哪个编号 [C27]。R1 规格同样出新版本 [C28]。
- 新写进去的数，登记或代码里的值与你要写的不同：停下列出，不改数字 [N01]。
- 需要访问块以外的出处：一次列全，其余照做，不用停 [N01]。
- 两个候选都过 v6；被拒的回执留着。不送审、不冻结、不连服务器、不读真值 [N01]。
- 交付一份报告，末尾附 claims 块并通过 commit_gate；交付后停步。我按差异把关后交负责人批准确切字节 [N01]。
- commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪几行。出现 MISMATCH 仍须停下 [N01]。
- 第 0 步：核本件旁边的 CLAIMS 文件末行是 RESULT: PASS，记录的摘要等于你收到的字节；第 1、3 节哪一条与文件矛盾，指出文件与行，那一条先不做 [N01]。

## 5 我读了什么

- 全文：终审意见正文；它的验收计划 [C03][C29]。
- 部分：读取器代码只读终审点到的各段；A04 与噪声登记只读本件引到的行 [N01]。
- 没读：终审的核对脚本与它的原始输出；终审自己列为“未读”的那些范围外来源，我也没有另读 [N01]。

```access
READ  | pc | T5\cl1049_dispatch_contract_r3_post_review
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
```

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\REPORT_CL1045_ORIGINAL_SOURCE_BINDINGS.md | 9184caa7b1764872d772685a3680e4acb883d573be3b35eb141a80e63b53d7c9
C02 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | T5\cl1047_dispatch_contract_r3_final_review\review_out\REVIEW_CL1047_R3.md | 185577418e822120e97970020c8534e386137a8e32255f13145a90ff22355ee3
C04 | output | T5\cl1047_dispatch_contract_r3_final_review\review_out\CLAIMS_REVIEW_CL1047_R3.txt | regex ^RESULT: PASS$ | exactly 1
C05 | line | T5\cl436_womd_reader_implementation\code\womdr\joint_main.py | 28 | contains "'eps0/actions.csv', 'eps0/windows.csv'"
C06 | line | T5\cl436_womd_reader_implementation\code\womdr\joint_main.py | 256 | contains "stage = 'n2'"
C07 | line | T5\cl436_womd_reader_implementation\code\womdr\seed_main.py | 169 | contains "W.seed_state(seed, 'access')"
C08 | line | T5\cl436_womd_reader_implementation\code\womdr\seed_main.py | 224 | contains "1 + n_occ + 14 * L + n_occ"
C09 | line | T5\cl436_womd_reader_implementation\code\womdr\preflight.py | 135 | contains "stored probabilities do not sum to one"
C10 | line | T5\cl436_womd_reader_implementation\code\womdr\scoring.py | 56 | contains "stored probabilities do not sum to one"
C11 | line | T5\cl436_womd_reader_implementation\code\womdr\noise.py | 285 | contains "(q < 448)"
C12 | line | T5\cl436_womd_reader_implementation\code\womdr\readings.py | 522 | contains "txt = F.quote(244)"
C13 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1043.md | 13 | contains "三颗主读取齐时走原联合路径"
C14 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\run1_raw.txt | 111 | contains "R8 joint input paths observed ['NDPNet/main/20261006.access'"
C15 | sha | T5\cl1048_own_view_contract_r3_final_review\OWN_VIEW_CL1048_CONTRACT_R3_TWO_QUESTIONS.md | a00ccda5544a9d275088fcd5d7d1be7baee0a297fe843e20fe9db931d0d99e45
C16 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 262 | contains "搜索读法不适用；只报通过的种子的数值"
C17 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 394 | contains "第 9、10 项的读法每条都要求三颗种子"
C18 | ruling | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md | 5 | contains "同意曲线另读一次真值"
C19 | sha | T5\cl1043_ruling_contract_r3_candidate_tags\GATE_CL1043_CONTRACT_R3_ASSEMBLY_AND_TAGS.md | b9daabcf93b82b17dd8c9ac5ca29eb11dec0b330d3bd677fc9d98cec8c89e31d
C20 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 44 | contains "另报三颗的算术平均"
C21 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 407 | contains "第 9、10 项三颗种子的算术平均"
C22 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 408 | contains "并列冻结版第 5 项对应的 U32 行及其原有区间"
C23 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 232 | contains "牵涉原输入时，先要用户裁定"
C24 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 413 | contains "按下面的顺序判"
C25 | sha | T5\cl1046_gate_contract_r3_candidate_cl1045\GATE_CL1046_CONTRACT_R3_READ_r3.md | acbc39ce2c19368ef69ef2dfefd8973f26df58fa53227447b03b1b0c6131ab60
C26 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 557 | contains "逐窗、逐动作的 ADE 标量与各臂的逐窗收益"
C27 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1045_R2.md | e914be0656e8ae70d225c8424dfc956b211d4d32b2e60fea8ec0d65b741c7d1c
C28 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1043.md | 42d864987074835096c6865ea9764568376f9ce66a061db80035045d71a8e189
C29 | sha | T5\cl1047_dispatch_contract_r3_final_review\review_out\plan.txt | 3c1f702b493bf19ba17f2eeac6814ef4484e9a29efdf51837ace1674289f5875
N01 | nocode | 统筹的把关结论、取舍、要求、范围与阅读说明
```
