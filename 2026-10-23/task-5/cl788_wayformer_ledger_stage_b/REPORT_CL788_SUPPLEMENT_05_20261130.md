# CL788 补充 05 r2 交付

Tier 1 - 交付用于审查三颗种子的全量账本放行。阶段原始输出支持逐项复核。
Action: none
写于 2026-11-30 14:59（台北时间）。

## 完成情况

1. **四窗演练补回读通过。** 取回正式和证书账本各自的 HEADER、INDEX、COMPLETE、GPU 统计，以及装批回执、差异记录和访问前裁定，共 11 件，SHA-256 均一致。装批最大坐标差 0.022892845 mm，Top-1 翻转 0，裁定为 settled/include。142 #184 在 12:13 确认 MIG 空闲，第三颗继续在 GPU 1 训练。[C10][C11][C12]
2. **全量无标签缓存通过。** 241 先追加访问开始记录，从 12:19:47.447 到 13:07:13.318 构建 2,915 窗，结束记录绑定实际回执。封包为 4,564,572,160 B、2,916 个成员。142 的 #188 接收及 #189 `input_check` 均以 rc=0 结束。AutoBot 切点为 26 / 52，三档窗数 837 / 818 / 800。Wayformer 每颗有 2,563,170 个动作。[C13][C14][C15][C16][C17][C18][C19]
3. **两种四窗并发通过。** 在 142 的 GPU 0 MIG 上，种子 20261007 的 4、8 进程两次任务均各做 7,537 个独立批 1 前向，四个分片分别与原串行证书逐字节一致。整步实测 61.62、73.53 动作/秒。第三颗训练的中位步时最大升幅分别为 3.63% 与 3.19%，均低于 10% 护栏。14:47:22 收尾探针确认 MIG 空闲，20261008 训练已完成 88/150 epoch，正在第 89 轮。[C25][C26][C27][C61][C28]
4. **全量放行材料齐备。** r6 入场扩为三颗种子及冻结全量缓存。分窗读写及数值门沿用既有代码。r6 清单 49 项逐项 SHA-256 复核通过。更新的 WALK 和 EVIDENCE 已过 CLAIMS，包含实测、并发、磁盘、续跑方式和原始输出索引。[C29][C30][C31][C32][C33][C34][C35][C36]

四窗实测支持把 **8 进程**列为全量证书的候选。现有 r6 以串行证书计约 **113.77 GPU 小时**，含三颗正式账本。基于实测的 8 进程外推为证书 **9.68 小时/颗**，含正式账本约 **34.84 GPU 小时**。两个预算均为四窗外推，另计控制、CPU 核对、等待放行和重试。全量前向、生产并发入口及第三颗末轮绑定随下一次放行审查。[C27][C33][C01][C29]

## 第 0 步

核对补充 05 r2 的 CLAIMS、文件摘要、14 项引用和构建登记签字，复算结果一致。后续中继裁定 r2 的 CLAIMS、文件摘要及三项引用一致。四窗放行事实和登记 (b) 的前提由阶段回执支撑。补充 05 已裁定的旧本机检索事件沿用既有处置。[C01][C02][C03][C04][C05][C07][C08][C09][C11]

## 验收计划

| 步骤 | 首次执行前存档的计划 | 本次可核结果 |
| --- | --- | --- |
| 1 | 补回读和 142 状态计划。[C37] | 11 件产物与第 184 次状态读数。[C10][C11][C12] |
| 2 | 全量构建、封包、接收和输入门计划。[C38] | 241 与 142 的四步回执、实际窗口计数和重现的 AutoBot 门。[C19] |
| 3 | 四窗批 1、逐窗相同字节和训练护栏计划。[C39] | 替身的单项变化拒绝与两次实机结果。[C41][C27] |
| 4 | r6 范围及拒绝项计划。[C40] | 替身三颗种子入场、第四颗与缺项拒绝、演练顺序保持。[C31][C29][C32] |

## 中继及本机工程处置

原 SCP 下载遇到速度下降与本机文件共享锁，终止状态和部分归档已留档。之后压缩探针与分段流在连接中断处停步，保留失败输出和已收部分。网络恢复后，241 #3494 与本机的 3,594,942,464 B 前缀摘要一致。在新目录用 SFTP `reget` 补齐 969,629,696 B，整包 SHA-256 与 241 封包回执一致。上传 142 的 SCP 返回 255，#187 证实三个目的文件当时均未写入，随后用压缩 SFTP 交付同一归档与两份回执，耗时 88 秒。#188 以原接收规则独立验证整包和成员。[C42][C44][C45][C46][C47][C48][C49][C50][C51][C52][C17]

