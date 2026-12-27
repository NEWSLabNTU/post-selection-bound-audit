# CL1057 合同与 R1 四处修订交回

Tier 1 - 判错的代价：定义、输出限制或冻结版标题写错；恢复途径：只交候选，旧版不动 [N01]。
Action: none
Kind: disclosure

已核派发摘要与相邻 PASS，逐项比对派发指出的旧候选文字。未发现本轮四处与登记或合同其他条款冲突 [C01][C02][C03][C04][C09][C10][C11][C12][C14][C15]。

| 项 | 落点 | 修订 |
|---|---|---|
| J-1 | M73 首个内容格 | 明定 T_B 取进入种子 B 的两条定向迁移比的算术平均，绑定 A04 原文。其他格原样，缺一条仍记 NA [C05][C07][C09][C10]。 |
| J-2 | R12 曲线末段 | 恢复“曲线读取只写获准标量和键”，另保留跨种子只用已保存获准键、标量的限制 [C06][C08][C11][C12]。 |
| J-3 | M76 末格 | 原句与 H-9 新句间补句号；H-9 的含义与出处不改 [C05][C07]。 |
| J-4 | M1、R1 标题 | 标题采用终审写法，文件名仍带 CANDIDATE。M7、M9 原样；这不是冻结 [C05][C06][C07][C08][C14][C15]。 |

逐行比对确认正文只改上述位置。M 的 claims 另补一条 A04 定义出处；R 沿用旧 claims 对 M 未改正文的行绑定，两份拟批准字节分别以上述候选文件摘要锁定。两份候选均通过 v6 [C05][C06][C07][C08][C16][C17][N01]。

阅读范围：全文读派发；局部核旧候选的点名行、A04 定义、旧读取器算式和终审标题。未重审其余继承条文，未读真值或留出，不连服务器，不送审、不冻结、不放行主读取 [N01]。

```claims
C01 | sha | T5\cl1057_gate_cl1054_contract_r3_candidates\DISPATCH_CL1057_CONTRACT_R3_LAST_FOUR_EDITS.md | dd47b5bdc3f413a042d9217fc5fec69bb8ba3f62289b34f270ace549b11ae0bd
C02 | output | T5\cl1057_gate_cl1054_contract_r3_candidates\CLAIMS_DISPATCH_CL1057_CONTRACT_R3_LAST_FOUR_EDITS.txt | regex ^RESULT: PASS$ | exactly 1
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1054.md | 481bd0c2e348d3ff67b7d23070970adbfa8b0d8bfc0eb53d3a71832f3be8a37f
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1054.md | 9495a87f311b9b96d6c21f234ccad4cf469919b3fb185736b48a5b4bd3a68397
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1057.md | 90ad43223f3cf6929a3a87b98578a967018438bb89a9c2fcecddb95f0001b166
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DIFF_CL1057_M.diff | 0bf0524a2da79f11ce30ee7ec444963113e1e47dff14f906a255cd9331fcf647
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DIFF_CL1057_R.diff | e21748fd06f39fe5a601966e061cab9bf3fcce5b7016b443b216f0ac88c1c8ef
C09 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 394 | contains "N2 的 T_B 是进入种子 B 的两条定向迁移比的平均"
C10 | line | T5\cl436_womd_reader_implementation\code\womdr\step1a.py | 154 | contains "T = (Qd[src[0]] + Qd[src[1]]) / 2.0"
C11 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1057.md | 12 | contains "曲线读取只写获准标量和键"
C12 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1057.md | 12 | contains "跨种子只用已保存的获准键和标量"
C14 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 61 | contains "NDPNet and DenseTNT WOMD analysis contract — r3"
C15 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 62 | contains "NDPNet and DenseTNT WOMD reader specification — companion to r3"
C16 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.txt | regex ^RESULT: PASS$ | exactly 1
C17 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_R1_READER_SPEC_CANDIDATE_CL1057.txt | regex ^RESULT: PASS$ | exactly 1
N01 | nocode | 文字编辑、阅读范围和未采取动作
```
