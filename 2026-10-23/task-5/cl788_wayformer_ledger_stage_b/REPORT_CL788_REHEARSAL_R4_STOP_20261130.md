# CL788 四窗实机演练 r4 停步报告

Tier 1 - 错判固定置换会让正式账本放行建立在未经裁定的控制结果上。保留实机回执，由负责人裁定后从相应节点恢复。
Action: none
写于 2026-11-30 11:16（台北时间）。

## 1. 第 0 步和服务器前提

补充 02 的本机 SHA-256 与用户提交值及旁置 CLAIMS 一致，末行为 RESULT: PASS。证书预算来源更正为同一台 142 的同一 MIG、未训练权重的旧测量。构建登记 r2 和其负责人签字均与放行绑定一致。补充 02 明确从第 1 步恢复 [C01][C02][C03][C04][C05]。

- 142 #169 于 10:52:49 确认 GPU 0 MIG 空闲，工作盘可用 3,379,978,080,256 B，高于 160 GB。GPU 1 上的 20261008 已完整结束 82 轮并在第 83 轮运行。最近 60 个完整的 `batch_s` 中位数为 0.398185 秒 [C06]。
- 241 的只读核对显示有两个实验室他人的 GPU 作业在程序路径以外引用 `/mnt/evo`。本账号不可见其步时。负责人当轮明确说明这两个作业不必理会，构建继续。登记文件大小及读取配置与 241 的已绑定元数据一致 [C07][C08][C30]。
- r4 的代码差异集中在 GPU 入场、运行保护及测量。非 GPU 分支与 r3 相同，代码清单的 39 个条目已逐个核对。验收计划在执行前锁摘要，4 项本机替身通过。证书计划选单进程逐动作，未安排并发对照 [C01][C24][C25][C26][C27][C33]。

## 2. 四窗真实运行与记录

| 步 | 回执 | 实际结果 |
| --- | --- | --- |
| 241 四窗缓存 [C03][C04][C09][C10][C11][C35] | 11:06:40 前置记录，#3303 运行于 11:07:06.637 至 11:08:08.147，结束记录读回成功。 | 构建 rc=0、4 窗，H5 字节身份、场景摘要与历史白名单对账通过。12 个历史与身份字段入白名单。场景 pickle 按签字规定整份读入内存，再截取历史用于缓存。读入器发出未选对象类型的提示，完成回执为 pass。 |
| 迁移、接收 [C11][C12][C13] | 241 #3304，142 #172。 | 历史归档 6,737,920 B，5 个成员。PC 中继及 142 接收的摘要核对通过。转移的是无标签缓存和回执。 |
| 标签前验收 [C14][C15][C16] | 142 #173，11:09:14.749，rc=0。 | 原覆盖与补齐各两窗。4 个 S0、124 个删除、7,409 个替换，共 7,537 个动作，子集测速名单已锁定。 |
| 固定末轮模型控制 [C17][C18][C19][C20][C21][C22] | 142 #174，11:09:41.028 至 11:09:56.957，rc=1。 | 实机成功加载 20261007 epoch 150，`float32/highest`、确定性模式。T5 重复前向 4/4 通过。固定置换 0/16 通过。状态 hold。 |
| 收尾 [C19][C22][C23] | 142 #175，11:12:24.779。 | GPU 0 MIG 已释放。20261008 仍在 GPU 1 跑第 83 轮，同 PID，最近 60 步的中位数 0.397694 秒。 |

## 3. 停步原因和可报告的实测

固定置换按原判据要求坐标差不超过 1 mm，并保持 Top-1。实机重复前向的轨迹与概率差均为 0。固定置换的 16 次坐标差全部超线，范围 **33.407–2,450.333 mm**，Top-1 改变 **0 次**。下表为各窗四次的最大值 [C18][C21][C22][C31][C32]。

| 锚点 µs | 占用非目标槽 | 动作数 | 置换最大坐标差 mm | 通过 |
| --- | ---: | ---: | ---: | ---: |
| 1620928605001142 | 31 | 3,256 | 2,450.333 | 0/4 |
| 1620928860001106 | 31 | 714 | 255.778 | 0/4 |
| 1620929130000999 | 31 | 1,706 | 458.096 | 0/4 |
| 1620929475000770 | 31 | 1,861 | 230.653 | 0/4 |

GPU 控制开始前的中位步时为 0.396078 秒，最后一次采样为 0.399629 秒。六次采样的最大相对升幅为 2.624%，未触发 10% 护栏。40 次单动作控制的前向计时合计 2.318 秒，逐批峰值 allocated 为 226.81 MiB、reserved 为 272.00 MiB。正式批 128 和证书整段吞吐、账本大小、装批差异以及访问前裁定均尚无实测。已更新 WALK 与 EVIDENCE，记下该步独立测量 [C17][C19][C22][C28][C29]。

