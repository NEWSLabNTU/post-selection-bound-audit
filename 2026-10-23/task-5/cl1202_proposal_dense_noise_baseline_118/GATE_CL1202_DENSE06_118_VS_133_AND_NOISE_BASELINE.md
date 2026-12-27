# 把关 CL1202：DenseTNT 06 的 118 对 133 对比表收下；噪声基准换成 118 的，已请负责人定 [C01]

Tier 1 - 判错的代价：噪声读数用错基准；恢复途径：两边的行都在，没有读标签，可以重算 [N01]。
Action: read-only

写于 2026-12-14 18:23，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：「NDPNet和DenseTNT训练准备（2）」，交付对比表的会话 [C01]。

**第 3 节还没有定。负责人答复以前，不许写 `BASELINE`** [C02]。其余各节转发即可执行 [N01]。

## 1 对比表：收下

我另写脚本，从逐行清单重算，没有用你的 `read_over.py` [C03][N01]。

| 项 | 结果 |
|---|---|
| 逐行清单的摘要、行数、四类动作各自的行数和窗数 | 都对上 [C04] |
| 首选移动超过 1 cm 的 2,174 行、超过 10 cm 的 429 行 | 都对上 [C05][C06] |
| H̄ 最多差 0.0113 m | 重算得 0.011258 m，对上 [C07] |
| 比较程序 `compare_main_133.py` | 读完，键、行号、摘要和 7 条反例的写法没有问题 [C08][N01] |
| 分位数 | 清单只含超限的行，我在 PC 上重算不了；只核了它们和结果文件一致 [C09][N01] |

## 2 你的报告里有两处要改

1. **“WOMD 的真值每颗只读一次，噪声都在那一次里算”，对 DenseTNT 不成立。** 你引的是补充说明 04 [C10]。两个新模型另有合同 r3，它把这一条换成了每颗最多三次、分开读：主读数、0.1 m 噪声、曲线 [C11]。所以 118 的主账本在第二次读取里打分，主读取不受影响 [C12][N01]。读取程序的噪声入口还没有写 [C13]，把 118 的主账本列成它的输入，不算返工 [N01]。
2. **理由比你写的更硬。** 零幅 N1 早就给出：118 的行对 133 账本的 S0，三颗都过不了闸 R，分别有 3,348、8,742、12,958 行超差 [C14][C15][C16]。闸 V 要逐位一致 [C17]，06 没有一行做得到 [C18]。所以只要噪声在 118 上跑，登记的两道核对就只能对 118 自己的账本做 [N01]。

## 3 拟定的做法（等负责人答复）

**DenseTNT 的 0.1 m 噪声读取，以 118 重写的三颗主账本为基准** [N01]：

| 量 | 用哪一份 |
|---|---|
| 闸 R、闸 V | 118 [N01] |
| N1、N1b 减去的原生输出；ρ 和 ρ_b 的分母 H̄；P 与 H 的相关 | 118 [N01] |
| N2 的原账本赢家、保留比、S、T′、S′；S 里面的 T 也用 118 的三颗重算 | 118 [N01] |
| 主读取的全部结果，包括 H̄、迁移比、W2、W4 | 133 的正式账本，不动 [N01] |
| 与候选数对齐版并排的 U32 | 沿用主读取那一份；合同写明不另算 [C19]，也没有判读用它 [C20] |

- **同一个量会有两份，要一起披露：** 每颗把 118 和 133 的 H̄、T 并排列出，写明差多少；另附一列“ρ 改用 133 的 H̄ 会是多少”。只作描述，不设门槛 [N01]。
- **合同要补一页。** T3 现在限定四件产物 [C21]，加上 118 的主账本就是第五件。这页和 NDPNet 的零幅判据（CL1197 [C22]）写进同一份补充说明，一起审、一起签，并在 DenseTNT 第一次读标签以前冻结 [N01]。
- **没有选：分母留 133 的 H̄。** 那样一个比值里混两台机器，S 里也是 [N01]。

## 4 你现在做什么

1. **07、08 各写完一颗，就照 06 的样子再交一份表。** 中转件已准读 [C23]。有首选不同的行，或者超限行的比例明显高于 06，先报我，不要自己解释掉 [N01]。
2. **118 的三份主账本按正式输入保管。** 每颗列出每个分片文件的路径、字节数和 SHA-256；不搬、不改、不删 [N01]。
3. `BASELINE` 等我下一份文件。那份会引负责人的原话，并写明用 `baseline_main118_118_subset_02.sh` 还是另一个 [C24][N01]。
4. 你那份报告不用重写，第 2 节两处以本文为准 [N01]。

