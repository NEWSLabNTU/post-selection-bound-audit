# CL788 逐颗执行器的 MIG 环境修正

Tier 2 - 只替换等待正式终态的本任务执行器。证书步骤按实际分窗产物、卡与护栏准入。
Action: none
写于 2026-11-30 16:06（台北时间）。

这是 15:55 启动记录之后的状态修正。#208 在 16:01:55 观察到执行器的 `CUDA_VISIBLE_DEVICES` 缺失，且首颗正式终态和证书启动均未出现。r7 的父进程会在入场时检查这一变量，因此应当在后序开始前完成绑定。[C01][C02][C06][C07][C05][C03]

#209 在 16:04:02 确认原等待进程的身份及子进程为空，仅替换该等待进程。相同的执行器、放行与 r7 摘要已写入补绑回执。#210 在 16:04:53 从新进程核对 MIG 变量，原 r6 正式进程继续，已写出 639 / 2,915 窗，对应 1,019,503 / 2,563,170 个动作，约 39.8%。第三颗已完成 90 轮并继续训练。[C09][C08][C10][C11][C12]

## 第 0 步和验收

放行的已核字节与原执行器摘要作为本次替换输入。信号前复核原启动、PID、命令、子进程与未启动证书的状态。替换后以实际进程的 MIG 变量和正在继续的正式过程验收。若身份或阶段不同，脚本停止替换。[C03][C04][C12][C09][C06][C08][C10]

## 前提与原始输出

| 角色 | 依据 | 用途 |
| --- | --- | --- |
| 前提 | #208、#209、#210 的已存原始输出。[C06][C08][C10] | 缺失、替换、补绑及原正式运行的实机证据。 |
| 工具 | 进程身份探针、精确替换脚本及修订后进度探针。[C07][C09][C11] | 范围、状态与进程验证。 |
| 背景 | 首份启动记录及正式/证书放行。[C01][C03] | 交接次序与护栏。 |

#209 的脚本只对本任务原等待执行器发一次 SIGTERM，以确认的进程描述符绑定目标。新的等待进程写独立启动和输出文件。正式、证书和训练的实际状态由各自回执提供。[C09][C08][C10]

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/REPORT_CL788_FULL02_LAUNCH_20261130.md | 0659ef1958e6d8aefd5413dc667ca1d6fd8afec4eb455d1fde5731d033351906
C02 | sha | cl788_wayformer_ledger_stage_b/CLAIMS_REPORT_CL788_FULL02_LAUNCH_20261130.txt | 1d80d17379e3791c86223e572a6b298d2442a2778aa991137d861e1c5f636aae
C03 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_RELEASE_02_CL788_FULL_LEDGER_r2.md | a6d99fd06f59576369560f2874e664c88b6cfb98003d562f4a742898f4e14dea
C04 | sha | cl788_wayformer_ledger_stage_b/records/FULL02_STEP0_RAW.txt | 366f28aeac880c52677ac588fe37f36f9acb5784f33707322bebc1bf4fd4bd52
C05 | sha | cl788_wayformer_ledger_stage_b/code/gpu_rehearsal_r4.py | dcb15f83fa1cf35bbef9a5e664104765625b990e588fde975dbfe38d62b42f9a
C06 | sha | cl788_wayformer_ledger_stage_b/records/FULL02_SEQUENCE_ENV_RAW.txt | d5e114adccaf050c3ec5b788bc5ff3cbe402aa2d604735be2072e8bcc4dbb707
C07 | sha | cl788_wayformer_ledger_stage_b/records/probe_full02_sequence_env_142.sh | 7f4cc40706bad3e776ad9e835755a302403c5529f383636cd4c479ede483eb59
C08 | sha | cl788_wayformer_ledger_stage_b/records/FULL02_SEQUENCE_ENV_REBIND_RAW.txt | 8512cc72e613355886b4db5ae921ae141a67b434b6fb62ad7d07f49641e00381
C09 | sha | cl788_wayformer_ledger_stage_b/records/rebind_full02_sequence_142.sh | 5949d5b1e8dc711d7aa1afb10eb56aad093ea65d5798bba863ceeacc9ef7e448
C10 | sha | cl788_wayformer_ledger_stage_b/records/FULL02_PROGRESS_03_RAW.txt | ee02c83b9493b6f54811f651bb252173fb33c672a6619793ed9c1ba9a4573cb1
C11 | sha | cl788_wayformer_ledger_stage_b/records/probe_full02_progress_142_r2.sh | a0324071fbb050fee99edb7779e7caded7acbfbde2eddfbd9098f5f6e5c10d33
C12 | sha | cl788_wayformer_ledger_stage_b/records/coordinate_full02.py | 237d592108b0317edeec2b768e895b8c46062726567ba118974888782650f518
```