按放行的科学停止条件与核对纪律 v4 A1/A6，演练在 `model_check` 停步。本轮未启动正式账本、证书账本或全量缓存。固定置换超线需要审查方和负责人裁定，四窗缓存与验收产物可以按现有摘要复核。真实标签未读取 [C01][C05][C18][C21][C28][C29]。

## 4. 前提、缺失和执行审计

| 角色 | 材料 | 绑定到 |
| --- | --- | --- |
| 前提 | 放行 r2、事实补充、构建登记与签字、核对纪律 | 第 1 节授权与第 3 节科学停步。 |
| 前提 | 142 #169、241 #3296–#3300 的只读范围与用户当轮说明 | 第 1 节训练、卡、盘与 241 同盘任务条件。 |
| 前提 | 241 #3303–#3304、签字记录的开始与结束追加回执、142 #172–#173 和四窗身份 | 第 2 节构建、迁移、计数与测速名单。 |
| 前提 | #174 标准输出、标准错误、GPU 前置与测量、逐窗模型回执、#175 收尾 | 第 2–3 节的实机停止节点、数值和训练读数。 |
| 工具 | r4 SHA 清单、入口差异、替身计划、代码包、只读探针、部署和步骤包装器、本机汇总和 Codex 父层扫描 | 第 1–3 节的绑定、复核与可重做记录。 |

**缺失与孤儿。** 待裁定固定置换，待交付正式与证书账本及实测、装批比较、访问前裁定接口读回和登记 (b) 的全量历史缓存与输入验收。保护线状态、缓存身份和 GPU 释放分别有回执。无孤儿事实 [C01][C14][C18][C19][C21][C22][C23][C28][C29]。