本机清单校验工具 `sha256sum.exe` 初次返回 -1073741502，未产生逐项输出。随后按同一冻结清单用 Python 标准库复核，49 项通过。[C53][C59][C32]

## 前提文件和原始输出

| 角色 | 依据与观察时间 | 支撑交付 |
| --- | --- | --- |
| 前提 | 补充 05 r2、原演练 release、已签构建登记与中继裁定。[C01][C06][C04][C05][C07] | 1–4 的授权边界及顺序。 |
| 前提 | 回读的四窗原始产物和核验清单，142 #184 的 stdout 第 1–5 行，12:13:16。[C10][C11][C12] | 第 1 项的字节身份与卡状态。 |
| 前提 | 241 #3346 stdout 第 3 行和第 42023 行，12:19:47–13:07:13。#3401 第 3–4 行，13:08:06–13:09:00。访问开始与结束各有回执。[C14][C16][C13][C15] | 第 2 项的来源与完成。 |
| 前提 | 142 #188、#189 stdout 第 4–5 行，14:36:53–14:40:37。`INPUT_PREFLIGHT.json` 与计数、测速窗已读回。[C17][C18][C20][C21][C22][C19] | 第 2 项和第 3 项的前序门。 |
| 前提 | 142 #191、#193 起动探针，#192、#194 stdout 第 5–6 行，14:41:18–14:46:52。#195 stdout 第 1–5 行，14:47:22。子进程时间与回执摘要见 GPU/RESULT 原件。[C23][C24][C25][C26][C28][C27] | 第 3 项的并发、护栏、卡释放与排期。 |
| 前提 | r6 差异、清单、替身与逐文件核验，WALK 和 EVIDENCE 的旁置 CLAIMS。[C29][C30][C31][C32][C34][C36] | 第 4 项的可复核交付。 |
| 背景 | 原演练和前次中继停步报告。[C43][C42] | 原四窗裁定与中继恢复的来源。 |
| 工具 | 本会话扫描器、全量缓存核验脚本、两组并发核验脚本、r6 清单脚本、v5 提交检查。[C55][C57][C58][C59][C60] | 复算及原始输出追踪。 |

待取得的生产前提为第三颗真实 epoch 150 检查点与全量前向的一次性放行。保护范围为标签、未来字段、服务器源归档与其他作业。实际本轮服务器写入目的地为任务新目录及已登记的构建访问记录，两次 GPU 工作都已退出。[C01][C07][C04][C28][C27]

## 破坏性命令扫描

