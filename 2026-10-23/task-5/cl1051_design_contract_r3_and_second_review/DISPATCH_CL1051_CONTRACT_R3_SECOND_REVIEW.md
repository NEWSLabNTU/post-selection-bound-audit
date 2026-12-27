# 派发 CL1051：合同 r3 终审后改出的两份新稿与设计页 —— 第二轮跨族终审

Tier 1 - 判错的代价：带着没被发现的缺口冻结合同，之后的读取照错的条文做；恢复途径：本件只请你读文件、写一份评审意见，合同未冻结，意见可以重做 [N01]。
Action: none

写于 2026-12-12 23:06，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl1047_dispatch_contract_r3_final_review\review_out\REVIEW_CL1047_R3.md` 的会话（第一轮终审的评审方，不是起草线）[C01]。

- **发出条件：** 负责人转发本件即可 [C02]；本件不批准任何读取、运行或冻结 [N01]。
- **支撑的论文句：** NDPNet 与 DenseTNT 在 WOMD 评估集上的各项读数，按这份合同定义、读取和表述 [N01]。
- **检查纪律 v4** 随附 [C03]。可以用子代理或工作流；代理的结论不直接采用，进入交付的每一点由你保存的脚本重新得出并打印观察值与期望值；交付附代理工具调用的范围记录；代理同样受纪律第 13 条与本件访问块约束 [N01]。
- **我的封存看法：** 对第 2 节的三件事，我已另写一份看法，它的 SHA-256 摘要的前半段是 `49bf199df6ed6c3147d8d3d54eb18c0a`（完整摘要已交负责人），路径在你的意见回来之后才给 [N02]。

## 1 评审对象

1. 合同新稿 [C04]，R1 规格新稿 [C05]。起草线照我的派发改出 [C06]，交付报告与差异文件在同目录 [C07][C08][C09]。
2. 我按差异做的把关 [C10]。我用自己的脚本去掉标签逐行比对：合同十一行不同，R1 规格四行不同，其余正文与你第一轮读的版本逐行相同 [C11][C12][C13][C14]。
3. 设计页，负责人要求在冻结前补上 [C15][C02]。

你的第一轮意见我逐条对源核过，六类缺口全部采纳；两个待定问题的答案与我送审前封存的看法一致，那份看法的路径现在给你 [C01][C16]。

## 2 请你做的事

**A. 改动的行。** 对着你第一轮给的条文和登记原文，读不同的那十五行，以及它们与没改的行之间的关系。只报会造成下面后果之一的问题，其余列在“不建议改”里 [N01]：

- 浪费或作废一次真值读取；
- 与登记原文不一致；
- 一条检查或一条门在它该拦的情形下拦不住；
- 两处互相矛盾，或合同与 R1 规格矛盾；
- 一句话可以按两种方式执行，而两种方式给出不同的读取次数、不同的总体或不同的论文句。

另请就下面四处各给一个判断（改或不改，改的话给最小改法）[N01]：

- 合同 K3b 原有一句“意外的缺失、重复、身份不符就停下受影响的比较”，新稿改为引用 A04 第 1a 步的先后 [C17][C18]。
- R1-4 原有“曲线不进读法”一句，新稿没有了；合同 T4 仍有 [C19]。
- 合同新稿有三行把我的派发 CL1049 作为条文的出处来绑定 [C20][C21]。派发不是登记，也不是负责人的话。冻结件里这样绑合不合适；不合适的话该绑到哪里。这一处是我把关 CL1050 时没有指出的 [C10]。
- 合同标题与第 9 行的写法（标题里的任务编号、“文件评审已完成”一句）在冻结件里要不要改 [C22]。

**B. 设计页。** 请找 [N01]：

- 漏掉的结果区间，或两种结果落到同一句论文句的地方；
- 我没列出的“管线接错也能通过”的情形，以及现有文字里挡不住它的地方；
- 第 6 节里与登记原句不符的转述。

**C. 正对照。** 合同写明没有为这两个新模型的 N6 和 S 读取器实测的植入信号证据 [C23]。这件事该挡在哪一步之前：合同冻结、第一次主读取的放行，还是都不用挡。请给理由和最小的补法 [N01]。

**D. 结论。** 请明确给出其一：可以照现在的字节冻结；改完列出的几行后可以冻结（逐行给出改法）；还不能冻结 [N01]。并列出你缺的事实 [N01]。

## 3 约束

- 只读文件。不连服务器，不读任何真值、留出、封存或确认集的路径，不运行模型代码 [N01]。
- 不改任何已有文件。你的意见写成新文件，放在访问块给出的输出目录 [N01]。
- 读取范围以访问块为准。需要范围外的文件时，把它们一次列全（文件、为什么需要），其余照做，不用停 [N01]。
- 交付：一份评审意见（中文，条文建议用英文），末尾附 claims 块并通过 commit_gate；交付后停步 [N01]。
- commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪几行。出现 MISMATCH 仍须停下 [N01]。
- 第 0 步：核本件旁边的 CLAIMS 文件末行是 RESULT: PASS，记录的摘要等于你收到的字节；再核下面各绑定文件的摘要。任一不符就停下 [N01]。

```access
READ  | pc | T5\cl1051_design_contract_r3_and_second_review
WRITE | pc | T5\cl1051_design_contract_r3_and_second_review\review_out\*
READ  | pc | T5\cl1050_gate_contract_r3_post_review_cl1049
READ  | pc | T5\cl1049_dispatch_contract_r3_post_review
READ  | pc | T5\cl1048_own_view_contract_r3_final_review
READ  | pc | T5\cl1047_dispatch_contract_r3_final_review
READ  | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3
READ  | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep
READ  | pc | T5\cl428_womd_addendum04_freeze
READ  | pc | T5\cl275_noise_controls_v0_2
READ  | pc | T5\cl337_noise_addendum03
READ  | pc | T5\cl436_womd_reader_implementation\code
READ  | pc | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\run1_raw.txt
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
C01 | sha | T5\cl1047_dispatch_contract_r3_final_review\review_out\REVIEW_CL1047_R3.md | 185577418e822120e97970020c8534e386137a8e32255f13145a90ff22355ee3
C02 | ruling | T5\cl1051_design_contract_r3_and_second_review\USER_INSTRUCTION_20261212_2300_DESIGN_THEN_SECOND_REVIEW.md | 5 | contains "先补设计页，然后再送刚才那个codex会话做一次跨族终审"
C03 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | eb730d048235a8d70b94fcb489f6691a3f8c5e9da47fbd409a3f0c9a4a0ec837
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1049_R2.md | 88f15a9f42c6806e818d5a8ff77bf346cc3b6f7d6ee65c03bb410089ba161b42
C06 | sha | T5\cl1049_dispatch_contract_r3_post_review\DISPATCH_CL1049_CONTRACT_R3_POST_REVIEW.md | f266c3e3fc3053ed51f919e490e4b7442622f6172c71773fbf0cb1174c456a88
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\REPORT_CL1049_POST_REVIEW_CANDIDATES_R3.md | d6437f9082d847cf4047ca2902c31b49d1e78681c63fc6511de3c812c4bceb95
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DIFF_CL1049_C_R3.diff | d06f86379560cd42e5e862e55713ccea0253c554536f951a1ba42f8c337de0ac
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DIFF_CL1049_R_R2.diff | 6ace31429754e13bb5b56005007cc1c6840b58c729aae0d522ed374c241275f3
C10 | sha | T5\cl1050_gate_contract_r3_post_review_cl1049\GATE_CL1050_CONTRACT_R3_FINAL_READ.md | b73cd921c28637e0207fc07ae01e3e1f7a3ddc8796d6cea92c437cc9ac6c2d0c
C11 | sha | T5\cl1050_gate_contract_r3_post_review_cl1049\STRIP_COMPARE_CONTRACT_02.txt | cc1dd4817dc57bbda444e742927a049fcfff2ef785905fe656db58396c618557
C12 | output | T5\cl1050_gate_contract_r3_post_review_cl1049\STRIP_COMPARE_CONTRACT_02.txt | regex ^DIFFERING LINES 11 of which whitespace-only 0$ | exactly 1
C13 | sha | T5\cl1050_gate_contract_r3_post_review_cl1049\STRIP_COMPARE_R1_02.txt | 250e4acd6799a9919c8f5a87516e67fa8e2c5579eb7682d0dbf478273a588864
C14 | output | T5\cl1050_gate_contract_r3_post_review_cl1049\STRIP_COMPARE_R1_02.txt | regex ^DIFFERING LINES 4 of which whitespace-only 0$ | exactly 1
C15 | sha | T5\cl1051_design_contract_r3_and_second_review\DESIGN_NDPNET_DENSETNT_WOMD_R3_20261212.md | e1e68cab5a5a922893ad5f24f17463e1ce700a2a463f7c2d7043e592c7d7550c
C16 | sha | T5\cl1048_own_view_contract_r3_final_review\OWN_VIEW_CL1048_CONTRACT_R3_TWO_QUESTIONS.md | a00ccda5544a9d275088fcd5d7d1be7baee0a297fe843e20fe9db931d0d99e45
C17 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 73 | contains "for inputs in place apply the A04 Step 1a precedence"
C18 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 226 | contains "任何意外缺失的记录或动作、重复、身份不符都是完整性停止"
C19 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 104 | contains "Curves enter no reading rule"
C20 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 103 | contains "usability gate proceeds to this separately released and logged read"
C21 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 104 | contains "authorizes a different sequence"
C22 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 9 | contains "Document review is complete"
C23 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 76 | contains "Existing template cannot certify these new-model N6/S readers"
N01 | nocode | 统筹的派发要求、范围、约束与问题陈述
N02 | nocode | 封存看法只给摘要前半段，路径在评审意见回来之后才交
```
