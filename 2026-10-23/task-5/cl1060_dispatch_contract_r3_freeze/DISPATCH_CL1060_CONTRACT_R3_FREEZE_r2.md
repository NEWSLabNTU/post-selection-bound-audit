# 派发 CL1060：冻结 NDPNet 与 DenseTNT 的 WOMD 分析合同 r3 与配套读取器规格

Tier 3 - 判错的代价：冻结件的字节与负责人批准的不同，或公开的时间戳盖在错的字节上；恢复途径：本地冻结件可以重做，已推送的提交不撤回，只能再推一条更正 [N01]。
Action: freeze

写于 2026-12-13 00:17，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
本件替代同目录下未加 r2 后缀的那一稿：那一稿被门拒绝一次（第 13 行一句没有标签），没有发出，留作记录 [N01]。
收件：交付 `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\REPORT_CL1057_LAST_FOUR_EDITS.md` 的会话（合同 r3 起草线）[C01]。

## 0 发出条件与两段

- **A 段（本地冻结）：** 负责人 2026-12-13 00:10 批准现有字节 [C02]。他答的那一条里列的就是下面两份文件和两个摘要 [C03]。A 段据此可做 [N01]。
- **B 段（推送到时间戳仓库，再做身份核对）：** 负责人那句话没有提到推送 [C03]。所以 B 段只在一个条件下做：负责人把本件转发给你的那条消息里，写有“同意推送”这四个字 [N01]。没有这四个字，做完 A 段就交付并停步，不问、不等 [N01]。
- 推送之后不撤回，这是本件里唯一不能重来的一步 [N01]。
- 本件不批准任何预测、拟合、真值读取或服务器动作；合同自己也这样写 [C04]。

**它支撑的论文句：** 前面模型上的读法，换到 NDPNet 与 DenseTNT 两个架构上是否还是同样的读法；合同把读法在读真值之前定死 [N01]。

## 1 批准的字节

| 文件 | 位置 | 摘要 |
|---|---|---|
| 合同 | `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md` | 见 C05 [C05] |
| 读取器规格 | `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1057.md` | 见 C06 [C06] |

冻结件与这两份逐字节相同，一个字节都不改，标题、Kind 行、claims 块都照原样 [N01]。上一轮把标题改成冻结版写法，就是为了这一步不再动字节 [C07]。

## 2 要做的事

名字和位置我定了，免得再来回一次；脚本怎么写由你定 [N01]。

**A 段**

