# 派发 CL1047：NDPNet 与 DenseTNT 的 WOMD 分析合同 r3 —— 冻结前的跨族终审

Tier 1 - 判错的代价：带着没被发现的缺口冻结合同，之后的读取照错的条文做；恢复途径：本件只请你读文件、写一份评审意见，合同未冻结，意见可以重做 [N01]。
Action: none

写于 2026-12-12 22:15，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：GPT 一侧的评审会话，**不是**起草本合同的那个会话（起草方是交付 `REPORT_CL1045_ORIGINAL_SOURCE_BINDINGS.md` 的会话）[C03][N01]。

- 本件取代同目录未发出的 `DISPATCH_CL1047_CONTRACT_R3_FINAL_REVIEW.md`（过门被拒：正文里一个没有路径的完整摘要），只改了那一句 [N01]。
- **发出条件：** 负责人转发本件即可；本件不批准任何读取、运行或冻结 [N01]。
- **支撑的论文句：** NDPNet 与 DenseTNT 在 WOMD 评估集上的各项读数，按这份合同定义、读取和表述 [N01]。
- **检查纪律 v4** 随附 [C18]。可以用子代理或工作流；代理的结论不直接采用，进入交付的每一点由你保存的脚本重新得出并打印观察值与期望值；交付附代理工具调用的范围记录；代理同样受纪律第 13 条与本件访问块约束 [N01]。
- **我的封存看法：** 对第 3 节两个问题，我已另写一份看法，它的 SHA-256 摘要的前半段是 `a00ccda5544a9d275088fcd5d7d1be7b`（完整摘要已交负责人），路径在你的意见回来之后才给 [N02]。

## 1 评审对象

1. 合同候选 [C01]。它已通过 v6，回执在同目录 [C02]。
2. R1 读取器规格候选（合同的伴随件，条目写进读取器规格修订，不进合同正文）[C04]。

背景，按时间：r2 是已评审的底本 [C05]。r3 写进了三件事：第三颗种子 20261008 与三颗规则；噪声与计数对照按 K31 一对一绑定；投影符号扩展站点 S5、S6。负责人 2026-12-11 定了“主读数先做”的次序，12-12 同意曲线另读一次真值 [C06][C07][C08]。于是每颗种子至多三次读取：主读数、登记的 0.1 m 噪声读法子集、只作展示的曲线。此前两轮统筹评审的意见在 [C09][C10]，第三稿把关在 [C11]，标注方式的裁定在 [C12]，我对候选全文的把关在 [C13]。

## 2 请你做的事

**A. 找我漏掉的缺口。** 逐行读合同候选正文与 R1 规格，对着被引的登记原文。请只报会造成下面后果之一的问题，其余列在“不建议改”里 [N01]：

- 浪费或作废一次真值读取；
- 合同里的数、行号、读法与登记原文不一致；
- 一条检查或一条门在它该拦的情形下拦不住；
- 合同两处互相矛盾，或与 R1 规格矛盾；
- 一句话可以按两种方式执行，而两种方式给出不同的读取次数、不同的总体或不同的论文句。

每条请给：合同行号、登记或代码的文件与行、你认为会发生什么、建议的最小改法。

**B. 回答第 3 节的两个问题**，各给一句可以直接写进合同的英文条文，并说明它依据登记的哪一行。

**C. 列出你回答这些问题时缺的事实**（我没有给、而你需要的文件或数）。

## 3 两个待定问题（中性陈述，我的倾向不在本件里）

**问题 1。** 同一模型有种子没过可用性门时，通过的种子还能不能做第二次（噪声读法子集）和第三次（曲线）读取？

相关事实：
- A04 原设计每颗只读一次，噪声的量在那一次里算 [C14]。
- A04 第 262 行：任一颗不过门时，搜索读法不适用，只报通过的种子的数值 [C15]。
- A04 第 394 行：第 9、10 项的读法每条都要求三颗种子，指三颗都须通过可用性门 [C16]。
- 合同候选 T3 行现在写的是：一颗种子不过门使登记的三颗噪声读法不适用 [C17]。它没有写通过的种子的数值读不读，也没有写没过门的那颗读不读。
- 可用性门的结果要到主读取之后才知道 [N01]。

**问题 2。** 某一颗没有做噪声读取（例如它的读法子集在获准访问时没有封存列名）时，它的曲线读取能不能做？

相关事实：
- 合同候选 T4 行：曲线是每颗的第三次读取，排在同一颗的噪声读取之后；曲线不进任何读法 [C19]。
- 同一行：没有在获准访问时封存并列名的产物不评分，除非负责人另裁 [C19]。
- R1 规格 R1-4：曲线入口在本颗噪声读取之后 [C20]。

## 4 我已经知道、不用再报的五处

这五处会和你的意见一起改进同一个候选 [C13]：一条 λ 网格的数值声明落在了 α 网格上；可用性门区间两端的两条声明绑到了 W 带那一行；候选第 107 行两个含 O 的数没有说清各指什么；带标签的登记句需要一句“标签不属于句子”的说明；“用 v6 核对”的注记写在了注释里。

