# 请负责人批字节：NDPNet 与 DenseTNT 的 WOMD 分析合同 r3 与配套读取器规格（含对交回 CL1057 的把关）

Tier 3 - 判错的代价：冻结一份有错的合同，之后每颗种子的一次性真值读取都照它做；恢复途径：冻结之前可以改，冻结之后只能另起补充件 [N01]。
Action: none

写于 2026-12-13 00:06，会话「科研（8）」（统筹）。本件自己不冻结、不放行任何读取；负责人批了字节之后，我另发冻结派发 [N01]。

## 1 请批的两份文件

- 合同：`T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md` [C01]。
- 读取器规格：`T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1057.md` [C02]。
- 设计页（解释用，不是判据）：同目录下的 r2 [C03]。

## 2 对交回 CL1057 的把关

| 项 | 出处 | 结果 |
|---|---|---|
| 三份交付的字节 | 报告 [C04]、合同 [C01]、规格 [C02] | 与来信的摘要相符 |
| 三份都过了 v6 门 | 三份回执 [C05][C06][C07] | 属实 |
| 合同相对上一版只改了三处 | 我自己的逐行差异 [C08] | 标题；K3b 一格补回“T_B 是两条入向迁移比的算术平均” [C09]；K6 一格补上句号 |
| 规格相对上一版只改了两处 | 我自己的逐行差异 [C10] | 标题；补回“曲线读取只写获准标量和键”，跨种子那一句保留 [C11][C12] |
| 合同新增一条出处 | 同一份差异 [C08] | 指向登记补充说明 04 里 T_B 的定义 [C13] |
| 我派的四处修改 | 派发 [C14] | 四处都照做，没有多改 |

我没有用执行方自己的差异文件和核对脚本下结论；上表靠的是我的差异脚本 [N01]。

## 3 我的决定和做法

**建议批准这两份文件的现有字节** [N01]。批准之后我发冻结派发：执行方把两份文件按冻结名复制一份，字节不变，写冻结记录，绑定两份摘要、终审意见和各回执 [N01]。

## 4 理由

- 跨族终审的结论是“改完列出的几行后可以冻结” [C15][C16]。它列的各行在上一版已改，我按差异逐行核过；这一版只补我在上一版里找出的四处 [C14]。
- 合同的全文我在更早的候选上读过一遍；之后各版都按逐行差异把关，没有未读的改动 [N01]。
- 负责人 12-12 23:29 同意的“挡在主读取前”已写进合同 K6，并写明它不是冻结文字的条件 [C17][C18][C19]。

## 5 请单独看的五句

这五处是这份合同自己定的做法，登记原文里没有。合同写明它们以负责人批准最终字节为准 [N01]。

1. **每颗至多三次读取。** 登记里是每颗一次读取、各道闸都在读真值之前；合同改成主读数、0.1 m 噪声读法子集、只作展示的曲线三次，并要求随读数披露这一偏离 [C20][C21]。
2. **噪声读取逐颗进行。** 没过可用性门的种子跳过；原来模型一级的闸分到各次读取上 [C22]。未过门的种子的三颗回执仍然要齐 [C23]。
3. **曲线读取逐颗把关，并有一个例外。** 本颗的噪声读取省略时，曲线默认不读；只有负责人明确另记次序才读 [C24][C25]。
4. **正对照是每个模型第一次主读取的访问条件** [C18][C19]。
5. **缺一件产物不免除任何噪声读取或曲线读取的访问条件** [C26]。

另请知道：有几种不同的结果按登记只报数值、共用同一种写法（第 9 项带不齐与中间结果；第 10 项缺带与第 6 支）。这是已冻结的登记补充说明 04 里的规定，合同没有改 [C27][C28]。设计页第 6 节列了 [C03]。

## 6 主要风险，以及什么会让我改主意

- **正对照还没有做成。** 读取器线的第一轮停在高幅一例，原因未定 [C29]。合同冻结不依赖它；但诊断结果若显示某个对比的定义本身有问题，不只是合成构造的问题，合同就要出补充件。到时我会说明 [N01]。
- **读取器候选还没有按这份合同改完。** 改的过程中若发现某一行无法实现，同样出补充件 [N01]。
- **什么会让我撤回建议：** 有人指出合同里某一句与登记补充说明 04 的字面冲突，而合同没有把它标成适配 [N01]。

## 7 没有选的另一种做法

把这一版再送一次跨族终审。没选的原因：终审之后的改动只有它自己列的各行和我找出的四处，都按逐行差异核过；再送一轮多花大约一个来回，查的是同一批文字 [N01]。负责人若想再送，我照办 [N01]。