**破坏性命令扫描。** Codex 原样扫描含当前放行补充及用户对 241 排除项说明，覆盖 rollout 用户消息行 2158 至快照行 2621 的 64 次父层调用。真实两主机共 16 次日志包装器调用，另有 8 次 scp 调用用于代码包、记账回执、缓存中继和失败回执读回。写目标为两台机器的 CL788 任务目录和登记明确要求的本机访问元数据日志。未删除、停止或改动训练与他人进程。扫描后为文档汇总、提交检查和读回 [C05][C09][C10][C13][C20][C23][C30][C33][C34]。

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_RELEASE_01_CL788_REHEARSAL_r2.md | 5b0c3be9836e4b99105ddf62ed141bc6b393b99b728eef0d9f9d7ef27d9e9c3b
C02 | sha | cl788_wayformer_ledger_stage_b/SUPPLEMENT_02_CL788_REHEARSAL_FACT_CORRECTION.md | 4db695d1395a58ff67e70be3124497ba0b1f055b9c16fc214837b4a43ec6cd6b
C03 | sha | cl788_wayformer_ledger_stage_b/BUILD_REGISTRATION_CL788_WAYFORMER_DEV_CACHE_r2.md | bf5d440d84df6598ffc631d8bb7caccf670683ce4683a4363fff1bdc76402e63
C04 | sha | cl788_wayformer_ledger_stage_b/SIGNATURE_2026-11-30_1040_CL788_BUILD_REGISTRATION_r2.md | 31fb0c55588c63702eb5cdfe763ec8ead818b841ffece1505fb47929a998ecf4
C05 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C06 | sha | cl471_wayformer_training/remote/ssh142_log/0169_10.2.15.142/stdout.txt | 5d01323ad06172c66f13758f1e4944209244a204c2afff9a150777c033efe265
C07 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3299_10.4.42.241/stdout.txt | 49db67733057cd2619fcdef96e49d8566d2a92d4151dddddd2f6030314fa7a88
C08 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3300_10.4.42.241/stdout.txt | 6723607d327fe176a8849c16ecb0414ca0393c22c146807f41598e20f543012b
C09 | sha | cl788_wayformer_ledger_stage_b/records/rehearsal_r4_exec_01/rehearsal_access_log_start.json | 4667e8364e7866a789f3f385e953fcfc74b040a511c79cb568eef02691917f78
C10 | sha | cl788_wayformer_ledger_stage_b/records/rehearsal_r4_exec_01/rehearsal_access_log_end.json | ed487f9d662fb52cc2a09eec71e2460a4233c8a8041ccafef03f053bb5113531
C11 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3303_10.4.42.241/stdout.txt | b0b5cefaf7d169e26b290f22a20ef45d9ac084a0cc264dd450fa0a8ae7215796
C12 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3304_10.4.42.241/stdout.txt | 7241bb4b46278ee928eacfafd50ace6e72ddfb0c2c8fd3752530249479dbd1ea
C13 | sha | cl471_wayformer_training/remote/ssh142_log/0172_10.2.15.142/stdout.txt | 04cd049602c91bc145cfd93753846efc9291ef326d114124ab6e2e4c777ad3c9
C14 | sha | cl788_wayformer_ledger_stage_b/records/rehearsal_r4_exec_01/readback_174/INPUT_PREFLIGHT.json | 50a611b6bbc87176af16a823cd9f427ae3799240c7be0ca9bce38aefc46d29a3
C15 | sha | cl788_wayformer_ledger_stage_b/records/rehearsal_r4_exec_01/readback_174/WINDOW_COUNTS.json | ecf98a45cc1835f3000748692dc2054d13296e6387a6223444b68cebb0f222d7
C16 | sha | cl788_wayformer_ledger_stage_b/records/rehearsal_r4_exec_01/readback_174/SPEED_WINDOWS.json | ca9920d941e79f28e104138152abf2bc4cfb0b12ca55105136b69ca933bccbc3
C17 | sha | cl788_wayformer_ledger_stage_b/records/rehearsal_r4_exec_01/readback_174/model_check.gpu.before.json | d84d12045b1f71b8964f7245a562731168c04436b6781ee41929240c0d9f0ad8
C18 | sha | cl788_wayformer_ledger_stage_b/records/rehearsal_r4_exec_01/readback_174/model_check.json | 1193500afc4f9c7fea6751181585f0d5d0388508273ac4ec13833c959f3ed6a8
C19 | sha | cl788_wayformer_ledger_stage_b/records/rehearsal_r4_exec_01/readback_174/model_check.gpu.json | 18a8a9e1371e2952915fc9ddfd99cde1abd0795f52f1404981e3f05e9c82a863
C20 | sha | cl471_wayformer_training/remote/ssh142_log/0174_10.2.15.142/stdout.txt | bcf4a1a274cefaef1d744b0c08d02e6b2c3fd3b611cc1127d85fd69a914b5b51
C21 | sha | cl471_wayformer_training/remote/ssh142_log/0174_10.2.15.142/stderr.txt | f0ad0afef8386dc4dab5b161161887767d98e1201ced8b8234e9602b043b3651
C22 | sha | cl788_wayformer_ledger_stage_b/records/REHEARSAL_174_SUMMARY_RAW.txt | f1cbfd14b0c49fb07ba34eae399ed875273dce5309885a3c510501722b65ff9f
C23 | sha | cl471_wayformer_training/remote/ssh142_log/0175_10.2.15.142/stdout.txt | 3eb6f8b9249ca482c3cc9be6d4a8f13564655d94a68bb89e8d5160f50a5cfa63
C24 | sha | cl788_wayformer_ledger_stage_b/SHA256SUMS_CL788_CODE_r4.txt | 31bb652b4acc956ba15e541a3a46e3c9cb0d2c816e7341db23d63b3124896914
C25 | sha | cl788_wayformer_ledger_stage_b/records/RUN_STAGE_B_R3_TO_R4.diff | 9b84706e591679e712a2c7afbf79b09adb581d3658d889bb2289d6e7da2256b4
C26 | sha | cl788_wayformer_ledger_stage_b/records/GPU_R4_TEST_RAW.txt | 10c07b297c89fbad127ee1584ad5c697edb78cb5d6729ec3260f29e7ac633377
C27 | sha | cl788_wayformer_ledger_stage_b/ACCEPTANCE_PLAN_CL788_REHEARSAL_R4.md | 0b38a34d0655a9bf50d788fe7f685c3133c03ab60709cd3cb3549f31815ef47b
C28 | sha | cl788_wayformer_ledger_stage_b/WALK_CL788_REHEARSAL_R4_STOP_20261130.md | 640ff614a6c340b6269f108d950b78b80cc07abdc1dacdf316d05ffa62de8cfd
C29 | sha | cl788_wayformer_ledger_stage_b/EVIDENCE_CL788_REHEARSAL_R4_STOP_20261130.md | 3545d864eedcb17dbed5d9e0e35ee5a5b3a412da6e7c34b84885465274f71730
C30 | sha | cl788_wayformer_ledger_stage_b/records/REHEARSAL_R4_CODEX_SCAN.txt | c0ec97ab473fdfe4172ceb08da82f506ae3d95879b8777e878ab9d0575928e46
C31 | sha | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C32 | sha | cl779_wayformer_amendment_03_packing/AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
C33 | sha | cl788_wayformer_ledger_stage_b/records/REHEARSAL_R4_PACKAGE_RAW.txt | 92995098c208e9d92ed9eefb4aef56f22e35a46da7cb557685351c25efdbc669
C34 | sha | cl788_wayformer_ledger_stage_b/records/summarize_rehearsal_174.py | 00949f8b5ebe299ff04e493695cbfc985b76ebced411527ab2aaae021cfc27f0
C35 | sha | cl788_wayformer_ledger_stage_b/REHEARSAL_WINDOWS_CL788.json | b195fc983c699baa51929b288ad202fce57af5dc535507c5a2a664befd685053
```