## 5 约束

- 只读文件。不连服务器，不读任何真值、留出、封存或确认集的路径，不运行模型代码 [N01]。
- 不改任何已有文件。你的意见写成新文件，放在访问块给出的输出目录 [N01]。
- 读取范围以访问块为准。需要范围外的文件时，把它们一次列全（文件、为什么需要），其余照做，不用停 [N01]。
- 交付：一份评审意见（中文，条文建议用英文），末尾附 claims 块并通过 commit_gate；交付后停步 [N01]。
- commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪几行。出现 MISMATCH 仍须停下 [N01]。
- 第 0 步：核本件旁边的 CLAIMS 文件末行是 RESULT: PASS，记录的摘要等于你收到的字节；再核下面各绑定文件的摘要。任一不符就停下 [N01]。

```access
READ  | pc | T5\cl1047_dispatch_contract_r3_final_review
WRITE | pc | T5\cl1047_dispatch_contract_r3_final_review\review_out\*
READ  | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3
READ  | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep
READ  | pc | T5\cl428_womd_addendum04_freeze
READ  | pc | T5\cl275_noise_controls_v0_2
READ  | pc | T5\cl337_noise_addendum03
READ  | pc | T5\cl436_womd_reader_implementation\code
READ  | pc | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing
READ  | pc | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md
READ  | pc | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md
READ  | pc | T5\cl1017_ndp08_243_and_118_reuse
READ  | pc | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md
READ  | pc | T5\cl1026_contract_r3_review
READ  | pc | T5\cl1035_contract_r3_review_draft2_three_reads
READ  | pc | T5\cl1041_gate_contract_r3_draft3
READ  | pc | T5\cl1043_ruling_contract_r3_candidate_tags
READ  | pc | T5\cl1046_gate_contract_r3_candidate_cl1045
READ  | pc | T5\cl635_skills_release_active
READ  | pc | T5\cl958_reviewer_tools_v6\r3
FORBID | pc | T5\cl250_womd_eval_ledger_forward
FORBID | pc | T5\cl149_seed2_usability_gate
```

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1045_R2.md | e914be0656e8ae70d225c8424dfc956b211d4d32b2e60fea8ec0d65b741c7d1c
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1045_R2.txt | 1efaef862729df7e46ab8c9056b543083e23357ac8ce20d015196be1e536267d
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\REPORT_CL1045_ORIGINAL_SOURCE_BINDINGS.md | 9184caa7b1764872d772685a3680e4acb883d573be3b35eb141a80e63b53d7c9
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1043.md | 42d864987074835096c6865ea9764568376f9ce66a061db80035045d71a8e189
C05 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\analysis_spec\REVIEWED_WOMD_ANALYSIS_SPEC_r2.md | 59d7f84b5e2bad46887f02740c880b3f79adbd5a4320994973c2d012e686ad10
C06 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1855_NOISE_SCOPE.md | 5 | contains "都同意，尽快安排"
C07 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md | 5 | contains "先把论文主线，结论主句给做好，再补充辅助实验"
C08 | ruling | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md | 5 | contains "同意曲线另读一次真值"
C09 | sha | T5\cl1026_contract_r3_review\REVIEW_CL1026_CONTRACT_R3_DRAFT_r2.md | d90c18844ef04a37afef9fb417e837d4dde754f5801aba77747499f9e543a618
C10 | sha | T5\cl1035_contract_r3_review_draft2_three_reads\REVIEW_CL1035_CONTRACT_R3_DRAFT2.md | 34d0c8a8786788ff7511fe619ca69d88839780bb8fc7ae20fb6d40f0cd5acb12
C11 | sha | T5\cl1041_gate_contract_r3_draft3\GATE_CL1041_CONTRACT_R3_DRAFT3_r2.md | dc35885aea096d2ae9815ac9563f16018b41c9e07faa67e95b8823b1b10684c7
C12 | sha | T5\cl1043_ruling_contract_r3_candidate_tags\GATE_CL1043_CONTRACT_R3_ASSEMBLY_AND_TAGS.md | b9daabcf93b82b17dd8c9ac5ca29eb11dec0b330d3bd677fc9d98cec8c89e31d
C13 | sha | T5\cl1046_gate_contract_r3_candidate_cl1045\GATE_CL1046_CONTRACT_R3_READ_r3.md | acbc39ce2c19368ef69ef2dfefd8973f26df58fa53227447b03b1b0c6131ab60
C14 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C15 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 262 | contains "搜索读法不适用；只报通过的种子的数值"
C16 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 394 | contains "第 9、10 项的读法每条都要求三颗种子"
C17 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1045_R2.md | 103 | contains "A seed failing the usability gate makes the registered three-seed noise readings not applicable"
C18 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C19 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1045_R2.md | 104 | contains "A product not both sealed and named at its authorized access stays unscored unless the owner separately rules"
C20 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1043.md | 12 | contains "曲线入口在本颗噪声读取之后"
N01 | nocode | 统筹的派发要求、范围、约束与中性陈述
N02 | nocode | 封存看法只给摘要，路径在评审意见回来之后才交
```
