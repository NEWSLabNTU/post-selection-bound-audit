# 把关 CL1050：合同 r3 终审后的两份新稿，按差异核对

Tier 1 - 判错的代价：把一处与登记不符的改动交给负责人批字节；恢复途径：本件只给出把关结论，不冻结、不放行，负责人批字节之前还能改 [N01]。
Action: none

写于 2026-12-12 22:58，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：负责人；并抄交付 `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\REPORT_CL1049_POST_REVIEW_CANDIDATES_R3.md` 的会话（合同 r3 起草线）[C01]。

- **支撑的论文句：** NDPNet 与 DenseTNT 在 WOMD 评估集上的各项读数，按这份合同定义、读取和表述 [N01]。
- **结论：** 两份新稿通过。派发 CL1049 的十条性质和五处小改都已落到文字里，改动没有超出点到的行 [C02][N01]。可以交负责人批准确切字节 [N01]。
- 起草线到此停步，等负责人的话；本件不是冻结的批准 [N01]。

## 1 逐项核对

| 项 | 证据 | 结果 |
|---|---|---|
| 三份交付的摘要 | 与来信一致 [C01][C03][C04] | 一致 [N01] |
| 三份回执 | 末行通过，记录的摘要等于盘上文件 [C05][C06][C07] | 通过 [N01] |
| 合同改动范围 | 我的脚本去掉标签后逐行比对新旧正文，共十一行不同，正是报告列出的那些行 [C08][C09] | 没有超范围 [N01] |
| R1 规格改动范围 | 同一脚本，四行不同，与报告一致 [C10][C11] | 没有超范围 [N01] |
| 不同的各行 | 我逐行全文读了新旧两侧 [C08][C10] | 见第 2 节 [N01] |
| 声明块的变化 | 合同里原有绑定只改了三条，正是 F-1、F-2 要改的；其余是新增 [C12][C13] | 符合 [N01] |
| 起草线自己的文本审计 | 每条性质都有一个通过例和一个删掉该句就不过的例 [C14] | 读过输出；脚本没读 [N01] |

## 2 十条性质与五处小改

| 编号 | 落在哪 | 我读到的 | 结果 |
|---|---|---|---|
| G-1 | 合同 T3 | 只有自己主读取过了可用性门的种子进噪声读取；主读取中断按停止条款；三颗的产品闸回执照旧要，含没过门的那颗；三颗不全过不出第 9、10 项的判读，通过者的数值照报 [C15][C16] | 成立 [N01] |
| G-2 | 合同 T4 | 本颗获准的噪声读取成功之后才开曲线；没做噪声读取就不评分、不产生曲线访问条目，负责人明确准许别的次序除外 [C17] | 成立 [N01] |
| G-3 | 合同 T1、T3、T4 | T1 没有噪声产物前提，含主联合；每颗四件逐件列名封存；少列一件或空范围不能开门 [C18][C16] | 成立 [N01] |
| G-4 | 合同 K2、T2 | 曲线展示照登记，三颗都过门才报三颗平均的点值，否则记不可用；候选数对齐版取最终评分窗，输入名单的窗数注明是过滤前的数 [C19][C20] | 成立 [N01] |
| G-5 | 合同 K3b、T4 | 写明原因的输入缺失不是停止；任一幅度的完整性停止之后第 10 项一句不出；牵涉原账本或赢家先请负责人处置 [C21] | 成立 [N01] |
| G-6 | 合同 E7 | 按甲到戊取第一个满足的状态 [C22] | 成立 [N01] |
| G-7 | R1-3、R1-5 | 主读取多存逐场景各臂收益等量；主联合只用主产物、不依赖噪声 [C23][C24] | 成立 [N01] |
| G-8 | R1-1 | 全程用 K31 名单；原生分数不检和为一 [C25] | 成立 [N01] |
| G-9、G-10 | R1-4 | 各阶段核自己的回执；高支句子用合同的 K31 句式 [C26] | 成立 [N01] |
| F-1、F-2 | 合同声明块 | 三条绑定换到了正确的出处 [C12][C13] | 成立 [N01] |
| F-3、F-4、F-5 | 合同正文 | 含 O 的两个数各指什么写清了；标签不属于句子有一句可见说明；v6 的注记改成可见正文 [C08] | 成立 [N01] |

## 3 我看到但不要求改的

- 合同 K3b 原来有一句“意外的缺失、重复、身份不符就停下受影响的比较”，现在改为引用 A04 第 1a 步的先后；A04 那一行有同样的内容，并已绑定 [C27]。实质没少 [N01]。
- R1-4 里原来的“曲线不进读法”一句没了；合同 T4 仍保留这句，以合同为准 [C17][N01]。
- 合同一处中文行以英文句点结尾，只是排版 [N01]。

这三处我判断不值得再来一轮；负责人若要改，一并说 [N01]。

## 4 请负责人单独看的两句

- 合同 T3 第一句：只有自己主读取过了可用性门的种子，才进这一次单独放行、单独记账的噪声读取 [C15]。
- 合同 T4 第三句：本颗没做噪声读取，它的曲线不评分、不产生访问条目，除非负责人明确准许别的次序 [C17]。

