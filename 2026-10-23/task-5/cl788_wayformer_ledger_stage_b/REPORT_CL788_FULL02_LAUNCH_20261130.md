# CL788 全量账本启动记录

Tier 2 - 已启动的步骤占用 142 的指定 GPU 与磁盘。训练护栏和终态回执控制后序。
Action: none
写于 2026-11-30 15:57（台北时间）。

## 1 当前进度

20261006 的模型检查和正式账本于 15:30:58 交给 142。#201 确认 100 窗 T5 重复门通过。r6 的控制步骤保留固定置换 hold 和原始返回码 1，经完整控制记录验证后进入正式账本。模型检查期间实测第三颗中位步时最大升幅约 0.88%。15:55:10 的 #207 读数为 500 / 2,915 窗，按窗对应 716,503 / 2,563,170 个动作，约 **28.0%**。正式进程与逐颗执行器均在线。20261008 训练已完成 90 轮，处于 running。[C05][C06][C07][C01][C09]

15:52:40 至 15:55:10，已写窗对应的动作数从 638,242 到 716,503，约 522 动作/秒。以这个区间的吞吐外推，首颗正式账本约在 16:54 完成。实际终态以分窗与 COMPLETE 回执为准。[C08][C07]

## 2 放行依据及已安装路径

第 0 步复核放行 SHA-256、旁置 CLAIMS、14 条来源、49 项 r6 清单与上一次全量输入和并发证据。142 #196 核对指定 MIG 空闲，`/tmp3` 余量 3,335,023,898,624 B，第三颗训练最近 60 步中位数为 0.3967335 s。正式开跑前的本次新基线另由运行器保存。[C01][C02][C03][C04][C09][C10][C05][C11]

#204 安装 r7 包，#205 启动逐颗执行器。r6 正式完成后，同一卡上的 r7 8 进程证书仍逐动作使用批 1。证书生产和独立四窗串行抽验各取起动前的新入场信息及护栏基线。执行器按 06、07、08 顺序进入同一张卡，第三颗要求 finished 和 150 轮，并逐字节核末轮检查点。抽验不一致时保留原始差异并进入已放行的串行路线。其他科学调查或训练护栏停步留原始终态。[C01][C12][C13][C14][C15][C16][C17][C18][C19]

待交的产物随各颗终态产生。包含两账本的 HEADER、INDEX、COMPLETE 和 SHA-256、模型控制、装批比较、差异文件、access_check、四窗抽验、实测吞吐与训练护栏记录。142 的逐颗 DELIVERY 完成后从本机按其固定 SHA-256 回读。[C01][C19][C20][C07]

## 3 工程处置

第一次只读状态查询 #200 假设 running 状态总带 `result`，因键缺失退出。保留错误与诊断，另存 r2 将这个字段改为可缺省，再做相同范围查询 #201。未动正式入口。[C21][C22][C23][C24][C06][C11]

首次 r7 部署和逐颗启动被自动审批拒绝，给出的理由是只认到 r6 的授权。复核原派发第 24–27 行明确允许 r7 证书，复算包、执行器摘要并用替身核对串行恢复和终态条件。提交同一受限动作并附证据，#204、#205 完成。[C01][C25][C17][C18]

补充 06 已完成并单独交付，共 2,915 窗、29,150 行。报告含比例、31 槽边界、两版验收计划及写入器基底核对。[C26][C27][C28]

## 4 前提文件和审计

