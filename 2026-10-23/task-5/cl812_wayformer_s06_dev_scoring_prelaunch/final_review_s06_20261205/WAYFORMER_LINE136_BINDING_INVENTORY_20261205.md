# Wayformer 计划第 136 行程序绑定盘点 | 2026-12-05 [C04]
Tier 1 - This local evidence inventory informs scheduling for the individual registered stages.
Action: none

范围：从 CL784 已按七组核过的程序矩阵出发，追到 CL787、CL788、CL807、CL812 和 Wayformer 协调交接记录。表内“无”指本机已查记录没有给出该 Wayformer 绑定；留空的历史日期不以文件修改时间补写。报告摘要、程序摘要与逐依赖清单分开列在下方。所有日期均为 2026 年。第 136 行沿用各阶段原有的读前代码冻结点；下表写明所保护的读取或运行，未查到单独日历日期的项目不另造日期。本表不会增加 06 T3 或 F3 的门。[C04][C05][C06][N01]

| 组 | Wayformer 实现、依赖、日期及出处 | 仍缺的记录和适用期限 |
|---|---|---|
| (i) CL131 常数、语义、账本、打分、建缓存、原生行、S0 脚本 | **部分**。11-30 CL787 保存 wfledger 的 adapter/history/ledger/packing/preflight/scoring/radii/storage 等逐文件摘要 [C07][C08]；同日 CL788 正式账本头记录 K=31、生产代码、模型源及配置摘要 [C09]。12-05 CL812 WALK 绑定实际 F3/打分入口及导入模块 [C18][C13][C14]。 | 全部原模块的逐项替代映射及独立 s0_readonly_stats.sh 等价绑定：**无**。缓存与账本相关项适用于无标签生产前；F3/评分项在各自真实读取前；S0 统计在对应基线读取前，三种子尺度在查看策略收益前锁定。[C04][C05][C18] |
| (ii) CL152 描述、CL168 迁移 wrapper/reader、CL169 store、CL172/176 可加性 runner/sampler/readers/wrappers | **无**。CL784 11-30 列出的逐文件摘要对应旧实现；本机后续交接未给出上述 Wayformer 实现及依赖的成套或分项冻结回执。[C05][C06] | 各对应已登记的描述、存储、跨种子迁移和可加性分析预读冻结点前；若同一输入先供会揭示相应结果的入口使用，按较早的既有读点。描述跟随正式打分，跨种子比较还依赖相应种子。[C04][N01] |
| (iii) CL155/158/160 后验分析及 CL169 wrappers | **无**。CL784 11-30 记录的是 AutoBot 分析及 wrapper；未找到 Wayformer 版实现、依赖摘要和绑定日期。[C05][C06] | 在对应开发集后验读数首次读取前完成原有代码冻结。m、L 档和输入摘要按 Wayformer 登记替换，数值按登记的基线时点取得。[C04][C05] |
| (iv) CL137 写回、CL143 T3 | **无**。CL137 是种子 07 的写回对照；06 T3 的 11 月历史栏为“11 月无绑定记录”。12-05 交接授权按实际日期绑定，尚未提供已绑定的实现和依赖摘要。[C01][C02][C04][C05] | CL137 在 07 的无标签 checkpoint 验收阶段；06 T3 在本次无标签执行前绑定，T3 与独立改批回执均在 06 真实 F3 单用途签署前到齐。既有正式／证书对照与固定置换各有自己的用途。[C01][C02][C03][C04] |
| (v) CL162 策略管线、CL173 标签转换 | **无**。本机矩阵列出旧工具与候选；未找到覆盖 Wayformer 特征列、转换、完整管线与依赖的绑定。[C05][C06] | 计划第 327–328 行：策略真实标签前冻结入口、分析代码与列摘要；相应列、折表在标签前验收。三种子到齐后选择阈值及 B*。这和单种子的 F3 用途分开。[C04] |
| (vi) CL240/244/253/259/290 的盲终拟合函数和 F2 入口 | **无**。旧函数、副本、F2 规格的身份已有出处；没有 Wayformer 入口与其实际调用依赖的冻结摘要或日期。[C04][C05][C06] | 盲终拟合首次真实启动／读标签前，随外部时间戳提交确切版本。具体入口和依赖依 F2 第 23、28、87、102、126 行及 Wayformer 计划第 371 行。[C04] |
| (vii) CL286 噪声生产、门与分析 | **部分**。12-03 CL807 形成生产及门的逐文件依赖清单 [C10][C11]，当晚 NAS 生产入口和运行放行件有实际启动绑定 [C12][C15]。前向、门和父入口的确切摘要见下方 [C15][C16][C17]。 | 完整 Wayformer 分析、迁移、比值及 NA 等剩余第七闸绑定：**无**。生产入口须在生产前绑定；按已裁阶段顺序，剩余分析在噪声代码冻结和噪声真值读取之前完成。依赖包内有旧 CL286 分析文件不能证明新分析已冻结。[C10][C11][C12] |