原始底单来自本 Codex 会话，从接收补充 05 的第 3207 行至第 5001 行，共 237 个父层调用。两处进程信号命中出现在并发脚本的编辑文本，实机守卫的退出权限范围是该父进程创建的本次子进程。扫描期间发生的服务器写入由包装器原件补齐，覆盖代码包部署、241 构建及封包、142 接收与输入验收、四窗并发回执。传输失败留存部分文件并使用新本机目录。扫描截点后的变更是本机校验与交付文件。[C54][C55][C56][C42][C07][C19][C27][C59]

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_SUPPLEMENT_05_CL788_AFTER_R5_r2.md | dbcb70cf19223d0122949c58675f860a911fd3850322ac80be02256bb098bf4c
C02 | sha | cl788_wayformer_ledger_stage_b/CLAIMS_GATE_AND_SUPPLEMENT_05_CL788_AFTER_R5_r2.txt | a67d5f12263dd66055788864f0cfe65bc45409ac6487b87546b185d65242947d
C03 | sha | cl788_wayformer_ledger_stage_b/records/S05_STEP0_RAW.txt | 9ff86bd39c1b06bd68614d8dd61e802e36fc6f1a8f6c0b99a1d8f612275f09c1
C04 | sha | cl788_wayformer_ledger_stage_b/BUILD_REGISTRATION_CL788_WAYFORMER_DEV_CACHE_r2.md | bf5d440d84df6598ffc631d8bb7caccf670683ce4683a4363fff1bdc76402e63
C05 | sha | cl788_wayformer_ledger_stage_b/SIGNATURE_2026-11-30_1040_CL788_BUILD_REGISTRATION_r2.md | 31fb0c55588c63702eb5cdfe763ec8ead818b841ffece1505fb47929a998ecf4
C06 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_RELEASE_01_CL788_REHEARSAL_r2.md | 5b0c3be9836e4b99105ddf62ed141bc6b393b99b728eef0d9f9d7ef27d9e9c3b
C07 | sha | cl788_wayformer_ledger_stage_b/RULING_CL788_RELAY_LOCAL_SCP_r2.md | 249b9387b200ad23aa02fdf81af74d3ec7e124c1b85736a01379b4198e68b28c
C08 | sha | cl788_wayformer_ledger_stage_b/CLAIMS_RULING_CL788_RELAY_LOCAL_SCP_r2.txt | 2a08d1ef8704a83d114788c1335a4516410474019284e0d522f5cdeb19fa6ebb
C09 | sha | cl788_wayformer_ledger_stage_b/records/S05_RULING_R2_STEP0_RAW.txt | 93fe162592fd0716e497b2513f68588da8b3ce3390986bf72668ceebd45eb6d9
C10 | sha | cl788_wayformer_ledger_stage_b/records/S05_SCP_READBACK_RAW.txt | d8346aa5696976c93177d570dc0c1eee27a20e89d6b052f2e369b5c9bca3c7a1
C11 | sha | cl788_wayformer_ledger_stage_b/records/S05_READBACK_VERIFY_RAW.txt | 239108f5c8621603ecfd06429f25c198b7a9b2bfe8fbcd47d3859d4b47789393
C12 | sha | cl471_wayformer_training/remote/ssh142_log/0184_10.2.15.142/stdout.txt | e88290248dfb6094a76f8128605a227bea0764d30bf7ff5470183d36533419b2
C13 | sha | cl788_wayformer_ledger_stage_b/records/S05_CACHE_ACCESS_START_RAW.txt | cc19b9e8e3568d9e6f6ba1219bd17bf75706ebb6e90e77f45949a1aaf71f0472
C14 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3346_10.4.42.241/stdout.txt | 349dfbf6c527999c1909dfc275cbefda9000b41492280c741ce27672a395a6e2
C15 | sha | cl788_wayformer_ledger_stage_b/records/S05_CACHE_ACCESS_END_RAW.txt | 5534b58acfd3a6e12aa732dbaf96b7310fac0981ff5351f5b383e6f3cf836941
C16 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3401_10.4.42.241/stdout.txt | 1746623e00f6ceae700e20de007b9d445ec400a346f5784a90fc3a29c54225ed
C17 | sha | cl471_wayformer_training/remote/ssh142_log/0188_10.2.15.142/stdout.txt | bff01894280374a978d6433f254447a5d1980ef3049687b3356563749fbdd55f
C18 | sha | cl471_wayformer_training/remote/ssh142_log/0189_10.2.15.142/stdout.txt | 7a98adf21a906398bf7c476bee734bb553e88c644417f40337fb4e194cbb8f4e
C19 | sha | cl788_wayformer_ledger_stage_b/records/S05_FULL_VERIFY_RAW.txt | 19ea1e283fa37e35fbc2012ec9e2ac3cb5451cd7c9eadf6ae85105c1da404f6b
C20 | sha | cl788_wayformer_ledger_stage_b/records/s05_full_01/INPUT_PREFLIGHT.json | da21e253076a4d6e6415bf75ed3000514ae3adf9ef559cc9bf0e9484b27f16f9
C21 | sha | cl788_wayformer_ledger_stage_b/records/s05_full_01/WINDOW_COUNTS.json | e9fc17a52382ae170ced4d4b0923c1ee83a06ba627e130b4ea6fa4f4d14a856f
C22 | sha | cl788_wayformer_ledger_stage_b/records/s05_full_01/SPEED_WINDOWS.json | 3a290e5b9b2dbb20413ebce8f95c442515db4c54fdc43f1be7e614c8e2f0b30e
C23 | sha | cl471_wayformer_training/remote/ssh142_log/0191_10.2.15.142/stdout.txt | 72e2491b1ac957e77ae39f8af4bafb37a63c10363e78fb52fa28ca758fdf0904
C24 | sha | cl471_wayformer_training/remote/ssh142_log/0193_10.2.15.142/stdout.txt | 6970a55e2c6533abb1b76d28113c74f24fc2e16a675e23096adbf93815f8e8f0
C25 | sha | cl471_wayformer_training/remote/ssh142_log/0192_10.2.15.142/stdout.txt | 78e22ef1c8e84291e63ed830d118904a650fbffc2adc03791caf182b2832a825
C26 | sha | cl471_wayformer_training/remote/ssh142_log/0194_10.2.15.142/stdout.txt | 7f287211a032547057c9ed8cfbea860f6ad05b4524d2f942ec85a14d0e846d2c
C27 | sha | cl788_wayformer_ledger_stage_b/records/S05_PARALLEL_VERIFY_RAW.txt | 9e466f5f6453f508f6c161394e82a367d445ea6ef771fcda95a1ae266bbb36c5
C28 | sha | cl471_wayformer_training/remote/ssh142_log/0195_10.2.15.142/stdout.txt | 29e85964e9dc8bd5c024a06914efc5193fc9a05e5cb2a472b3134997f19ecc20
C29 | sha | cl788_wayformer_ledger_stage_b/records/RUN_STAGE_B_R5_TO_R6.diff | 69d54761f7dbb9fee734ba7794134116a065b2696ea6d65ccda9671945b5c62f
C30 | sha | cl788_wayformer_ledger_stage_b/SHA256SUMS_CL788_CODE_r6.txt | 34551f9eec3174c182845e417817951e713e6173e904177e01411bc87ce1af4a
C31 | sha | cl788_wayformer_ledger_stage_b/records/S05_R6_FIXTURE_RAW.txt | 9fc6dbb4331bd6bdd3ce51e5f9a2b54be2c150b8ceb751040bb7759e0a483eeb
C32 | sha | cl788_wayformer_ledger_stage_b/records/S05_R6_MANIFEST_VERIFY_PY_RAW.txt | f14978d935c5c4fb76da092eddc1e52e34e861486d8b2ba1c82a9827ba285d18
C33 | sha | cl788_wayformer_ledger_stage_b/WALK_CL788_SUPPLEMENT_05_20261130.md | 51b6292aa8412045477a34c1a26e1592ae848b8835963f59974d3437a9b15457
C34 | sha | cl788_wayformer_ledger_stage_b/CLAIMS_WALK_CL788_SUPPLEMENT_05_20261130.txt | ad9433c44bb551ba1be8d04f21db66d73529ad6d36f5b8f9b6976ed4c68e00f9
C35 | sha | cl788_wayformer_ledger_stage_b/EVIDENCE_CL788_SUPPLEMENT_05_20261130.md | 562cea580ac1ced511454e5c6c36f732c6c157dd2560a2e55c8f1210e7e2015a
C36 | sha | cl788_wayformer_ledger_stage_b/CLAIMS_EVIDENCE_CL788_SUPPLEMENT_05_20261130.txt | 8905ff7774cd56bb13c18fa76e1817665c885b5c693fd99d78d735805980ce0e
C37 | sha | cl788_wayformer_ledger_stage_b/ACCEPTANCE_PLAN_CL788_S05_READBACK.md | 04f26049fde399c59abdae8e3d67943c5d7360fd018e594803ac303390137ff0
C38 | sha | cl788_wayformer_ledger_stage_b/ACCEPTANCE_PLAN_CL788_S05_FULL_CACHE.md | 24954b656162eedba629ab0e15a0771529a255fc76bf6e75dcf7dfd0e91a319e
C39 | sha | cl788_wayformer_ledger_stage_b/ACCEPTANCE_PLAN_CL788_S05_PARALLEL.md | 0346f17b2cfd6ce4bfc3d407809949c4d742fe6ba2ebfdf2a53e314b3b23be6a
C40 | sha | cl788_wayformer_ledger_stage_b/ACCEPTANCE_PLAN_CL788_S05_R6.md | 631b702e975644a1ab9682d940281bbbcda4f0023035a50c08324c8096d6c85b
C41 | sha | cl788_wayformer_ledger_stage_b/records/S05_PARALLEL_FIXTURE_RAW.txt | 18d579394dbf2fbe65179e353d25a26debbeca329d4847f56af3325d99b8cd05
C42 | sha | cl788_wayformer_ledger_stage_b/REPORT_CL788_SUPPLEMENT_05_RELAY_STOP_20261130.md | 9e13b1e2aabeea007a603c75d017ed191f8fcbb15a808e355a5bc41ce91e488d
C43 | sha | cl788_wayformer_ledger_stage_b/REPORT_CL788_REHEARSAL_R5_STOP_20261130.md | 34f585b47cd28da177d33a819b05241d79c8742df848ad3f8896b84c8c930b43
C44 | sha | cl788_wayformer_ledger_stage_b/records/S05_RELAY_LOCK_RAW.txt | d7db60e42594702f8e1fd7076ebbda7dc8200f8b05050b46b6b7c4fefe02d7df
C45 | sha | cl788_wayformer_ledger_stage_b/records/S05_FULL_RELAY_RAW.txt | 1e00ae9f092245bb6a93246f4b58cfc881d02aef8387fe5dbad54109afe7143d
C46 | sha | cl788_wayformer_ledger_stage_b/records/S05_RELAY_GZIP_PROBE_RAW.txt | b9851452f7a04f7de36a67d6b13c996bfd98656f7d7067df251fdc60d48cc4b8
C47 | sha | cl788_wayformer_ledger_stage_b/records/S05_RELAY_RANGES_RAW.txt | 5571a4416208c16a7172a1a230ca7dea1228625ceee007df9ea0c4b0248f54b6
C48 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3494_10.4.42.241/stdout.txt | 6b06eaddac238d6b217b6015b805639035fcfb84aa3a3320072e1d2176f5c4d0
C49 | sha | cl788_wayformer_ledger_stage_b/records/S05_RELAY_RESUME_R3_RAW.txt | 76f1a61a9d0d111cbfe3c4209b0423f50b4156fce3f24d7287d5a87a1466bef1
C50 | sha | cl788_wayformer_ledger_stage_b/records/S05_RELAY_UPLOAD_R3_RAW.txt | 7e8bab588fcdca8ebb85c4f621334263b13811af417a68fe0e5255956597bca3
C51 | sha | cl471_wayformer_training/remote/ssh142_log/0187_10.2.15.142/stdout.txt | a79f3add9d57c4f982e8d4a0f6e3c213abd2500fc9657e4772bc146315a59c0d
C52 | sha | cl788_wayformer_ledger_stage_b/records/S05_RELAY_UPLOAD_142_R2_RAW.txt | 4ec0fde01e7b1c097682da4d7cb7aa57aac88a6221ae460189643c9e61c33f2a
C53 | sha | cl788_wayformer_ledger_stage_b/records/S05_R6_MANIFEST_VERIFY_RAW.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C54 | sha | cl788_wayformer_ledger_stage_b/records/S05_FINAL_CODEX_SCAN.txt | 0f70c22e821edcde29527472e7481ea46a2755ae2196ce57a9814fe083479291
C55 | sha | cl788_wayformer_ledger_stage_b/records/scan_cl788_s05.py | f7125a99c41ea103fd961a3334760387934e8c507eb4454e41aab9cdb50f0c90
C56 | sha | cl788_wayformer_ledger_stage_b/records/parallel_certificate_s05.py | 177d26f6ede239287c5e6bc2467cf3b28110ab0840d75525010512e1be80060f
C57 | sha | cl788_wayformer_ledger_stage_b/records/verify_full_cache_s05.py | 4a5dca742b3d70176c7b4304c17bf6e5334d5bff3195949b9ef503442c25b822
C58 | sha | cl788_wayformer_ledger_stage_b/records/read_parallel_s05.py | ac863d59c0b6d01c6418f06b15ecd23ad891981e8ebb89eaacdcdce403b64e25
C59 | sha | cl788_wayformer_ledger_stage_b/records/verify_r6_manifest_s05.py | 73f3e9fec9054c4004c5e1f55d68c01d841be91edb8457c1ed37038d68daa2a2
C60 | sha | cl801_reviewer_tools_v5/commit_gate.py | 755a908666bc260db8b5b671214490df46deae168bb4dd71fc0b791985360489
C61 | output | cl788_wayformer_ledger_stage_b/records/S05_PARALLEL_VERIFY_RAW.txt | regex comparison counts and decision observed=\(7537, True\) | exactly 2
```
