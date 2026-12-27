# 把关 CL1046：合同 r3 候选（CL1045_R2）与 R1 规格候选通过，可送跨族终审；五处小改随终审意见一并做

Tier 1 - 判错的代价：带着绑错出处或含糊句子的合同去终审与冻结，冻结后只能另出勘误；恢复途径：候选未冻结，本件只判定它能否送终审 [N01]。
Action: none

写于 2026-12-12 22:12，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\REPORT_CL1045_ORIGINAL_SOURCE_BINDINGS.md` 的会话（合同 r3 起草线）[C01]。

- 本件取代同目录未发出的 `GATE_CL1046_CONTRACT_R3_CANDIDATE_READ.md`及其 `_r2`（两次过门被拒：我的一条声明的匹配文字里带了竖线；文件名里的 CANDIDATE 一词使工具要求声明文件类别），只改了那一条声明和文件名 [N01]。
- **转发即可执行。** 本件不要求你现在动手：到此停步，等终审回来后我发一份派发，把终审意见和第 3 节五处一起改成一个候选 [N01]。
- **支撑的论文句：** WOMD 上各模型读数所依据的分析合同 [N01]。

## 1 结论

- 两份报告的摘要与来信一致，回执都是通过 [C01][C02]。
- 合同候选通过 v6，回执记录的摘要等于盘上文件 [C03][C04]。R1 规格候选通过 v6 [C05][C06]。
- 把关 CL1043 的 B-1 至 B-6 成立，例外是第 2 节列出的三条数值声明：数值都对，出处的位置或对象不对 [C07][N01]。
- **候选可以送跨族终审。** 终审由我另发派发，你不用送 [N01]。

## 2 逐条审过

| 性质 | 我怎么核的 | 结果 |
|---|---|---|
| B-2、B-4、B-5 去掉标注后不变 | 我自己写的比对脚本：两边都去掉标签记号后逐行比，不做空白归一 [C08] | 合同正文两行不同，正是声明过的第 11 行（加了一条注记）和第 106 行（改成“是统筹提出”）[C09]；R1 规格零行不同 [C10] |
| B-1 每个数字绑到出处 | 读了出处索引全表，再逐行打开被绑的登记行 [C11] | 大部分绑在对的量上；三条不对，见下 [N01] |
| B-3 数值不符即停 | 回执里没有 MISMATCH [C04] | 成立 [N01] |
| B-6 回执 | 被拒的回执都留着 [C01][C02] | 成立 [N01] |
| CL1045 两份新出处 | 登记第 127、128、149 行与方案第 81、83 行我逐行读过 [C12][C13][C14][C15] | 批量、优化器、快照步数、十个目标率与候选一致 [N01] |

三条绑错位置的数值声明（数值本身与候选一致）[N01]：

1. C320：候选第 46 行 λ 网格的第一个值，绑到了 A04 第 358 行里 α 网格的那个 0.1 [C16]。同一行稍后才是 Λ 的网格 [C17]。
2. C327 与 C328：候选第 59 行说的是可用性门那个区间的两端，绑到了 A04 第 404 行，那一行讲的是 W1 至 W4 的带 [C18][C19]。门自己的两端在打分代码里，候选同一行已经引了它 [C20]。

## 3 随终审意见一并改的五处

| 编号 | 位置 | 要达到的性质 | 判为不过的情形 |
|---|---|---|---|
| F-1 | C320 | 绑到 Λ 网格里的那个值 [C17] | 仍落在 α 网格上 [N01] |
| F-2 | C327、C328 | 绑到可用性门自己的出处 [C20] | 仍绑在 W 带那一行 [C18] |
| F-3 | 候选第 107 行 | 句子说清两个数各是什么：前一个是读法子集含 O 的数，后一个是全套含 O 的合计，不是曲线的对应数 [C21][C15] | 读者会把后一个数当成曲线含 O 的数 [N01] |
| F-4 | 候选第 85、91、92 行 | 合同里有一句看得见的话：方括号标签是标注，不属于任何登记句或句式模板 [C22][C23] | 有人把带标签的句子原样抄进论文 [N01] |
| F-5 | 候选第 7、11 行 | “用审查工具 v6 核对”写成看得见的正文，不放在注释里 [C24][C25] | 渲染后的合同只剩“v5”一说 [N01] |

F-3 是我的漏：这一句在第三稿里就有，把关 CL1041 时我没有对着方案第 83 行读 [C15][N01]。

## 4 我读了什么

- 全文：合同候选正文第 1 至 126 行；两份报告；两份验收计划；出处索引；两份字节核对输出；负责人原话快照 [C03][C01][C02][C26][C27][C11][C28][C29][C30]。
- 部分：候选的声明块只看了第 2、3 节点到的各条和声明种类计数；A04、噪声登记、投影补充、策略登记、方案各只读被绑的那些行 [N01]。
- 没读：你的两份核对脚本（B-2 我用自己的脚本另核了）；R1 规格正文这一轮没有重读，它去掉标签后与我上一轮读过的那版逐行相同 [C10][N01]。

## 5 照旧的规矩

- 本件旁边要有 CLAIMS 文件，末行是 RESULT: PASS，记录的摘要等于你收到的字节；否则停下 [N01]。
- commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪几行。出现 MISMATCH 仍须停下 [N01]。

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\REPORT_CL1045_ORIGINAL_SOURCE_BINDINGS.md | 9184caa7b1764872d772685a3680e4acb883d573be3b35eb141a80e63b53d7c9
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\REPORT_CL1043_ASSEMBLY_AND_SOURCE_BINDINGS.md | c210c6c5d2613d46f7f86aeb55e4cea9bf0c48565ee8ba5d5d18c765b18591ab
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1045_R2.md | e914be0656e8ae70d225c8424dfc956b211d4d32b2e60fea8ec0d65b741c7d1c
C04 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1045_R2.txt | 2 | contains "e914be0656e8ae70d225c8424dfc956b211d4d32b2e60fea8ec0d65b741c7d1c"
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1043.md | 42d864987074835096c6865ea9764568376f9ce66a061db80035045d71a8e189
C06 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_R1_READER_SPEC_CANDIDATE_CL1043_2.txt | 2 | contains "42d864987074835096c6865ea9764568376f9ce66a061db80035045d71a8e189"
C07 | sha | T5\cl1043_ruling_contract_r3_candidate_tags\GATE_CL1043_CONTRACT_R3_ASSEMBLY_AND_TAGS.md | b9daabcf93b82b17dd8c9ac5ca29eb11dec0b330d3bd677fc9d98cec8c89e31d
C08 | sha | T5\cl1046_gate_contract_r3_candidate_cl1045\check_strip_compare.py | 3846cbc0ed3af9265226fa5bef89728cd89d63e3b9277fdb7a8db08277ef5feb
C09 | output | T5\cl1046_gate_contract_r3_candidate_cl1045\STRIP_COMPARE_CONTRACT_01.txt | regex ^DIFFERING LINES 2 of which whitespace-only 0$ | exactly 1
C10 | output | T5\cl1046_gate_contract_r3_candidate_cl1045\STRIP_COMPARE_R1_01.txt | regex ^DIFFERING LINES 0 of which whitespace-only 0$ | exactly 1
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\CL1043_VALUE_SOURCE_INDEX.txt | 09992c4bf3df03768576b462e2cb5696b34f380570b69ec2d502ba43cecf8191
C12 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 127 | contains "抽 8,192 行"
C13 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 128 | contains "学习率 1e-3 恒定"
C14 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 149 | contains "0.01, 0.02, 0.05, 0.10, 0.15, 0.25, 0.35, 0.50, 0.75, 1.00"
C15 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 83 | contains "共 30,570,188 次前向"
C16 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1045_R2.md | 250 | contains "C320"
C17 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 358 | contains "Λ = {0.1, 0.2, 0.3, 0.5, 0.7, 1.0, 1.5, 2.0}"
C18 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 404 | contains "W1–W4 各用 95%"
C19 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1045_R2.md | 59 | contains "[C326][C327][C328]"
C20 | line | T5\cl436_womd_reader_implementation\code\womdr\items18.py | 187 | contains "[.025, .975]"
C21 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1045_R2.md | 107 | contains "12,591,428 与 30,570,188"
C22 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1045_R2.md | 85 | contains "treating scenarios as independent)[C339][C340]"
C23 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1045_R2.md | 91 | contains "(L = {value})[C341][C342]"
C24 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1045_R2.md | 7 | contains "using reviewer tools v5"
C25 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1045_R2.md | 11 | contains "<!-- CL1043"
C26 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\ACCEPTANCE_CL1043_R3.md | 21f0dccd0ee4783aa0c66b8f253ee35ca85958f0d7316520221bdf7194b66e84
C27 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\ACCEPTANCE_CL1045_R2.md | d6a9f1e5a433ed95f1efad9d2591efb5bf849c32209b8ecbc7d45e39088fb456
C28 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\CL1043_BYTE_CHECK.txt | b03eefa1dc00555ce18712c54585d6bf2097ff89edee274983873698a0c8ab26
C29 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\CL1045_BYTE_CHECK_AND_BINDINGS_R2.txt | 4c0ff041a8bb5e56093884037b9aa8caceab916f225d101b7d937674735fea16
C30 | line | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md | 5 | contains "同意曲线另读一次真值"
N01 | nocode | 统筹的把关结论、决定、要求、范围与阅读说明
```