| 角色 | 材料 | 支撑结果 |
| --- | --- | --- |
| 前提 | 放行、旁置 CLAIMS、步骤 0 复算。[C01][C02][C03] | `2 授权和路径。 |
| 前提 | r6 模型检查和正式启动。#196 15:19:55，#199 15:30:58，#201 15:33:16。[C04][C05][C06] | `1 正式运行与控制完成。 |
| 前提 | #206 15:52:40、#207 15:55:10 的分窗动作与训练读数。[C08][C07] | `1 当前值与用时估计。 |
| 前提 | r7 计划和差异、替身、显式授权检查、两次服务器安装和启动回执。[C12][C13][C15][C25][C16][C18] | `2 并发路线。 |
| 工具 | r6 运行包装器、r7 证书与逐颗执行器、本机回读、原会话扫描。[C11][C29][C19][C20][C30] | 执行、停止与复核。 |
| 背景 | 补充 05 原 WALK、EVIDENCE 和补充 06 最终交付。[C32][C33][C26] | 前阶段测量与独立任务。 |

扫描从本次派发的当前会话第 5392 行到第 6030 行，含 77 个父层工具调用。代码文本中的进程信号命中属于 r7 自有子进程的退出处理。服务器写入为本任务目录内的部署、请求、回执和账本。实际运行及返回码由 #196 至 #207 的本会话调用记录支持。[C31][C30][C05][C18][C07]

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_RELEASE_02_CL788_FULL_LEDGER_r2.md | a6d99fd06f59576369560f2874e664c88b6cfb98003d562f4a742898f4e14dea
C02 | sha | cl788_wayformer_ledger_stage_b/CLAIMS_GATE_AND_RELEASE_02_CL788_FULL_LEDGER_r2.txt | f1aa2f369db86ef62144128418937e2361520b4af97a4cdc67adb283ab1baa72
C03 | sha | cl788_wayformer_ledger_stage_b/records/FULL02_STEP0_RAW.txt | 366f28aeac880c52677ac588fe37f36f9acb5784f33707322bebc1bf4fd4bd52
C04 | sha | cl788_wayformer_ledger_stage_b/records/FULL02_INITIAL_142_RAW.txt | 228af623685e0ac352c03d5d741891d135e20b4ec164aa010c1aaae2dae0a7c3
C05 | sha | cl788_wayformer_ledger_stage_b/records/FULL02_DEPLOY_AND_LAUNCH_06_RAW.txt | d7f1b9bf9c27413258bb414982fc912bfaacc10b818bd2c728c5d383066f42c5
C06 | sha | cl788_wayformer_ledger_stage_b/records/FULL02_STATUS_02_RAW.txt | fd1b44d8533b98792712137343e72a2f08f04a3e9916bc3c7fbc714df25da884
C07 | sha | cl788_wayformer_ledger_stage_b/records/FULL02_PROGRESS_02_RAW.txt | d6f500616a096208e1b8f14f238c859642ade82fafde34ded64940a768c8bc31
C08 | sha | cl788_wayformer_ledger_stage_b/records/FULL02_PROGRESS_01_RAW.txt | 80c52f1b14d28f96738221935b0f25c96bc6d9d939fb259396d52fa157f0ec8f
C09 | sha | cl788_wayformer_ledger_stage_b/ACCEPTANCE_PLAN_CL788_FULL02_R6.md | b4ef030da5ad3b5a3c891adc454b0dee1ffdcbed93b926df511b4a4a17fccd2d
C10 | sha | cl788_wayformer_ledger_stage_b/records/FULL02_FIXTURE_RAW.txt | 0efed91fad3849574cdf1ce874175fff4f1a418333bca611cd9beec8d535b34b
C11 | sha | cl788_wayformer_ledger_stage_b/records/run_full_ledger02.py | af9c4aa2d19e32ee067dc50833e553f60f18f8bcfed8510a089c15e898da9b6a
C12 | sha | cl788_wayformer_ledger_stage_b/ACCEPTANCE_PLAN_CL788_FULL02_R7.md | ee26284480527e66dd9c3f6470c7044048ba74a1dabe302f8afbe7db09a64916
C13 | sha | cl788_wayformer_ledger_stage_b/records/FULL02_R7_FIXTURE_RAW.txt | 4c63ea2c0f311b9d03c30e78507c14b19a2152b1c6620e172faf903c982ed476
C14 | sha | cl788_wayformer_ledger_stage_b/SHA256SUMS_CL788_CODE_r7.txt | e06bd618f829d50321481935c821439cba9d9420ba8052c2a16530d25b4d8ab4
C15 | sha | cl788_wayformer_ledger_stage_b/records/RUN_STAGE_B_R6_TO_R7.diff | fc531cddcd743735036b26daea5567c7aa8e257903f35a6baf683c2de1ea9c0d
C16 | sha | cl788_wayformer_ledger_stage_b/ACCEPTANCE_PLAN_CL788_FULL02_SEQUENCE.md | bafd76c10c7d8474f760f2a83b2137063652686ebd28d57e8f2d101ef237e557
C17 | sha | cl788_wayformer_ledger_stage_b/records/FULL02_SEQUENCE_FIXTURE_PREAPPROVAL_RAW.txt | 647fcdd9a903b90913f33ed8f56d25923438e186eae86f9a02662ee9dc90b7fe
C18 | sha | cl788_wayformer_ledger_stage_b/records/FULL02_R7_SEQUENCE_LAUNCH_RAW.txt | 2b02f373aaf2fdc507428737d28d51c950ef5949ddad6d6d65eda51a3324a158
C19 | sha | cl788_wayformer_ledger_stage_b/records/coordinate_full02.py | 237d592108b0317edeec2b768e895b8c46062726567ba118974888782650f518
C20 | sha | cl788_wayformer_ledger_stage_b/records/collect_full02_seed.py | 75420d1e66c600090b55d5f2679838534b005e792ed890fac1156d1f3741d17c
C21 | sha | cl788_wayformer_ledger_stage_b/records/FULL02_STATUS_01_RAW.txt | 6a670c9e956ac0cb7edb06d293fc197e20d0f9c391c89f06eb66d437295f595b
C22 | sha | cl788_wayformer_ledger_stage_b/records/FULL02_STATUS_PARSE_DIAGNOSIS_RAW.txt | 11e9a44a274a20c4e87d5efce2ec3e375effdc3d7b98a46bd86618b17c5ada1b
C23 | sha | cl788_wayformer_ledger_stage_b/records/probe_full02_status_142.sh | afb9f25958f819ddb0751bc287a1b27cb00a7d7430f4bf9f008c13afa8ed5c66
C24 | sha | cl788_wayformer_ledger_stage_b/records/probe_full02_status_142_r2.sh | 4f4abe6ebe682a491d3194656d92c39866f3cb2604ee389adac2257fda9e881f
C25 | sha | cl788_wayformer_ledger_stage_b/records/FULL02_R7_EXPLICIT_SCOPE_RAW.txt | a008a1600e941081f298240b24847ca8570b14b7dc438cc02ae8077a61569547
C26 | sha | cl788_wayformer_ledger_stage_b/REPORT_CL788_SUPP06_RANK_RATES_20261130.md | 8f835be8d61f55032efe3697f142d06c7f5599b36d4f25446ef84da5fe8821e3
C27 | sha | cl788_wayformer_ledger_stage_b/CLAIMS_REPORT_CL788_SUPP06_RANK_RATES_20261130.txt | 7625d36911a338f69a2a7a5e16bc4cf01503935ac7e89b34faf795f7037e8b64
C28 | sha | cl788_wayformer_ledger_stage_b/records/s06_rank_rates_01/RANK_RATES_BY_WINDOW.csv | b77fc966d6743769a1fab0e74604579860252710c017bf4a54920724ba8e7a5c
C29 | sha | cl788_wayformer_ledger_stage_b/code/certificate_parallel_r7.py | ae78e7bc41929c2e9d74621e889c2694f2cfa5d6d02c14ab6323f601f9f336d0
C30 | sha | cl788_wayformer_ledger_stage_b/records/scan_cl788_full02.py | 8a8fc63b20004f3ed3d9581d7564d418cd6d50966101474be9dd5fa359cf731f
C31 | sha | cl788_wayformer_ledger_stage_b/records/FULL02_CODEX_SCAN_LAUNCH_RAW.txt | e91746e9a004bfe1387ee96fa16c57cf19a2aa9dc7a51ea4f6b98575d0b2864e
C32 | sha | cl788_wayformer_ledger_stage_b/WALK_CL788_SUPPLEMENT_05_20261130.md | 51b6292aa8412045477a34c1a26e1592ae848b8835963f59974d3437a9b15457
C33 | sha | cl788_wayformer_ledger_stage_b/EVIDENCE_CL788_SUPPLEMENT_05_20261130.md | 562cea580ac1ced511454e5c6c36f732c6c157dd2560a2e55c8f1210e7e2015a
```
