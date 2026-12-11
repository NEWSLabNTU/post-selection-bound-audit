# CL788 EVIDENCE · 补充 05 实机与放行证据

Tier 2 - 缓存验收与四窗证书决定下一次审查的入场依据。全量三颗的前向证据由对应放行产生。
Action: none
写于 2026-11-30 14:55（台北时间）。

本稿更新原 EVIDENCE。证据的时间均为台北时间。原始输出的文件摘要在文末固定。[C01][C02]

| 性质 | 已取得的证据 | 后续产生时点与检查 |
| --- | --- | --- |
| 原四窗两账本与裁定身份 | 取回正式、证书各自的 HEADER、INDEX、COMPLETE 和 GPU 逐批统计，另取回装批回执、差异与 access_check，合计 11 件。`S05_READBACK_VERIFY_RAW.txt` 逐项给出实际/预期摘要。两账本各 7,537 动作。装批最大坐标差 0.022892845 mm，Top-1 翻转 0，回执 `ready`，访问前裁定 `settled/include`。[C05][C06][C03] | 全量按种子、缓存、模型控制、两份账本与比较回执重新绑定。四窗固定置换的 hold 和审查裁定保留原件。 |
| 演练后的首次收尾 | 142 #184 在 12:13:16 读取指定 GPU 0 MIG，确认空闲。第三颗在 GPU 1，已完成 84 epoch，正在 epoch 85。最近 60 个完整 batch 的 `batch_s` 中位数 0.3877568 s。[C07] | 后续 GPU 起动使用该次新快照、训练占用和基线。 |
| 全量缓存的登记、打开、关闭 | 先写 12:19:15 的全量访问开始记录，241 #3346 的缓存构建于 12:19:47.447–13:07:13.318，rc=0，2,915 窗、12 个登记历史字段。结束记录绑定同一缓存回执。[C08][C09][C10][C12][C11] | 登记、签字、H5 字节身份、范围、字段、投影、开始与关闭回执随归档索引保留。 |
| 封包、中继和接收 | 241 #3401 写出 4,564,572,160 B 的 tar。241 #3494 给出与新续传目录一致的 3,594,942,464 B 前缀摘要。完整归档 SHA-256 与封包回执一致。142 #188 于 14:37:06.597 接收结束，2,916 成员及接收和发送回执一致。[C13][C14][C15][C16][C18][C20][C17][C52] | 全量运行绑定验收后的缓存 INDEX，按窗口核对分片。 |
| 142 全量输入验收 | #189 在 14:40:37.347 通过。冻结清单共 2,915 窗，2,132 原有、783 新增。AutoBot type-7 切点 26 / 52，三档 837 / 818 / 800。Wayformer 正 L 切点 19 / 44，三档 655 / 636 / 624，L=0 为 1,000 窗。100 个固定测速窗另存。每颗应执行 2,563,170 动作，含 2,915 个 S0、75,574 个删除、2,484,681 个替换。[C19][C20][C21][C22][C23][C46][C47] | 上述全量验收作为生产请求的前序。冻结的测速键身份及顺序，在控制阶段同缓存对账。 |
| 四窗均维持批 1，组装字节与串行一致 | 142 #192 运行 4 个独立 PID，#194 运行 8 个。逐回读 `PLAN.json`、`RESULT.json`、`GPU.json`，均和实机日志摘要一致。两次各做 7,537 次批 1，两组均 4/4 窗匹配串行 SHA-256。并发实际前向重叠 107.557 / 70.892 s。串行对照 INDEX 摘要是 `5a2ef077902182696c7946da886d517f9cc0b94ccb06085c98b6e276a415d749`。[C24][C25][C26][C48][C49][C27][C28][C29][C30][C06][C53] | 留存四窗原始字节等价证据。生产方案需要绑定其实际入口，及分窗完成、比较和续跑结果。 |
| 训练保护与 GPU 回收 | #191 / #193 起动前确认 MIG 空闲且 20261008 在 GPU 1。父进程重新取 60 行基线。4 进程基线 0.391370 s，61 次监测，最大升幅 3.63%。8 进程基线 0.392179 s，51 次监测，最大升幅 3.19%。#195 在 14:47:22.595 确认 MIG 已释放，训练已完成 88 epoch，正在 epoch 89，最近 60 步中位数 0.394606 s。[C33][C34][C31][C32][C26][C35] | 每次起动按本次占用、训练状态和基线采集，仍在训练时适用 10% 护栏。 |
| r6 范围与恢复 | 新入口和差异只涉及全量范围与控制选窗。替身接受三颗登记种子，对第四颗、缺第三颗单独绑定、缺一窗及演练顺序改动按验收计划拒绝。r6 清单 49 项逐项复核通过。分窗恢复沿用已验证头、输入与预测分片的路径。[C36][C37][C38][C39][C50][C40][C41][C51] | 20261008 真实 epoch 150 检查点及新请求的放行待交。实际恢复时核对旧退出、目标目录、同一输入、头与复制分片摘要。 |
| 预算的计时和存储口径 | r5 回读提供正式及串行证书的逐批数据，实机并发汇总提供 4 和 8 进程墙钟吞吐，`S05_SCHEDULE_ESTIMATE` 用实际全量动作数和实测四窗体积外推。142 14:47:22 可用 3,335,215,575,040 B，对照 160 GB 工作余量。[C06][C26][C35][C04] | 在全量入口开跑前另核本次可用空间、保留副本与预计日程，之后按实跑回执替换外推。 |

