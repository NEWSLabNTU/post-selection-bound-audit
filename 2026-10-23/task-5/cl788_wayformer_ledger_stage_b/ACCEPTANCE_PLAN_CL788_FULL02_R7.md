# CL788 全量账本 r7 · 证书和四窗抽验计划

Tier 2 - 证书与抽验会占用 142 的 GPU。逐窗持久回执支持以新目录续跑。
Action: none
写于 2026-11-30 15:44（台北时间）。

本计划只增设放行中可选的 r7 证书路径。r6 继续产生模型检查、正式账本、装批比较与访问前裁定。r7 用正式账本的真实 checkpoint 身份、缓存和 GPU 0 MIG。三颗逐颗开始证书前核正式终态，20261008 仍按结束 150 轮口径入场。[C01][C02][C05][C03][C04]

| 性质 | 检查脚本和依据 | 通过例 | 单项变化拒绝例 |
| --- | --- | --- | --- |
| 范围、卡和模型 | `run_full_ledger02_r7.py` 先核 r7 清单及整份 r6 清单，再核本颗正式账本的模型检查、GPU 回执、INDEX 和 COMPLETE。新 GPU 步骤重核卡和磁盘。[C03][C05][C01][C06][C07] | 同一模型、清单、2,915 窗与相同 MIG。 | 单改正式模型身份、目标 MIG 或缓存身份，程序拒绝进入下一步。 |
| 并发仍为批 1 | `certificate_parallel_r7.py` 给 8 个独立进程分配完整窗口，清单按冻结顺序收集，调用既有逐动作写入器。逐窗证书计数与既定动作一致。[C04][C08][C09][C01] | 8 组覆盖测试的八窗，16 个动作独立前向。 | 单个动作的批大小大于 1，证书包装拒绝。 |
| 分窗落盘和续跑 | r7 先生成、刷盘 NPZ 和复核摘要，再写分窗 JSON。续跑在新目录中用原规则核对旧头、输入、动作顺序、分片摘要后复制。[C04][C08][C09][C01] | 复用原来已经绑定的窗口，后续结果与原字节和回执一致。 | 只改变先前账本头的工具身份，拒绝复用。 |
| 逐颗串行抽验 | 并发结束后，在同一卡上重新做独立串行的四个签字窗。保存四对分片 SHA-256 和对应元数据摘要。只有各窗匹配才生成 COMPLETE，差异保留在各尝试目录。[C03][C04][C10][C11][C09][C01] | 相同模型的四份替身分片与串行等字节。 | 单改一个窗的输出坐标，记录它不一致，进入放行给出的串行处置。 |
| 护栏、比较和归档 | 证书和串行抽验分别把新基线、在途样本、子进程 PID 和卡落盘。步时中位升幅超过 10% 收回本次子进程。随后的 compare 与 access_check 使用已绑定的 r6 入口和原判据。[C03][C04][C07][C12][C02][C09][C01] | 替身 +10% 允许。正式与证书回执绑定且比较不超过 0.1 mm。 | 替身 +11% 停。单改比较结果使其超过 0.1 mm 时停在调查门。 |

计划的摘要在 GPU 启动前保存。安装包、r6 到 r7 的差异、r7 清单、两个 GPU 原始回执和回读都按实际尝试留存。[C13][C03][C01]

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_RELEASE_02_CL788_FULL_LEDGER_r2.md | a6d99fd06f59576369560f2874e664c88b6cfb98003d562f4a742898f4e14dea
C02 | sha | cl788_wayformer_ledger_stage_b/code/run_stage_b_r6.py | 0f8bad32627c135db93ebe506845e7314b4e10238e5aace9673aa305cdf4ecd4
C03 | sha | cl788_wayformer_ledger_stage_b/records/run_full_ledger02_r7.py | 6815a2d805df3abd6d968bf29cfe462153d1fda2974ee7d213cdd011f6f7501d
C04 | sha | cl788_wayformer_ledger_stage_b/code/certificate_parallel_r7.py | ae78e7bc41929c2e9d74621e889c2694f2cfa5d6d02c14ab6323f601f9f336d0
C05 | sha | cl788_wayformer_ledger_stage_b/ACCEPTANCE_PLAN_CL788_FULL02_R6.md | b4ef030da5ad3b5a3c891adc454b0dee1ffdcbed93b926df511b4a4a17fccd2d
C06 | sha | cl788_wayformer_ledger_stage_b/SHA256SUMS_CL788_CODE_r6.txt | 34551f9eec3174c182845e417817951e713e6173e904177e01411bc87ce1af4a
C07 | sha | cl788_wayformer_ledger_stage_b/records/step1_142_cl788.sh | 0045509ad4258652c45010a5d13507defffaba0e7e62833b7c16688981606e99
C08 | sha | cl788_wayformer_ledger_stage_b/code/production_ledger_r3.py | cb85c04489580020ed126d394621ccf44ec790d2840f1192822aab9d6e8ed7a6
C09 | sha | cl788_wayformer_ledger_stage_b/records/test_full02_r7.py | 7a23b826d785dd260e53bfec7c4c83c97afe041289714403afd65ba3bcc7b2cf
C10 | sha | cl788_wayformer_ledger_stage_b/REHEARSAL_WINDOWS_CL788.json | b195fc983c699baa51929b288ad202fce57af5dc535507c5a2a664befd685053
C11 | sha | cl788_wayformer_ledger_stage_b/records/S05_PARALLEL_VERIFY_RAW.txt | 9e466f5f6453f508f6c161394e82a367d445ea6ef771fcda95a1ae266bbb36c5
C12 | sha | cl788_wayformer_ledger_stage_b/code/gpu_rehearsal_r4.py | dcb15f83fa1cf35bbef9a5e664104765625b990e588fde975dbfe38d62b42f9a
C13 | sha | cl788_wayformer_ledger_stage_b/records/package_full02_r7.py | 2e9870965f5e4c9bc945072c94331a1a2601588583b7a6b4e56f1fc61ba7efc3
```
