# CL788 证书 20261006 r7 a01 护栏停步报告

Tier 2 - 错判护栏或休止分片会使证书续跑在错误的输入或资源条件上开始。保留原停止回执和分片，恢复由另行放行的入口接手。
Action: none
2026-11-30，台北时间。按 CL807 r4 补充 03 第 3 节从 142 只读核对。[C01][C02]

## 0 第 0 步

收到的补充 03 SHA-256 与本机文件、最终 CLAIMS 回执相同，末行为 `RESULT: PASS`。旧回执的摘要不同。补充 03 引用的 CL807 停步报告及第 232 号 818 窗快照可复核，本次读回补上证书实际停止时刻和触发读数。[C01][C03][C04][C05]

## 1 证书停止和触发步时

1. 142 的 `certificate_r7_a01/terminal.json` 记录 20261006 证书在 **20:11:50.202** 停止。该回执绑定 a01、PID 3054059 及同一启动收据。第 242 号调用于 22:17:21.719 按服务器时钟完成计时读回。原停止原因为训练中位步时超过启动前基线的 110%。[C06][C07][C08]
2. `parallel.gpu.before.json` 和 `parallel.gpu.json` 的 60 批基线相同，为 **0.394571570 秒/批**，110% 停止线为 **0.434028727 秒/批**。20:11:48.821 的 60 批中位数是 **0.434104114 秒/批**，升幅 **10.0191%**。护栏回执写为 hold，八个证书子进程的退出码均为 −15。检查时原命令与这八个进程号均无匹配。[C06][C09]
3. 再核 CL807 原 CPU 作业的服务器进程启动时刻为 **21:33:12**，与第 227 号本机发起时刻一致。证书停止比它早 **81 分 21.798 秒**。CL807 的 CPU 作业当时尚未启动。22:12:14 只读快照中的 96.6% 是 CL807 Python 进程到该快照为止的平均 CPU 使用率，不能用于推断之前的证书停步原因。[C06][C10][C11]

## 2 已提交证书窗的续跑核对

4. 第 242 号调用在 `certificate_r7_a01/ledger` 找到 **818 份逐窗回执和 818 份分片**，全部逐窗配对。全量计划为 2,915 窗，余 2,097 窗。目录当前没有 `INDEX.json` 与 `COMPLETE.json`，第 242 号原始输出保存了这两项存在性检查。[C06][C12]
5. 预先记录校验脚本摘要后，在 CPU 环境调用登记的 `production_ledger_r3.verify_previous`。共 **818/818** 窗通过 header、窗身份、动作及批切分、从缓存重算输入摘要、分片 SHA-256 和预测数组检查。覆盖 **1,223,650 个动作**、8,842,723,124 B 分片，核对前后的候选文件集与停止回执一致。结论为这 818 窗具备原校验器要求的续跑输入。证书恢复由负责人另行把关。[C13][C14][C06][C15]

## 3 CL807 训练护栏

6. 使用原训练计时文件的 `end_s`（写入器的 `time.perf_counter`）转为 142 墙钟。旧快照和此次尾部的文件修改时刻交叉核对，最大换算残差约 7.2 毫秒。启动边界预留 75 毫秒并排除一条边界行。启动前选取的 60 批是第 100 epoch 的 526–585 批，末批于 **21:33:11.590** 结束，基线 **0.394795446 秒/批**，停止线 **0.434274991 秒/批**。原作业的代码与回执保留，该基线用于补充 03 的独立比较。[C16][C17][C18][C19]
7. 截至 22:21:11，第 243 号调用核对启动后 7,029 个完整的 60 批滚动窗口，最高中位数 **0.402896950 秒/批（+2.052%）**，最新为 **0.395468860 秒/批（+0.171%）**。低于 10% 停止线。原 CPU 作业当时尚无退出回执，继续等待同一作业的全量回执。五窗演练回执单列。[C19][C20][C21][C22]

## 4 前提与会话范围

| 角色 | 支撑的事项与证据 |
| --- | --- |
| 前提 | 第 0 步的补充 03、同摘要通过回执及旧范围停步。[C01][C03][C04] |
| 前提 | 第 1 至 5 项的第 239 和 242 号原始输出、证书停止、前后基线回执和逐窗检查脚本。[C11][C06][C14][C13][C08] |
| 前提 | 第 6 至 7 项的第 240、241、243 号原始输出与计时校验器。[C16][C18][C19][C17] |
| 背景 | CL807 r4、五窗证据与早期排期快照。[C23][C22][C05] |
| 工具 | 本机 Codex 会话扫描。[C24][C25] |

扫描覆盖补充 03 用户消息第 8211 行至第 243 号输出的第 8422 行，共 27 次父层工具调用。七处进程变动词法命中及六处删除移动命中全部来自扫描器的规则文本。另有三处重定向、五处检索和十四处写入编辑命中。检索限于任务文件、补充 03 放行的本会话 CL788 代码目录、点名文件以及证书自身的停止和账本记录。第 239–243 号调用逐项对照原始回执，为证书与训练的只读检查。报告与提交检查在本机完成。[C24][C25][C08][C21]

