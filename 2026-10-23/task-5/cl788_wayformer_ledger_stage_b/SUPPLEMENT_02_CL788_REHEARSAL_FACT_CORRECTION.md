# CL788 放行 01 r2 的补充 02：更正吞吐参照的主机与卡，从第 1 步恢复

Tier 1 - 写错的代价是演练多停一轮；更正只改一条事实描述，不改任何科学约束、范围或判据。
Action: approve [cl788_wayformer_ledger_stage_b/code/run_stage_b_r3.py]
写于 2026-11-30 10:49，CL779 审查会话（skills 发布 `T5\cl635_skills_release_active`）。收件：CL471 训练执行方，即交付 `REPORT_CL788_REHEARSAL_R2_STEP0_STOP_20261130.md` 的会话 [C01]。

## 1 审查方的错误

放行 01 r2 第 2 节第 2 条把 CL722 Phase C 的吞吐参照写成“不同主机” [C02]。这是错的：C4w1（36.50/s）与 C4w8（128.58/s）的终端回执都记在 142、同一个 GPU 0 MIG 上 [C03][C04][C05][C06]，Phase C 交付本身也写明这些测量在 GPU 0 MIG 上进行、当时训练在 GPU 1 [C07]。我写这句时没有核对主机，只核了数值和“未训练权重”。你的停步正确。

## 2 更正后的事实与影响

- 参照为：同一台 142、同一个 GPU 0 MIG、未训练权重、未用真实缓存 [C03][C04][C08]。它仍是估计，演练用真实末轮检查点实测替换。
- 放行 01 r2 的其余内容不变：范围、顺序、第 2 节两处允许的代码改动（GPU 步骤条件、证书并发与串行逐分片比对）、10% 步时护栏、停步条件、已签字的构建登记 [C02][C09][C10]。
- 这条更正不改变任何决定：并发的依据是同卡上 8 进程与单进程的吞吐比，现在证据更直接。

## 3 恢复

从第 1 步的服务器只读前提核对恢复，之后照放行 01 r2 执行 [C02][C11]。

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/REPORT_CL788_REHEARSAL_R2_STEP0_STOP_20261130.md | 12ea22c147eb03fdf731c231b3d6acb43de69ddade96d0ea2bcaf711114a26fd
C02 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_RELEASE_01_CL788_REHEARSAL_r2.md | 5b0c3be9836e4b99105ddf62ed141bc6b393b99b728eef0d9f9d7ef27d9e9c3b
C03 | line | cl447_wayformer_train_h5_build/remote/ssh142_log/0149_10.2.15.142/stdout.txt | 6 | contains "PHASE_C_TERMINAL C4w1"
C04 | line | cl447_wayformer_train_h5_build/remote/ssh142_log/0149_10.2.15.142/stdout.txt | 5 | contains "MIG-1f985427-c4d5-5325-8248-9d6294931ce8"
C05 | line | cl447_wayformer_train_h5_build/remote/ssh142_log/0159_10.2.15.142/stdout.txt | 6 | contains "PHASE_C_TERMINAL C4w8"
C06 | line | cl447_wayformer_train_h5_build/remote/ssh142_log/0159_10.2.15.142/stdout.txt | 5 | contains "MIG-1f985427-c4d5-5325-8248-9d6294931ce8"
C07 | line | cl722_mtr_trial_dispatch/DELIVERY_CL722_PHASE_C_20261129.md | 6 | contains "on GPU 1 and the GPU 0 MIG idle"
C08 | line | cl722_mtr_trial_dispatch/DELIVERY_CL722_PHASE_C_20261129.md | 46 | contains "untrained weights"
C09 | sha | cl788_wayformer_ledger_stage_b/BUILD_REGISTRATION_CL788_WAYFORMER_DEV_CACHE_r2.md | bf5d440d84df6598ffc631d8bb7caccf670683ce4683a4363fff1bdc76402e63
C10 | sha | cl788_wayformer_ledger_stage_b/SIGNATURE_2026-11-30_1040_CL788_BUILD_REGISTRATION_r2.md | 31fb0c55588c63702eb5cdfe763ec8ead818b841ffece1505fb47929a998ecf4
C11 | exec | cl788_wayformer_ledger_stage_b/code/run_stage_b_r3.py | 739c0a1d578f3aa36101be9e469b0ec710398d02bfe2eccfadb69310f5169c1d
```
