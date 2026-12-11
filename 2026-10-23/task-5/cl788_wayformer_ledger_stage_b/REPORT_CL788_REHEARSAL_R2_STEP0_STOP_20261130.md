# CL788 四窗真实演练 r2 第 0 步停步报告

Tier 1 - 误用吞吐参照的来源会影响演练与资源裁定。更正放行单的事实依据后可恢复。
Action: none
写于 2026-11-30 10:47（台北时间）。

## 1. 文件身份与停步依据

三份文件的本机 SHA-256 均与用户提交值及旁置 CLAIMS 一致，各回执末行为 RESULT: PASS。按原声明重新核对了 39 条本机文件、行与执行脚本绑定。服务器前提 C27 留待第 1 步。负责人签字明确绑定了开发集历史缓存构建登记 r2 的确切字节 [C01][C02][C03][C04][C05][C06][C12]。

**按核对纪律 v4 的 A9 和第 0 步停步。** 放行单第 24 行将 CL722 Phase C 单样本吞吐的参照主机写成“不同主机”。同一 Phase C 报告所绑定的 C4w1 与 C4w8 物理设备回执均指向 `10.2.15.142`，GPU 0 MIG UUID 均为 `MIG-1f985427-c4d5-5325-8248-9d6294931ce8`。这与本演练的 WALK 和本会话 #168 的硬件标识相同 [C01][C07][C08][C09][C10][C11][C12]。

| 对照 | 已有证据 |
| --- | --- |
| CL722 C4w1 [C07][C08] | 2026-11-29 01:22:17 台北时间结束，rc=0。#0149 记录 142 和同一 MIG。Phase C 汇总为 36.50 动作/s。 |
| CL722 C4w8 [C07][C09] | 2026-11-29 01:24:53 台北时间结束，rc=0。#0159 记录 142 和同一 MIG。Phase C 汇总为 128.58 动作/s。 |
| CL788 目标 [C10][C11] | #168 在 2026-11-30 10:13 台北时间记录同一主机和 MIG。WALK 使用该 UUID。该记录是旧快照。 |

CL722 工作进程使用未训练权重，报告的吞吐仍可作为同主机的工程估计。四窗用真实末轮检查点得到的吞吐、峰值显存和账本字节依本演练的实测回执确认 [C01][C07][C12]。

## 2. 恢复所需裁定

请确认按“同一台 142、同一个 GPU 0 MIG、未训练权重的吞吐参照”继续，以本停步证据更正该条事实。恢复从服务器只读前提开始，包括卡占用、142 写盘余量、241 共盘任务和第三颗种子同口径的中位步时基线。后续仍按原放行顺序，使用已签字的构建登记和四窗名单 [C01][C02][C03][C12][C13]。

## 3. 前提、缺失与审计

| 角色 | 材料 | 支撑 |
| --- | --- | --- |
| 前提 | 放行 r2、构建登记 r2、签字记录及三份旁置 CLAIMS [C01][C02][C03][C04][C05][C06] | 第 1 节文件身份与第 2 节授权范围。 |
| 前提 | CL722 Phase C 报告与其绑定的 #0149、#0159 原始输出 [C07][C08][C09] | 第 1 节吞吐、权重、主机和卡身份。 |
| 前提 | 已绑定的 WALK、#168 已存的硬件读数以及核对纪律 v4 [C10][C11][C13] | 第 1 节对比目标和停步，第 2 节恢复前提。 |
| 工具 | 第 0 步核对脚本及原始输出、Codex 父层扫描、提交检查 [C12][C14][C15][C16] | 核对次数、观察和本轮范围。 |

**缺失与孤儿。** 还没有第 1 步服务器当前状态与该次基线、两次构建的记账与 `build_log`、r4 差异、实机演练指标或全量无标签预验收。上述缺失对应流程尚未到达。无孤儿事实 [C01][C02][C12]。