```claims
C01 | sha | cl807_wayformer_noise_production/SUPPLEMENT_03_CL807_r4_SCOPE_AND_RESUME.md | 43d48dd0a5c11eceb9f7cd39a775a4370c2d5bfcb6252f347d8aa3ece0831915
C02 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | cl807_wayformer_noise_production/CLAIMS_SUPPLEMENT_03_CL807_r4_SCOPE_AND_RESUME.txt | 5254e8a52363a2fe7e6117664562eb49e5fd6be6cf282f4c0789caca32ea9288
C04 | sha | cl807_wayformer_noise_production/REPORT_CL807_SCOPE_STOP_20261130_r3.md | 9bb2dbcce6e96624f4fd0a8566d3aca30f064586cc1359a954061f96231c0e3e
C05 | sha | cl807_wayformer_noise_production/records/CL807_SCHEDULE_R2_142_RAW.txt | 8351032e2024e36694b2398600fb19fc40cd55b74f4793facc1feab22d78bff4
C06 | sha | cl807_wayformer_noise_production/records/CL788_S3_CERTIFICATE_RESUME_142_RAW.txt | 61233a80fd0fa2f43137148d36d7d395480e2f432d67153ebda3d55738222d11
C07 | output | cl807_wayformer_noise_production/records/CL788_S3_CERTIFICATE_RESUME_142_RAW.txt | regex ^CL788_S3_CERT_STOP_CLOCK .*"stop_before_cpu_s": 4881\.798 | exactly 1
C08 | sha | cl471_wayformer_training/remote/ssh142_log/0242_10.2.15.142/meta.json | 6109d73c69d5a6f2ba1cafde8020bd5974a822cd074a4de11ab033f2a78f3f91
C09 | output | cl807_wayformer_noise_production/records/CL788_S3_CERTIFICATE_RESUME_142_RAW.txt | regex ^CL788_S3_CERT_GUARD_TRIGGER .*"measured_ratio": 1\.100191060690383 | exactly 1
C10 | sha | cl471_wayformer_training/remote/ssh142_log/0227_10.2.15.142/meta.json | 489d7e51983e03c17d795ed5b1de4361fcd371567c018c968f51786e01fb8e4c
C11 | sha | cl807_wayformer_noise_production/records/CL807_S3_INITIAL_142_RAW.txt | cdcb566203e77bce9bc0fa7940b85a351ae7551bb799cd1e8e8fff57accf2131
C12 | output | cl807_wayformer_noise_production/records/CL788_S3_CERTIFICATE_RESUME_142_RAW.txt | regex ^CL788_S3_CERT_RESUME_INPUT .*"committed_receipts": 818 | exactly 1
C13 | sha | cl788_wayformer_ledger_stage_b/code/production_ledger_r3.py | cb85c04489580020ed126d394621ccf44ec790d2840f1192822aab9d6e8ed7a6
C14 | sha | cl807_wayformer_noise_production/records/read_cl788_s3_certificate_142.sh | 72d61c494f5e7adb36bd779405ba4abe39f1855297d2d6b16859b9801f04ac28
C15 | output | cl807_wayformer_noise_production/records/CL788_S3_CERTIFICATE_RESUME_142_RAW.txt | regex ^CL788_S3_CERT_RESUME_PASS .*"checked": 818, "checked_shard_bytes": 8842723124 | exactly 1
C16 | sha | cl807_wayformer_noise_production/records/CL807_S3_TIMING_CONTEXT_142_RAW.txt | b5c9862241c689449d9cdfcd3781ce201c57834986dc825d520dbd5bf88047ea
C17 | sha | cl807_wayformer_noise_production/records/read_cl807_s3_training_guard_142.sh | 58878fc08f07244273da5a919c935a3a72747c317186e25a41155dafe90acc75
C18 | sha | cl807_wayformer_noise_production/records/CL807_S3_TRAIN_GUARD_01_RAW.txt | a5d63933156bd438c9995ae10e294a9ca9d89f026d555013bae23cdaf2f6a25f
C19 | sha | cl807_wayformer_noise_production/records/CL807_S3_TRAIN_GUARD_02_RAW.txt | 97409960c749366c617a8ddfcc0b3159a19a1d46e360236a8f3e1bf8b3656477
C20 | output | cl807_wayformer_noise_production/records/CL807_S3_TRAIN_GUARD_02_RAW.txt | regex ^CL807_S3_GUARD_RESULT .*"full_windows": 7029, .*"peak_exceeded": false | exactly 1
C21 | sha | cl471_wayformer_training/remote/ssh142_log/0243_10.2.15.142/meta.json | 1f97968b6c2379961620eb7c72ab3f28307dceeb1d202df6efe36e56a481643e
C22 | sha | cl807_wayformer_noise_production/records/CL807_CPU_RECEIPTS_142_RAW.txt | 16f679d093fbbf765fe91a9e9ab32b561c0716fe86a9a2cf14ba3116bf344388
C23 | sha | cl807_wayformer_noise_production/DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r4.md | 143778a5fafe028377aaa36e15b9494dffb70c3f5a6f35d28684c12e6513c2c0
C24 | sha | cl807_wayformer_noise_production/records/CL807_S3_CERTIFICATE_SCAN_RAW.txt | 8db6f49201b582db26d4a5244d245c01fe910264bfd880cec2c967fea9ad2825
C25 | sha | cl807_wayformer_noise_production/records/scan_cl807_s3.py | e0a48e8946b3a93212b0e0d0a10bcd87a3bdd5913795e5af137158f3ed880cf4
```