1. 第 0 步：核本件旁边的 CLAIMS 文件末行是 RESULT: PASS，记录的摘要等于你收到的字节；本件哪一句与文件或你看到的状态不符，指出来，那一步先不做 [N01]。
2. 用你自己存下来的脚本算两份候选的摘要，与 C05、C06 比；不符就停 [C05][C06]。
3. 在新目录 `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\` 下复制出两份冻结件：`WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md` 与 `R1_READER_SPEC_R3_FROZEN.md` [N01]。这个目录里只放这两份 [N01]。
4. 写冻结记录 `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\FREEZE_RECORD_CL1060_CONTRACT_R3.md` 并过 v6 门 [N01]。合同第 9 行说冻结记录要指明批准的确切文件与审查回执 [C08]。它至少绑：两份冻结件、两份候选、两份候选的通过回执、终审意见、负责人的原话记录第 5 行、本件、WALK、EVIDENCE [C09][C10][C11][C03][C12][C13]。

**B 段（有“同意推送”才做）**

5. 读时间戳仓库本地副本 `T5\cl141_timestamp_repo\repo` 的状态：工作区干净，本地 HEAD 等于远端 main [N01]。不是这样就停，报原样 [N01]。
6. 暂存脚本先在你自己目录下的一份临时克隆上完整跑一遍，到提交为止，不推送 [N01]。
7. 在真实副本上暂存到 `push_cl1060_2026-12-13_ndpnet_densetnt_womd_contract_r3\`：两份冻结件、两份候选的通过回执、冻结记录和它的回执、一份 README、一份摘要清单 [N01]。负责人的原话记录、终审意见、设计页不进推送目录 [N01]。
8. 提交，推送到远端 main [N01]。
9. 用关闭换行转换的设置新克隆一份，逐项核清单，并把克隆里的清单与本地的逐字节比 [N01]。上一次冻结时系统设置把换行改掉、清单读不出来，做法见那一次的推送报告 [C14]。
10. 写推送报告 `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\REPORT_CL1060_CONTRACT_R3_PUSH.md` 并过门 [N01]。
11. 对两份冻结件各跑一次 v6 的冻结件入口；回执目录用 `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\records\p7_cl1060\`，它在冻结目录之外 [C15][C16]。两个起始行都是第 1 行，因为两份文件整份相同 [N01]。

## 3 要守住的性质

每条给出它防的是什么，以及什么情形下你的核对必须判不过 [N01]。验收计划由你写：每条性质一行，写明核对脚本、期望值的来历、一个必过例和一个只改一个字段的必败例；计划的摘要在第一次运行之前记下 [N01]。

| 编号 | 性质 | 防的是什么 | 必须判不过的情形 |
|---|---|---|---|
| F-1 | 两份冻结件的摘要分别等于 C05、C06 [C05][C06] | 冻结的不是批准的字节 | 复制件改动一个字节 |
| F-2 | 两份候选和它们的回执在整个过程前后摘要不变；不覆盖任何已有文件 [N01] | 把批准的原件弄坏 | 目标位置已有字节不同的同名文件 |
| F-3 | 冻结记录里每个摘要都由门核过，负责人的话用 ruling 声明绑原话记录第 5 行 [C03] | 冻结记录指错文件，或把别人的话写成负责人的话 | 记录里写错一个摘要 |
| F-4 | 提交只含新推送目录下的文件；每份暂存的冻结件在提交之前再对着 C05、C06 核一次 [N01] | 把错的字节或别的路径推上去 | 暂存区里多出推送目录以外的一个路径 |
| F-5 | 新克隆逐项核对全部通过，清单与本地逐字节相同 [N01] | 远端的内容与本地不同而不自知 | 克隆里一个文件的摘要与清单不符 |
| F-6 | 两份冻结件各有一份通过的身份回执，写在冻结目录之外 [C15] | 冻结件的身份没有由审查工具核过 | 候选摘要给错一位 |
| F-7 | 不强推，不改写历史，不把别人的提交合并进来 [N01] | 动了仓库里别的会话的记录 | 远端领先时仍然推送 |

## 4 授权与边界

- 工程问题在上面各条性质之内自己解决，事后写进报告：脚本怎么写、临时克隆放哪里、网络断了重试同一条推送，都算 [N01]。
- 你自己的脚本在写入任何东西之前因定位或语法出错：换文件名继续，两次运行都报 [N01]。
- 停下来报告的情形：第 2 步摘要不符；B 段第 5 步状态不对；推送被拒；凭据不可用；任何一条性质的核对判不过 [N01]。推送失败时不换仓库、不换分支 [N01]。
- commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪几行。出现 MISMATCH 仍须停下 [N01]。
- 子代理与工作流可以用；代理的结论不直接采用，进入交付的每一点由存下来的脚本重算，交付里附代理工具调用的范围记录 [N01]。
- 检查纪律照现行版 [C17]。
- 不连服务器，不读真值，不动合同或规格的任何字节 [N01]。

## 5 交付

- 一份报告 `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\REPORT_CL1060_CONTRACT_R3_FREEZE.md`，末尾附 claims 块并过门：做了哪一段；两份冻结件的路径与摘要；冻结记录；做了 B 段的话，提交号、提交时刻、推送报告、两份身份回执；验收计划与各条的结果；前提清单 [N01]。
- 只做了 A 段时，报告写明没有推送、没有跑冻结件入口，并给出你的脚本打印的“冻结件与候选摘要相等”的输出 [N01]。
- 交付后停步 [N01]。

## 6 我读了什么

- 全文：你的交回报告 CL1057；我自己的两份逐行差异输出；终审意见；负责人的原话记录；审查工具 v6 的说明；上一次登记冻结的推送报告和它的暂存脚本 [C01][C11][C03][C14][N01]。
- 按行：两份候选的开头九行、带“candidate”或“freeze”字样的各行、设计页与请求件引到的各行 [N01]。
- 这一步的走查与证据清单见 WALK 与 EVIDENCE [C12][C13]。
- 没读：审查工具冻结件入口的全部代码（只读了它的参数检查与比对几行）；时间戳仓库里以往各次推送的内容 [N01]。
- 我 00:13 读过一次仓库状态：工作区干净。这不替代你的第 5 步 [N01]。

```access
READ  | pc | T5\cl1060_dispatch_contract_r3_freeze
READ  | pc | T5\cl1059_gate_cl1057_contract_r3_final_candidates
READ  | pc | T5\cl1051_design_contract_r3_and_second_review
READ  | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
READ  | pc | T5\cl992_wayformer_womd_training_package
READ  | pc | T5\cl635_skills_release_active
READ  | pc | T5\cl958_reviewer_tools_v6\r3
READ  | pc | T5\cl141_timestamp_repo\repo
WRITE | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\*
WRITE | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\*
WRITE | pc | T5\cl141_timestamp_repo\repo\push_cl1060_2026-12-13_ndpnet_densetnt_womd_contract_r3\*
WRITE | pc | T5\cl141_timestamp_repo\repo\.git\*
FORBID | pc | T5\cl250_womd_eval_ledger_forward
FORBID | pc | T5\cl149_seed2_usability_gate
```

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\REPORT_CL1057_LAST_FOUR_EDITS.md | cf2b4cb26f3178c852766be6ad4934ed54a9b93b83707109ee0fa78864f139e5
C02 | ruling | T5\cl1060_dispatch_contract_r3_freeze\USER_INSTRUCTION_20261213_0010_APPROVE_EXACT_BYTES.md | 5 | contains "批准现有字节"
C03 | sha | T5\cl1060_dispatch_contract_r3_freeze\USER_INSTRUCTION_20261213_0010_APPROVE_EXACT_BYTES.md | 1ab649d8f319762e09c3087b1c3c73b935e1413a468714ed1f6f26f502ad11ed
C04 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 7 | contains "not model-specific signoff or authority for prediction, fitting, truth access or a new experiment"
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1057.md | 90ad43223f3cf6929a3a87b98578a967018438bb89a9c2fcecddb95f0001b166
C07 | sha | T5\cl1057_gate_cl1054_contract_r3_candidates\DISPATCH_CL1057_CONTRACT_R3_LAST_FOUR_EDITS.md | dd47b5bdc3f413a042d9217fc5fec69bb8ba3f62289b34f270ace549b11ae0bd
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 9 | contains "The freeze record will identify the exact approved files and review receipts"
C09 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.txt | regex ^RESULT: PASS$ | exactly 1
C10 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_R1_READER_SPEC_CANDIDATE_CL1057.txt | regex ^RESULT: PASS$ | exactly 1
C11 | sha | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 272e60ae34a719c46190b81bfcbe9a1382ba7ccef9fecf028c034da479e7d2fa
C12 | sha | T5\cl1060_dispatch_contract_r3_freeze\WALK_CL1060_CONTRACT_R3_FREEZE_20261213.md | 53c5f7562476ccbbe16e8d9927a8eb792135fec7be64903c5bf3c24ca6b21b20
C13 | sha | T5\cl1060_dispatch_contract_r3_freeze\EVIDENCE_CL1060_CONTRACT_R3_FREEZE_20261213.md | 9be1241515af0898c1bf16c18d5b0aba01cdc544ee960410af1f1db4cd139e4c
C14 | sha | T5\cl992_wayformer_womd_training_package\REPORT_CL992_V1_0_PUSH.md | 729e8443fcacc52d2e56d96eb33ae3a218825284ea7e5eed6728bfeb33409c18
C15 | line | T5\cl958_reviewer_tools_v6\r3\README_v6.md | 18 | contains "回执写在冻结件目录之外"
C16 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C17 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹的派发要求、性质、范围、授权与阅读说明
```