这两句与终审意见、与我送审前封存的看法一致 [C28][C29]。

## 5 没做与没读

- 改动之后没有再送一轮跨族终审。理由：改动是把终审自己给出的条文落进去，我按差异逐行读过 [N01]。风险：我读漏一处措辞偏差；负责人若要再审一轮，我写派发 [N01]。
- 技能规则要求冻结前有一页设计页（每个结果区间对应论文能写的句子）。合同 r3 没有另写这一页 [N01]。
- 没读：起草线的审计脚本；新稿声明块里没有变化的那些条；没有变化的正文行这一轮没有重读，它们去掉标签后与我上一轮整篇读过的版本逐行相同 [C08][C10][N01]。

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\REPORT_CL1049_POST_REVIEW_CANDIDATES_R3.md | d6437f9082d847cf4047ca2902c31b49d1e78681c63fc6511de3c812c4bceb95
C02 | sha | T5\cl1049_dispatch_contract_r3_post_review\DISPATCH_CL1049_CONTRACT_R3_POST_REVIEW.md | f266c3e3fc3053ed51f919e490e4b7442622f6172c71773fbf0cb1174c456a88
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | eb730d048235a8d70b94fcb489f6691a3f8c5e9da47fbd409a3f0c9a4a0ec837
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1049_R2.md | 88f15a9f42c6806e818d5a8ff77bf346cc3b6f7d6ee65c03bb410089ba161b42
C05 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.txt | regex ^RESULT: PASS$ | exactly 1
C06 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_R1_READER_SPEC_CANDIDATE_CL1049_R2.txt | regex ^RESULT: PASS$ | exactly 1
C07 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_REPORT_CL1049_POST_REVIEW_CANDIDATES_R3.txt | regex ^RESULT: PASS$ | exactly 1
C08 | sha | T5\cl1050_gate_contract_r3_post_review_cl1049\STRIP_COMPARE_CONTRACT_02.txt | cc1dd4817dc57bbda444e742927a049fcfff2ef785905fe656db58396c618557
C09 | output | T5\cl1050_gate_contract_r3_post_review_cl1049\STRIP_COMPARE_CONTRACT_02.txt | regex ^DIFFERING LINES 11 of which whitespace-only 0$ | exactly 1
C10 | sha | T5\cl1050_gate_contract_r3_post_review_cl1049\STRIP_COMPARE_R1_02.txt | 250e4acd6799a9919c8f5a87516e67fa8e2c5579eb7682d0dbf478273a588864
C11 | output | T5\cl1050_gate_contract_r3_post_review_cl1049\STRIP_COMPARE_R1_02.txt | regex ^DIFFERING LINES 4 of which whitespace-only 0$ | exactly 1
C12 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\records\CL1049_TEXT_AUDIT.txt | regex ^original bindings changed \['C320', 'C327', 'C328'\] expected \['C320', 'C327', 'C328'\]$ | exactly 1
C13 | sha | T5\cl1046_gate_contract_r3_candidate_cl1045\GATE_CL1046_CONTRACT_R3_READ_r3.md | acbc39ce2c19368ef69ef2dfefd8973f26df58fa53227447b03b1b0c6131ab60
C14 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\records\CL1049_TEXT_AUDIT.txt | regex ^CL1049_TEXT_SCOPE_PASS$ | exactly 1
C15 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 103 | contains "Only a seed that passed its own completed main-read usability gate proceeds"
C16 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 103 | contains "A missing inventory entry or an empty scope cannot authorize access"
C17 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 104 | contains "leave its curves unscored and create no curve-access entry"
C18 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 101 | contains "it has no noise-product prerequisite, including for the main joint analysis"
C19 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 102 | contains "never average a subset"
C20 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 71 | contains "1,121 is the input count before final filtering"
C21 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 73 | contains "An integrity stop at either amplitude suppresses every item 10 sentence"
C22 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 61 | contains "take the first matching state in A–E order"
C23 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1049_R2.md | 11 | contains "另存带键的各视图逐场景臂收益"
C24 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1049_R2.md | 13 | contains "不依赖噪声"
C25 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1049_R2.md | 9 | contains "不检和为一"
C26 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1049_R2.md | 12 | contains "第 9 项高支用合同 K31 句式"
C27 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 226 | contains "任何意外缺失的记录或动作、重复、身份不符都是完整性停止"
C28 | sha | T5\cl1047_dispatch_contract_r3_final_review\review_out\REVIEW_CL1047_R3.md | 185577418e822120e97970020c8534e386137a8e32255f13145a90ff22355ee3
C29 | sha | T5\cl1048_own_view_contract_r3_final_review\OWN_VIEW_CL1048_CONTRACT_R3_TWO_QUESTIONS.md | a00ccda5544a9d275088fcd5d7d1be7baee0a297fe843e20fe9db931d0d99e45
N01 | nocode | 统筹的把关结论、取舍、范围与阅读说明
```