## 8 我读了什么，没读什么

- 全文读过：交回报告；终审意见；负责人 23:29 的原话记录；上一页设计页与它的补充 01；登记补充说明 04 里读法分支和种子规则的各段 [N01]。
- 按行读过：最终合同候选里设计页和本件引到的各行；两份我自己的差异输出 [N01]。
- 没读：执行方的两份差异文件；合同里这一版没有改动的其余各行（在更早的候选上读过）；登记补充说明 04 的其余部分 [N01]。

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1057.md | 90ad43223f3cf6929a3a87b98578a967018438bb89a9c2fcecddb95f0001b166
C03 | sha | T5\cl1059_gate_cl1057_contract_r3_final_candidates\DESIGN_NDPNET_DENSETNT_WOMD_R3_r2_20261213.md | 6b7bbbd5df7faa0eb2b7711b1d82dc91faf2f2c82660df74a9ccaca9e2e63ebb
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\REPORT_CL1057_LAST_FOUR_EDITS.md | cf2b4cb26f3178c852766be6ad4934ed54a9b93b83707109ee0fa78864f139e5
C05 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_REPORT_CL1057_LAST_FOUR_EDITS.txt | regex ^RESULT: PASS$ | exactly 1
C06 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.txt | regex ^RESULT: PASS$ | exactly 1
C07 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_R1_READER_SPEC_CANDIDATE_CL1057.txt | regex ^RESULT: PASS$ | exactly 1
C08 | sha | T5\cl1059_gate_cl1057_contract_r3_final_candidates\OWN_DIFF_M_02.txt | 600482b267ceee7d0ae639fd9c425bb65c6536593a72f37d66a82384f2bc3e74
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 73 | contains "T_B is the arithmetic mean of the two directed transfer ratios into seed B"
C10 | sha | T5\cl1059_gate_cl1057_contract_r3_final_candidates\OWN_DIFF_R_02.txt | b9276b9f8ed8a47049bba97827e66b5a28d51130dc6057015312d9c72cd19131
C11 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1057.md | 12 | contains "曲线读取只写获准标量和键"
C12 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1057.md | 12 | contains "跨种子只用已保存的获准键和标量"
C13 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 394 | contains "N2 的 T_B 是进入种子 B 的两条定向迁移比的平均"
C14 | sha | T5\cl1057_gate_cl1054_contract_r3_candidates\DISPATCH_CL1057_CONTRACT_R3_LAST_FOUR_EDITS.md | dd47b5bdc3f413a042d9217fc5fec69bb8ba3f62289b34f270ace549b11ae0bd
C15 | sha | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 272e60ae34a719c46190b81bfcbe9a1382ba7ccef9fecf028c034da479e7d2fa
C16 | line | T5\cl1051_design_contract_r3_and_second_review\review_out\REVIEW_CL1051_R3_r2.md | 8 | contains "改完列出的几行后可以冻结"
C17 | ruling | T5\cl1054_dispatch_contract_r3_second_review_edits\USER_INSTRUCTION_20261212_2329_POSITIVE_CONTROL_BEFORE_MAIN_READ.md | 5 | contains "同意挡在主读取前"
C18 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 76 | contains "require the positive control approved for that access stage"
C19 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 76 | contains "This condition is for access, not for freezing this text"
C20 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 101 | contains "that placement is replaced by the T1–T4 sequence of up to three reads per seed under the owner's rulings of 2026-12-11 and 2026-12-12; disclose the deviation with these readings"
C21 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 104 | contains "At most three reads per seed"
C22 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 103 | contains "The per-seed skip and the allocation of the original model-level gates across the separate reads are adaptations specified by this contract, subject to the owner's approval of its exact final bytes"
C23 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 103 | contains "require all three model-level pass receipts, including for any seed that failed usability"
C24 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 104 | contains "Per-seed gating, the placement of model-level gates, and the omission exception are adaptations specified by this contract, subject to exact-version approval"
C25 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 104 | contains "unless the owner expressly records a different sequence for that omission"
C26 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1057.md | 119 | contains "A missing product never waives a T3 or T4 access requirement"
C27 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 240 | contains "任一条缺失、NA 或非有限，只报数值"
C28 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 300 | contains "其余只报数值"
C29 | sha | T5\cl1056_supp_cl1053_p1_construction\SUPP01_CL1053_P1_CONSTRUCTION.md | b7a0b3a89133136a12af991aee8a379865e805b60e924eaa2e8a97b2aa4af8c3
N01 | nocode | 统筹的建议、理由、风险、范围与阅读说明
```
