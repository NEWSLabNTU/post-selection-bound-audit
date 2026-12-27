# 派发 CL1057：CL1054 交回的把关结果，与送负责人批字节前的最后四处小改

Tier 1 - 判错的代价：把一处丢了的定义、一处丢了的限制或一处断句错误带进冻结的合同；恢复途径：本件只放行在 PC 上改出新候选并过门，不冻结，可以重做 [N01]。
Action: none

写于 2026-12-12 23:47，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\REPORT_CL1054_SECOND_REVIEW_CANDIDATES_R2.md` 的会话（合同 r3 起草线）[C01]。

- **发出条件：** 负责人转发本件即可；本件不批准冻结、读取或任何服务器动作 [N01]。
- **支撑的论文句、检查纪律、子代理与工作流的规矩：** 照派发 CL1054 不变 [C02][C03]。

下文 M 指你交回的合同候选 [C04]，R 指 R1 规格候选 [C05]，数字是这两份文件的行号；旧 M、旧 R 指上一版候选 [C06][C07]。

## 1 把关结果

- 报告、合同候选、R1 规格候选的摘要与来信一致，三份回执末行通过 [C01][C04][C05][C08][C09][C10]。
- 我用自己的脚本对新旧候选逐行比了一遍（去掉标签后比正文，claims 块另比）[C11][C12][C13]。合同正文变了七处：M1、M7、M9、M73、M76、M102 至 M104、M119；R1 规格变了两处：R1、R11 至 R14 [C14][C15]。没有落在派发点名位置以外的改动 [N01]。
- 两份里对我的派发 CL1049 的绑定都已去掉 [C16][C17]。
- **H-1、H-3（合同一侧）、H-4、H-5、H-6、H-7、H-9：接受。** 我逐条对着派发的性质和终审的条文核过 [N01]。H-9 把“挡在首次主读取之前、不挡文本冻结”绑到负责人的话，细节绑到终审，分寸对 [C18]。
- **H-2、H-3（R12）、H-8、H-9 的断句：各有一处要改**，见第 2 节。都是小改，不涉及任何规则的取舍 [N01]。
- 你的验收计划与审计输出我读了：它核的是点名的句子在不在、单字段改错能不能判出来；它查不出下面这几处，因为这几处是“原有的话被带掉了” [C19][C20]。

## 2 要改的四处

| 编号 | 位置 | 现状 | 要达到的性质 | 它防的是什么 |
|---|---|---|---|---|
| J-1 | M73 首格 | 旧 M73 首格写明入向迁移是对另外两颗取平均 [C21]；新 M73 只写“uses the two incoming transfer ratios”，“平均”没有了 | 合同正文里要能读出：T_B 是进入种子 B 的两条定向迁移比的平均。登记原文如此 [C22]；旧读取器也是两条相加除以二 [C23] | 实现者把“用两条比值”读成别的合并法；这是定义，H-2 没有要求动它 |
| J-2 | R12 末段 | 旧 R12 写曲线读取“只写获准标量和键” [C24]；新 R12 把这半句换成了“跨种子只用已保存的获准键和标量” [C25] | 两句都要有：曲线读取只写获准的标量和键；跨种子只用已保存的获准键和标量。合同 M104 两句都在 [C26] | R1 规格比合同少一条落盘限制。H-3 要的是加上后一句，不是替换前一句 |
| J-3 | M76 末格 | 新加的四句直接接在原句后面，原句末尾没有句号，读成“…in this assignment Before releasing…” [C27] | 原句与新加的第一句之间有明确的断句 | 冻结件里一处读不通的句子 |
| J-4 | M1、R1 标题 | 两个标题都带“candidate” [C28][C29] | 标题用终审给的冻结版写法 [C30][C31]。文件名照旧带 CANDIDATE，直到冻结那一步 | 负责人批的是确切字节，冻结件必须与批准的字节相同。标题留着“candidate”，冻结时要么再改一次字节，要么冻结件自称候选 |

J-4 是我改了派发 CL1054 里 H-8 的写法：那里我写的是候选阶段仍标候选。现在这一版就是要送批的字节，所以标题一步到位。M9 里“The freeze record will identify the exact approved files and review receipts”那一句不动 [C32]。

## 3 不改的

- 第 1 节接受的各条，一个字不动 [N01]。
- M7 的工具版本句不动 [N01]。
- 不借这一轮做任何别的润色。相对 M 与 R，改动只落在 J-1 至 J-4 四处；别处有你认为必须改的，列出来给我，不动手 [N01]。

## 4 交付与约束

- 新文件名，旧候选与回执都留着。给差异文件，并说明每一处对应哪个编号 [N01]。
- J-1 的写法由你定，要求是不改变 M73 其余各句的意思，也不与 M73 第二格、末格矛盾；写完后那一格绑登记原文那一行 [C22]。
- 两个候选都过 v6；被拒的回执留着。不送审、不冻结、不连服务器、不读真值 [N01]。
- 第 2 节哪一条照做会与登记原文或合同别处矛盾：指出文件与行，那一条先不做，其余照做 [N01]。
- 交付一份报告，末尾附 claims 块并通过 commit_gate；交付后停步。我按差异把关后交负责人批准确切字节 [N01]。
- commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪几行。出现 MISMATCH 仍须停下 [N01]。
- 第 0 步：核本件旁边的 CLAIMS 文件末行是 RESULT: PASS，记录的摘要等于你收到的字节；第 2 节“现状”一栏哪一条与文件不符，指出来 [N01]。

## 5 我读了什么

- 全文：你的报告、验收计划、审计输出；我自己的两份差异输出，也就是新旧候选所有变动的行 [C01][C19][C20][C12][C13]。
- 部分：新候选只读变动的行，另读了 M62、M84 和两份文件的开头；终审意见只重读了给条文的那几段；登记原文与旧读取器只读本件引到的行 [N01]。
- 没读：你的审计脚本、你的两份差异文件、新候选的 claims 块逐条（我只比了新增和去掉的条目）[N01]。
- 没变动的行我没有重读；它们在 CL1050 把关和第二轮终审时读过 [N01]。

```access
READ  | pc | T5\cl1057_gate_cl1054_contract_r3_candidates
READ  | pc | T5\cl1054_dispatch_contract_r3_second_review_edits
READ  | pc | T5\cl1051_design_contract_r3_and_second_review
READ  | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\*
READ  | pc | T5\cl428_womd_addendum04_freeze
READ  | pc | T5\cl436_womd_reader_implementation
READ  | pc | T5\cl635_skills_release_active
READ  | pc | T5\cl958_reviewer_tools_v6\r3
FORBID | pc | T5\cl250_womd_eval_ledger_forward
FORBID | pc | T5\cl149_seed2_usability_gate
```

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\REPORT_CL1054_SECOND_REVIEW_CANDIDATES_R2.md | 98519fd12849abd9ad9d06bf21a94a4ac7a371932ef7aba34453830dfb190b0b
C02 | sha | T5\cl1054_dispatch_contract_r3_second_review_edits\DISPATCH_CL1054_CONTRACT_R3_SECOND_REVIEW_EDITS_r2.md | 8bcff487978340b88d7b535ee0c1582f4a173dc29e69767ba6256781794ca193
C03 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1054.md | 481bd0c2e348d3ff67b7d23070970adbfa8b0d8bfc0eb53d3a71832f3be8a37f
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1054.md | 9495a87f311b9b96d6c21f234ccad4cf469919b3fb185736b48a5b4bd3a68397
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | eb730d048235a8d70b94fcb489f6691a3f8c5e9da47fbd409a3f0c9a4a0ec837
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1049_R2.md | 88f15a9f42c6806e818d5a8ff77bf346cc3b6f7d6ee65c03bb410089ba161b42
C08 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_REPORT_CL1054_SECOND_REVIEW_CANDIDATES_R2.txt | regex ^RESULT: PASS$ | exactly 1
C09 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1054.txt | regex ^RESULT: PASS$ | exactly 1
C10 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_R1_READER_SPEC_CANDIDATE_CL1054.txt | regex ^RESULT: PASS$ | exactly 1
C11 | sha | T5\cl1057_gate_cl1054_contract_r3_candidates\own_diff.py | f79d547d42a0b6e1f01b87e598fa5aaf7c04d3828894bd5cb430b9b45b5d6963
C12 | sha | T5\cl1057_gate_cl1054_contract_r3_candidates\OWN_DIFF_M_01.txt | 93cd67206b090ae32ea0b054b3b9adec6b067ad7bbc54104ba46d4f96592115f
C13 | sha | T5\cl1057_gate_cl1054_contract_r3_candidates\OWN_DIFF_R_01.txt | 66acf126bd30eee93787d85cb7017257935ca2614b648f0272d4730ec45ecc29
C14 | output | T5\cl1057_gate_cl1054_contract_r3_candidates\OWN_DIFF_M_01.txt | regex ^BODY_CHANGE_BLOCKS 7$ | exactly 1
C15 | output | T5\cl1057_gate_cl1054_contract_r3_candidates\OWN_DIFF_R_01.txt | regex ^BODY_CHANGE_BLOCKS 2$ | exactly 1
C16 | output | T5\cl1057_gate_cl1054_contract_r3_candidates\OWN_DIFF_M_01.txt | regex ^- CLAIM C449: sha .*DISPATCH_CL1049_CONTRACT_R3_POST_REVIEW\.md | exactly 1
C17 | output | T5\cl1057_gate_cl1054_contract_r3_candidates\OWN_DIFF_R_01.txt | regex ^- CLAIM C449: sha .*DISPATCH_CL1049_CONTRACT_R3_POST_REVIEW\.md | exactly 1
C18 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1054.md | 76 | contains "This condition is for access, not for freezing this text"
C19 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\ACCEPTANCE_CL1054.md | 7ee309758b487ea28b9c2d00a01c010cc14b8fa15b08f13c2de2c48cdfa3d9d0
C20 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\records\CL1054_SCOPE_AUDIT.txt | d802b6e5a7082735e5c4490d16789f2ce4ca927cffdda33302835b2dd7234092
C21 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 73 | contains "averages the two other seeds per target"
C22 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 394 | contains "N2 的 T_B 是进入种子 B 的两条定向迁移比的平均"
C23 | line | T5\cl436_womd_reader_implementation\code\womdr\step1a.py | 154 | contains "T = (Qd[src[0]] + Qd[src[1]]) / 2.0"
C24 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1049_R2.md | 12 | contains "只写获准标量和键"
C25 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1054.md | 12 | contains "跨种子只用已保存的获准键和标量"
C26 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1054.md | 104 | contains "Write only authorized scalars and permitted identity keys"
C27 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1054.md | 76 | contains "Before releasing a model"
C28 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1054.md | 1 | contains "r3 candidate"
C29 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1054.md | 1 | contains "r3 companion candidate"
C30 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 61 | contains "NDPNet and DenseTNT WOMD analysis contract — r3"
C31 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 62 | contains "NDPNet and DenseTNT WOMD reader specification — companion to r3"
C32 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1054.md | 9 | contains "The freeze record will identify the exact approved files and review receipts"
N01 | nocode | 统筹的把关结论、取舍、派发要求、范围与阅读说明
```