**实际操作与破坏性命令扫描。** 外层服务器调用 0 次，开发访问日志追加 0 次。未打开 H5、场景 pickle、检查点或标签。未修改原放行文件、已绑定代码，未生成 r4。Codex 原始扫描覆盖本轮用户消息行 2054 至快照行 2125 共 9 个父层调用，后续为本报告组装、提交检查与读回。首个本机脚本生成调用因 Markdown 反引号截断 JavaScript 模板，在解释阶段退出，尚未写出文件。后续脚本使用字符编码构造该字符串，本地观察和范围相同。原始工具失败见扫描所索引的会话结果 [C12][C14][C15][C16]。

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_RELEASE_01_CL788_REHEARSAL_r2.md | 5b0c3be9836e4b99105ddf62ed141bc6b393b99b728eef0d9f9d7ef27d9e9c3b
C02 | sha | cl788_wayformer_ledger_stage_b/BUILD_REGISTRATION_CL788_WAYFORMER_DEV_CACHE_r2.md | bf5d440d84df6598ffc631d8bb7caccf670683ce4683a4363fff1bdc76402e63
C03 | sha | cl788_wayformer_ledger_stage_b/SIGNATURE_2026-11-30_1040_CL788_BUILD_REGISTRATION_r2.md | 31fb0c55588c63702eb5cdfe763ec8ead818b841ffece1505fb47929a998ecf4
C04 | output | cl788_wayformer_ledger_stage_b/CLAIMS_GATE_AND_RELEASE_01_CL788_REHEARSAL_r2.txt | regex ^RESULT: PASS$ | exactly 1
C05 | output | cl788_wayformer_ledger_stage_b/CLAIMS_BUILD_REGISTRATION_CL788_WAYFORMER_DEV_CACHE_r2.txt | regex ^RESULT: PASS$ | exactly 1
C06 | output | cl788_wayformer_ledger_stage_b/CLAIMS_SIGNATURE_2026-11-30_1040_CL788_BUILD_REGISTRATION_r2.txt | regex ^RESULT: PASS$ | exactly 1
C07 | sha | cl722_mtr_trial_dispatch/DELIVERY_CL722_PHASE_C_20261129.md | 41e2999347a8163bb06ec9ad2f558f4ddf1c9cf2658b7557b62acc78cea7e694
C08 | sha | cl447_wayformer_train_h5_build/remote/ssh142_log/0149_10.2.15.142/stdout.txt | 26b43ec0c46b66bfdbaa71ecf105f08b37c3b40847ada344ae2566c1071904b1
C09 | sha | cl447_wayformer_train_h5_build/remote/ssh142_log/0159_10.2.15.142/stdout.txt | 9f4c4d15295f8c8719e4d61f4ca7bb4628ef4887cd6c9b78b8b7acedf86960d5
C10 | sha | cl471_wayformer_training/remote/ssh142_log/0168_10.2.15.142/stdout.txt | bfe0922a35921ffeb0393a8997f2d27666f527184439b6aa7cc3cfaa311aa9f4
C11 | sha | cl788_wayformer_ledger_stage_b/WALK_CL788_DRAFT.md | aa53146ddeffc39abfead340955ac2c9782cd039ed5b4d7fe6011fb1dd09ce45
C12 | sha | cl788_wayformer_ledger_stage_b/records/RELEASE_01_R2_STEP0_RAW.txt | cddaeb95f8cd770fbc7699c13e3d30f9c3f398ae0ec45763085609654010244e
C13 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C14 | sha | cl788_wayformer_ledger_stage_b/records/check_release_01_r2_step0_v1.py | 7e162ce118f7e4d84a4edd07db19596729c14b3377f696636cc91c57d653f50f
C15 | sha | cl788_wayformer_ledger_stage_b/records/scan_cl788_release_01_r2.py | bd143ffd950ddb4bfea1ffac3176eef1cfd8c7ec04cd50c70fb29c89b7343689
C16 | sha | cl788_wayformer_ledger_stage_b/records/RELEASE_01_R2_CODEX_SCAN.txt | 59fe8d1ef30153a56c8068b9ca3ed518c202ee5d7b9dff8bb69c29b8daf64538
```
