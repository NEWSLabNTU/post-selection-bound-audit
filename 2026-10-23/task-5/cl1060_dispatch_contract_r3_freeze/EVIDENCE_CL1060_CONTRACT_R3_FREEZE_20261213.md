# EVIDENCE：冻结合同 r3 与配套读取器规格这一步，日后要用到的证据（2026-12-13）

Tier 3 - 判错的代价：日后说不清冻结的是哪些字节、谁批的、是否早于第一次读取；恢复途径：本地记录可以补写，时间先后的公开证据过了那个时刻就补不回来 [N01]。
Action: none

写于 2026-12-13 00:15，会话「科研（8）」（统筹）。供派发 CL1060 绑定 [N01]。本件自己不批准任何动作 [N01]。

## 1 清单

| 谁要用 | 证据 | 由什么写出 | 只在什么时候有 | 由什么比对 | 状态 |
|---|---|---|---|---|---|
| 合同自己：冻结记录要指明批准的确切文件与审查回执 [C01] | 冻结记录：两份冻结件与两份候选的摘要、候选的通过回执、终审意见、原话记录 | 执行方在 A3 写 [N01] | 随时可补 [N01] | v6 门核其中每条摘要 [N01] | 由本次冻结留下 [N01] |
| 负责人批的是哪两份字节 | 原话记录第 5 行，以及它答的那一条里列出的两个摘要 [C02] | 我在 00:13 之后存的快照 [C03] | 已存 [N01] | 冻结记录用 ruling 声明绑第 5 行 [N01] | 已有 [N01] |
| 冻结件等于批准的字节 | 冻结件摘要等于候选摘要 [C04][C05] | A2 的脚本输出；B8 的身份回执 [N01] | 随时可重算 [N01] | 执行方的脚本；v6 冻结件入口 [C06] | 由本次冻结留下 [N01] |
| 候选在批准前过了门 | 两份候选的通过回执 [C07][C08] | 起草线在交回 CL1057 时写 [N01] | 已有 [N01] | B8 读它 [N01] | 已有 [N01] |
| 跨族终审的结论 | 终审意见 [C09] | 终审会话 [N01] | 已有 [N01] | 冻结记录绑摘要 [N01] | 已有 [N01] |
| 论文：合同早于这两个模型的第一次 WOMD 真值读取 | 远端提交的提交时刻，与日后每次读取的访问记录时刻 | B5 的推送；访问记录由各次读取自己写 [N01] | **提交时刻只在推送时产生，过后不能倒填** [N01] | 每次主读取的放行引这条提交，并与那次读取的访问记录比先后 [N01] | 推送了才有；负责人不同意推送则没有公开的时刻，只剩 PC 上的文件时间 [N01] |
| 同上：此刻之前确实没有读过 | 两个模型在 WOMD 评估集上的访问记录为空 | 不由本次冻结写出 [N01] | 无 [N01] | 无 [N01] | **本次冻结拿不到**：访问记录在受保护路径下，我没有打开。由各模型第一次主读取的放行去核并写明 [N01] |
| 推送的内容等于本地 | 新克隆上逐项核清单的输出，清单与本地逐字节相同 | B6 [N01] | 随时可重做 [N01] | 推送报告用 output 声明绑它 [N01] | 由本次冻结留下 [N01] |
| 推送的提交是哪一条 | 提交号、提交时刻、远端 main 指向 | B5、B6 的原始输出 [N01] | 提交号随时可查；远端指向会被后来的推送推进，所以当时就记 [N01] | 推送报告 [N01] | 由本次冻结留下 [N01] |
| 设计页里的事前估计 | 设计页 r2 第 7 节的六个概率 [C10] | 我在请批字节之前写 [N01] | 已有；结果出来之前不改 [N01] | 结果出来后记一行校准 [N01] | 已有 [N01] |

## 2 我没有逐条做的

- 合同正文里每一处“核对、确认、记录”各自要留什么证据，我没有在这一页逐条列。那些是读取时的证据，合同把它们写成各次访问的条件；冻结这一步不产生它们 [C11]。各次读取的放行要各自列 [N01]。
- 上表“本次冻结拿不到”的那一行不拦冻结：冻结文字不读真值。它拦的是第一次主读取的放行 [N01]。

```claims
C01 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 9 | contains "The freeze record will identify the exact approved files and review receipts"
C02 | ruling | T5\cl1060_dispatch_contract_r3_freeze\USER_INSTRUCTION_20261213_0010_APPROVE_EXACT_BYTES.md | 5 | contains "批准现有字节"
C03 | sha | T5\cl1060_dispatch_contract_r3_freeze\USER_INSTRUCTION_20261213_0010_APPROVE_EXACT_BYTES.md | 1ab649d8f319762e09c3087b1c3c73b935e1413a468714ed1f6f26f502ad11ed
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1057.md | 90ad43223f3cf6929a3a87b98578a967018438bb89a9c2fcecddb95f0001b166
C06 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C07 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.txt | regex ^RESULT: PASS$ | exactly 1
C08 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_R1_READER_SPEC_CANDIDATE_CL1057.txt | regex ^RESULT: PASS$ | exactly 1
C09 | sha | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 272e60ae34a719c46190b81bfcbe9a1382ba7ccef9fecf028c034da479e7d2fa
C10 | sha | T5\cl1059_gate_cl1057_contract_r3_final_candidates\DESIGN_NDPNET_DENSETNT_WOMD_R3_r2_20261213.md | 6b7bbbd5df7faa0eb2b7711b1d82dc91faf2f2c82660df74a9ccaca9e2e63ebb
C11 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 76 | contains "This condition is for access, not for freezing this text"
N01 | nocode | 统筹对证据去向的清点与范围说明
```