**停下来报的：** 第 4 节第 1 条那两种情形；要碰访问块以外的路径；要删任何文件。工程问题自己修了接着做，逐次列出。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C25]。

```access
READ   | pc  | T5\cl1202_proposal_dense_noise_baseline_118
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | 118 | /home/thsxw/dense_main118_20261214
READ   | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1156_recv_relay
```

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\REPORT_CL1175_DENSE06_118_VS_133_20261214.md | ca7edaa6b9f5a225222e9e980ab7ce4bdc14eccf45200ce115bb353492223af5
C02 | line | T5\cl1195_approval_118_dense_subset_01m_by_sha\APPROVAL_CL1195_118_DENSE_SUBSET_01M_BY_SHA.md | 36 | contains "只能照我发给你的裁定写"
C03 | output | T5\cl1202_proposal_dense_noise_baseline_118\RECOUNT_06_01.txt | regex ^RECOUNT PASS$ | exactly 1
C04 | output | T5\cl1202_proposal_dense_noise_baseline_118\RECOUNT_06_01.txt | regex ^OK   listed \w+ of  | exactly 8
C05 | output | T5\cl1202_proposal_dense_noise_baseline_118\RECOUNT_06_01.txt | regex ^OK   first choice moved more than 1e-2 m: observed 2174 expected 2174$ | exactly 1
C06 | output | T5\cl1202_proposal_dense_noise_baseline_118\RECOUNT_06_01.txt | regex ^OK   first choice moved more than 1e-1 m: observed 429 expected 429$ | exactly 1
C07 | output | T5\cl1202_proposal_dense_noise_baseline_118\RECOUNT_06_01.txt | regex ^OK   mean bound of H, m: observed 0\.011258 expected 0\.011258$ | exactly 1
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\code\compare_main_133.py | 6435a53b798a02592bf56224a95456d8d78ee5f28a12f8340920db5e2cc50334
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\result_06.json | f0af7c35fcb2c22522b9d7aa20995a6d7bfd857cd3889ddb374352d97fe4abc7
C10 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 234 | contains "在第 8 节规定的每颗种子唯一的一次读取里"
C11 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 101 | contains "that placement is replaced by the T1–T4 sequence of up to three reads per seed"
C12 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 101 | contains "it has no noise-product prerequisite"
C13 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\REPORT_CL1114_H_r3.md | 83 | contains "未做 independent noise and curve entries"
C14 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\TOTALS_CL1077_01.txt | regex ^SEED 20261006 .* gate_R failing_rows 3348 failing_windows 3  | exactly 1
C15 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\TOTALS_CL1077_01.txt | regex ^SEED 20261007 .* gate_R failing_rows 8742 failing_windows 7  | exactly 1
C16 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\TOTALS_CL1077_01.txt | regex ^SEED 20261008 .* gate_R failing_rows 12958 failing_windows 13  | exactly 1
C17 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 211 | contains "闸 V 仍是逐位一致"
C18 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\TABLES_06.txt | regex ^TYPE all rows 3299254 windows 5858 bitwise 0  | exactly 1
C19 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\R1_READER_SPEC_R3_FROZEN.md | 12 | contains "复用原 U32 行及其原区间"
C20 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 212 | contains "这一项没有登记的读法，只并列数值"
C21 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 103 | contains "require the exact four T2 reading-subset products for each registered seed"
C22 | sha | T5\cl1197_proposal_ndpnet_zero_arm_criterion\PROPOSAL_CL1197_NDPNET_ZERO_ARM_CRITERION_v0_1.md | 260af089792d12328a1ada0a4a0e89034393e60ca7444b592054fd3099b20bab
C23 | line | T5\cl1181_release_118_read_cl1156_relay_and_243_order\RELEASE_CL1181_118_READ_CL1156_RELAY_AND_243_ORDER.md | 13 | contains "06、07、08 都算在内"
C24 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\scripts\baseline_main118_118_subset_02.sh | 0b1a662d0ffa7050d878b974d58b8bebbb22ff5461a4c872f01f5654d0a520bf
C25 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 本会话的判断、动作和没有做的事；如实列出
```