核对脚本包括 `verify_full_cache_s05.py`、`parallel_certificate_s05.py`、`read_parallel_s05.py`、`verify_r6_manifest_s05.py`。完整科学访问仍以注册条款和对应证据为准，包括全量装批调查与裁定、F3 和下游比较的适用门。[C42][C43][C44][C45][C02][C04]

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_SUPPLEMENT_05_CL788_AFTER_R5_r2.md | dbcb70cf19223d0122949c58675f860a911fd3850322ac80be02256bb098bf4c
C02 | sha | cl788_wayformer_ledger_stage_b/EVIDENCE_CL788_DRAFT.md | a9203f6187b92052cbf8405adb9944515a656f7edb8b2823298f1c3c084fa65e
C03 | sha | cl788_wayformer_ledger_stage_b/REPORT_CL788_REHEARSAL_R5_STOP_20261130.md | 34f585b47cd28da177d33a819b05241d79c8742df848ad3f8896b84c8c930b43
C04 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_RELEASE_01_CL788_REHEARSAL_r2.md | 5b0c3be9836e4b99105ddf62ed141bc6b393b99b728eef0d9f9d7ef27d9e9c3b
C05 | sha | cl788_wayformer_ledger_stage_b/records/S05_SCP_READBACK_RAW.txt | d8346aa5696976c93177d570dc0c1eee27a20e89d6b052f2e369b5c9bca3c7a1
C06 | sha | cl788_wayformer_ledger_stage_b/records/S05_READBACK_VERIFY_RAW.txt | 239108f5c8621603ecfd06429f25c198b7a9b2bfe8fbcd47d3859d4b47789393
C07 | sha | cl471_wayformer_training/remote/ssh142_log/0184_10.2.15.142/stdout.txt | e88290248dfb6094a76f8128605a227bea0764d30bf7ff5470183d36533419b2
C08 | sha | cl788_wayformer_ledger_stage_b/BUILD_REGISTRATION_CL788_WAYFORMER_DEV_CACHE_r2.md | bf5d440d84df6598ffc631d8bb7caccf670683ce4683a4363fff1bdc76402e63
C09 | sha | cl788_wayformer_ledger_stage_b/SIGNATURE_2026-11-30_1040_CL788_BUILD_REGISTRATION_r2.md | 31fb0c55588c63702eb5cdfe763ec8ead818b841ffece1505fb47929a998ecf4
C10 | sha | cl788_wayformer_ledger_stage_b/records/S05_CACHE_ACCESS_START_RAW.txt | cc19b9e8e3568d9e6f6ba1219bd17bf75706ebb6e90e77f45949a1aaf71f0472
C11 | sha | cl788_wayformer_ledger_stage_b/records/S05_CACHE_ACCESS_END_RAW.txt | 5534b58acfd3a6e12aa732dbaf96b7310fac0981ff5351f5b383e6f3cf836941
C12 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3346_10.4.42.241/stdout.txt | 349dfbf6c527999c1909dfc275cbefda9000b41492280c741ce27672a395a6e2
C13 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3401_10.4.42.241/stdout.txt | 1746623e00f6ceae700e20de007b9d445ec400a346f5784a90fc3a29c54225ed
C14 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3494_10.4.42.241/stdout.txt | 6b06eaddac238d6b217b6015b805639035fcfb84aa3a3320072e1d2176f5c4d0
C15 | sha | cl788_wayformer_ledger_stage_b/records/S05_RELAY_RESUME_R3_RAW.txt | 76f1a61a9d0d111cbfe3c4209b0423f50b4156fce3f24d7287d5a87a1466bef1
C16 | sha | cl788_wayformer_ledger_stage_b/records/S05_RELAY_UPLOAD_142_R2_RAW.txt | 4ec0fde01e7b1c097682da4d7cb7aa57aac88a6221ae460189643c9e61c33f2a
C17 | sha | cl788_wayformer_ledger_stage_b/records/s05_full_01/history_cache.receipt.json | a6fff1c97bc58f37283d301a371b8d922f73e3456b803f881b66121bb6ba45ec
C18 | sha | cl471_wayformer_training/remote/ssh142_log/0188_10.2.15.142/stdout.txt | bff01894280374a978d6433f254447a5d1980ef3049687b3356563749fbdd55f
C19 | sha | cl471_wayformer_training/remote/ssh142_log/0189_10.2.15.142/stdout.txt | 7a98adf21a906398bf7c476bee734bb553e88c644417f40337fb4e194cbb8f4e
C20 | sha | cl788_wayformer_ledger_stage_b/records/S05_FULL_VERIFY_RAW.txt | 19ea1e283fa37e35fbc2012ec9e2ac3cb5451cd7c9eadf6ae85105c1da404f6b
C21 | sha | cl788_wayformer_ledger_stage_b/records/s05_full_01/INPUT_PREFLIGHT.json | da21e253076a4d6e6415bf75ed3000514ae3adf9ef559cc9bf0e9484b27f16f9
C22 | sha | cl788_wayformer_ledger_stage_b/records/s05_full_01/WINDOW_COUNTS.json | e9fc17a52382ae170ced4d4b0923c1ee83a06ba627e130b4ea6fa4f4d14a856f
C23 | sha | cl788_wayformer_ledger_stage_b/records/s05_full_01/SPEED_WINDOWS.json | 3a290e5b9b2dbb20413ebce8f95c442515db4c54fdc43f1be7e614c8e2f0b30e
C24 | sha | cl471_wayformer_training/remote/ssh142_log/0192_10.2.15.142/stdout.txt | 78e22ef1c8e84291e63ed830d118904a650fbffc2adc03791caf182b2832a825
C25 | sha | cl471_wayformer_training/remote/ssh142_log/0194_10.2.15.142/stdout.txt | 7f287211a032547057c9ed8cfbea860f6ad05b4524d2f942ec85a14d0e846d2c
C26 | sha | cl788_wayformer_ledger_stage_b/records/S05_PARALLEL_VERIFY_RAW.txt | 9e466f5f6453f508f6c161394e82a367d445ea6ef771fcda95a1ae266bbb36c5
C27 | sha | cl788_wayformer_ledger_stage_b/records/s05_parallel_actual/workers_4/PLAN.json | ccde26f8caffd36385d9c762f1f4596a1be58a1fc8aecc999f8eab01e84e25ad
C28 | sha | cl788_wayformer_ledger_stage_b/records/s05_parallel_actual/workers_8/PLAN.json | c1596d5389d474aabd2a360a804b2f7ef29db94d59b36a0a16a5266acf7c44b7
C29 | sha | cl788_wayformer_ledger_stage_b/records/s05_parallel_actual/workers_4/RESULT.json | 588f67845a36e668702ab02a462839483feac148de10ba241b1b47880710223b
C30 | sha | cl788_wayformer_ledger_stage_b/records/s05_parallel_actual/workers_8/RESULT.json | efcb2ba064edac03126c3f212d41518933e0b8c538627eb46d9bb5a8526f73a2
C31 | sha | cl788_wayformer_ledger_stage_b/records/s05_parallel_actual/workers_4/GPU.json | 040d319dab8767e9b6b002d0b63aa4e88b22d173acd2555f2ad6db3c14d89e37
C32 | sha | cl788_wayformer_ledger_stage_b/records/s05_parallel_actual/workers_8/GPU.json | 5f910698a0769d714356909edbf059c89162f703cc0344482353fbe0e7a0f26b
C33 | sha | cl471_wayformer_training/remote/ssh142_log/0191_10.2.15.142/stdout.txt | 72e2491b1ac957e77ae39f8af4bafb37a63c10363e78fb52fa28ca758fdf0904
C34 | sha | cl471_wayformer_training/remote/ssh142_log/0193_10.2.15.142/stdout.txt | 6970a55e2c6533abb1b76d28113c74f24fc2e16a675e23096adbf93815f8e8f0
C35 | sha | cl471_wayformer_training/remote/ssh142_log/0195_10.2.15.142/stdout.txt | 29e85964e9dc8bd5c024a06914efc5193fc9a05e5cb2a472b3134997f19ecc20
C36 | sha | cl788_wayformer_ledger_stage_b/records/RUN_STAGE_B_R5_TO_R6.diff | 69d54761f7dbb9fee734ba7794134116a065b2696ea6d65ccda9671945b5c62f
C37 | sha | cl788_wayformer_ledger_stage_b/records/S05_R6_FIXTURE_RAW.txt | 9fc6dbb4331bd6bdd3ce51e5f9a2b54be2c150b8ceb751040bb7759e0a483eeb
C38 | sha | cl788_wayformer_ledger_stage_b/SHA256SUMS_CL788_CODE_r6.txt | 34551f9eec3174c182845e417817951e713e6173e904177e01411bc87ce1af4a
C39 | sha | cl788_wayformer_ledger_stage_b/records/S05_R6_MANIFEST_VERIFY_PY_RAW.txt | f14978d935c5c4fb76da092eddc1e52e34e861486d8b2ba1c82a9827ba285d18
C40 | sha | cl788_wayformer_ledger_stage_b/code/production_ledger_r6.py | dcfb0157d67b7987fcac7b2269bc6ea279c29220bff9163b76a737eb34e627d9
C41 | sha | cl788_wayformer_ledger_stage_b/code/production_ledger_r3.py | cb85c04489580020ed126d394621ccf44ec790d2840f1192822aab9d6e8ed7a6
C42 | sha | cl788_wayformer_ledger_stage_b/records/verify_full_cache_s05.py | 4a5dca742b3d70176c7b4304c17bf6e5334d5bff3195949b9ef503442c25b822
C43 | sha | cl788_wayformer_ledger_stage_b/records/parallel_certificate_s05.py | 177d26f6ede239287c5e6bc2467cf3b28110ab0840d75525010512e1be80060f
C44 | sha | cl788_wayformer_ledger_stage_b/records/read_parallel_s05.py | ac863d59c0b6d01c6418f06b15ecd23ad891981e8ebb89eaacdcdce403b64e25
C45 | sha | cl788_wayformer_ledger_stage_b/records/verify_r6_manifest_s05.py | 73f3e9fec9054c4004c5e1f55d68c01d841be91edb8457c1ed37038d68daa2a2
C46 | output | cl788_wayformer_ledger_stage_b/records/S05_FULL_VERIFY_RAW.txt | regex AutoBot type-7 cuts observed | exactly 1
C47 | output | cl788_wayformer_ledger_stage_b/records/S05_FULL_VERIFY_RAW.txt | regex AutoBot positive L membership observed | exactly 1
C48 | output | cl788_wayformer_ledger_stage_b/records/S05_PARALLEL_VERIFY_RAW.txt | regex actual GPU workers observed=\('pass', 4, 4 | exactly 1
C49 | output | cl788_wayformer_ledger_stage_b/records/S05_PARALLEL_VERIFY_RAW.txt | regex actual GPU workers observed=\('pass', 8, 8 | exactly 1
C50 | output | cl788_wayformer_ledger_stage_b/records/S05_R6_MANIFEST_VERIFY_PY_RAW.txt | regex R6_MANIFEST_PASS files=49 | exactly 1
C51 | output | cl788_wayformer_ledger_stage_b/records/S05_R6_FIXTURE_RAW.txt | regex fourth seed observed=production is restricted to the three registered seeds | exactly 1
C52 | output | cl788_wayformer_ledger_stage_b/records/S05_RELAY_RESUME_R3_RAW.txt | regex retrieved archive SHA-256 observed=5f84d423b47fcf78354fec103494bbc4a18dc114035d66f04941a6e4bb26a18d expected=5f84d423b47fcf78354fec103494bbc4a18dc114035d66f04941a6e4bb26a18d | exactly 1
C53 | sha | cl788_wayformer_ledger_stage_b/records/rehearsal_r5_exec_01/certificate/INDEX.json | 5a2ef077902182696c7946da886d517f9cc0b94ccb06085c98b6e276a415d749
```