下列来源表列完整 SHA-256。C08 与 C11 是逐文件清单，其成员项给出实现和依赖的各自摘要；C09 是生产头，其中 code_sha256 是包身份。C13–C14 对应 12-05 已审版本；后续掩码改版须另行审定。该表没有把后来对文件计算的摘要当作历史冻结时间。[C03][C08][C09][C11][C18]

```claims
C01 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/HANDOFF_CL812_S06_PRE_READ_CLOSURE_r2.md | 46e847c63817555d1de88b3948c1d5b191ad84789388a74b7e020ef15e463974
C02 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/HANDOFF_CL462_S06_LABEL_FREE_CONTROLS.md | f151a62f0f634c3392c591b8493e52b9547cbd0fa3a99d047ae9564bc796a8e7
C03 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/HANDOFF_CL812_S06_F3_AND_MASK.md | bf2348f8c6da494f67a526b63929f748814614a8afbb6d55ed1e2faae13b64a0
C04 | sha | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C05 | sha | cl471_wayformer_training/REPORT_CL784_WAYFORMER_LEDGER_WALK_20261130_r2.md | 9230fb81c1aef5608ea21b2dd02c9053399bd07f7b45b8474649326cff6b4e90
C06 | sha | cl471_wayformer_training/records/cl784_ledger_walk/PROGRAM_MATRIX.tsv | c219f79f4362c29feb5b4c1d7fca8fbe481b6df2737f79d2bb57da891a4436ea
C07 | sha | cl471_wayformer_training/REPORT_CL787_STAGE_A_20261130.md | 03e6c3da5b5cc5f2404ba5bf27add5a179ea7397ff7651f0cab0c47adf033b3a
C08 | sha | cl471_wayformer_training/cl787_stage_a/SHA256SUMS_CODE.txt | 9a05e5a0a0a888c1fec6ee76d8d2287a022dccc0866dda9ed21e2c6d0ed2e639
C09 | sha | cl788_wayformer_ledger_stage_b/records/s20261006_formal_first_readback/formal_header.json | 147e91e16a8f9c088a6388e3d7c236513ba743dfbffdc497620aa2707d294d7b
C10 | sha | cl807_wayformer_noise_production/final_delivery_20261203/REPORT_CL807_FINAL_DELIVERY_20261203.md | 7513cf0b331f103fbe2caa4a95d6701e82e8858bf0b5aed5da9cbd13375f6cc8
C11 | sha | cl807_wayformer_noise_production/records/package_scopefix_r2/BUNDLE_SHA256.txt | cf19c196b68c41521d037c19abaa5f71982ff756860e10215fe757761ec1c8bf
C12 | sha | cl807_wayformer_noise_production/final_delivery_20261203/REPORT_S06_PRODUCTION_STARTED_AND_FIRST_PROGRESS_r2.md | 765438a3f50d59fc7b3ede5995b43db77edbde95534b85b73559213d36b2b94d
C13 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/exec/scoring_entries.py | 595839d1b46373b0f402af439befdbb0f1d8bb227ab4276b57304784fd8fbe5d
C14 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/exec/registered_scores.py | ed0331919dc0915201a8344eaa9bf7d3e566049fb0575e8a05a85d48ae4eef4d
C15 | sha | cl807_wayformer_noise_production/code/run_cl807_production_nas_r4.py | a0df1c7ce9d6ea7b7053e6f79dee9f40e4bb9a28d43d8d9bb3d12385ae91a25c
C16 | sha | cl807_wayformer_noise_production/code/cl807_gates.py | 0ae12f788d8f9d0d5065a931a978a11fa32466948808d36ddf09bc1e761db0e4
C17 | sha | cl807_wayformer_noise_production/code/cl807_forward.py | 2bcc7ed73f4bfa4d6159f85c401b1c73db6e2b42607bf84df89f4ede2ca51d5d
C18 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/WALK_CL812_S06_DEV_r3.md | 7c3d1ec6ed9b1d28ffbed32d683ab3b4399fa1655eae17d239389650ff373a69
N01 | nocode | Owner attestation, review scope and status of this documentary record.
```
