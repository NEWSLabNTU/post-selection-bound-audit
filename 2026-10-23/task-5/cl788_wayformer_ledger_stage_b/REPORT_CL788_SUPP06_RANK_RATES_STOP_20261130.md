# CL788 补充 06 名次比例 · 验收计划停步记录

Tier 1 - 停在本机验收计划，保留首份检查与诊断，供负责人裁定。
Action: none
写于 2026-11-30 15:11（台北时间）。

补充 05 已完成，回读、全量缓存验收、四窗并发与放行材料见独立交付。补充 06 于验收计划的提交检查处停步，四窗反例验证和全量统计待执行。[C01][C02][C03][C07]

## 第 0 步

补充 06 r4 的本机文件 SHA-256 与收到值及旁置 CLAIMS 一致，CLAIMS 末行 `RESULT: PASS`。登记的随机流、动作范围和写入器距离规则在所引文本、冻结生成器、开发集写入器中得到对应证据。训练计划绑定的写入器摘要亦已核对。[C03][C04][C05][C17][C13][C22][C08]

## 验收计划及停止原因

首次提交检查对验收计划给出 `RESULT: REFUSE`。我把锚帧无效的证据引到写入器第 628 行，那里是空行。同一判断位于第 629 行。另有第 12 行的 ego 坐标反例缺少引用。首份计划、拒绝回执和原始诊断均已保存。[C06][C07][C08][C28]

补充 06 引用的核对纪律 v4 A6 适用于这次提交检查。补充 01 给出本机脚本与只读探针的工程自修范围。当前拒绝对象为交付的验收计划。恢复点为负责人授权另存修正版，补引反例并把 C22 指向第 629 行，经同一个 v5 检查通过后，再执行四窗替身验证与全量名次、边界统计。[C10][C11][C03][C07][C28][C12]

## 已核实的写入器基底

CL447 实际绑定计划中 `provenance_base_dataset` 的摘要，与本机复算 CL133 开发集写入器 SHA-256 一致。共同摘要为 `651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7`。训练入口第 91 行给出该绑定的 SHA 不一致拒绝。[C21][C27][C22][C08][C29]

## 前提文件与待交

| 角色 | 文件与依据 | 用途 |
| --- | --- | --- |
| 前提 | 补充 06 r4 及 CLAIMS、核对纪律 v4、补充 01。[C03][C04][C10][C11] | 第 0 步、边界、停止理由。 |
| 前提 | CL286 第二阶段冻结说明与清单、冻结的 `cl286_forward.py`、Wayformer 登记的噪声规则。[C16][C15][C13][C17] | 批次前 CPU 统计的随机流与扰动。 |
| 前提 | 本机全量历史归档的接收回执、输入验收及四窗 I3 输出。[C18][C19][C20] | 待统计的全量窗口和四窗正反例。 |
| 前提 | 验收计划和初次拒绝回执，写入器 627–630 行的本机诊断。[C06][C07][C08][C28] | 确定执行停点与恢复项。 |
| 前提 | 绑定训练计划、训练写入器的代码证据与 CL133 基底。[C21][C27][C22] | 已交的基底摘要比较。 |
| 工具 | 内存历史统计脚本、四窗及读回验收脚本、诊断与扫描脚本。[C23][C24][C09][C26] | 后续待执行脚本和本次本机证据。 |
| 背景 | 补充 05 的完成交付。[C01][C02] | 本机缓存来源，及独立任务完成状态。 |

当前待交的是补充 06 的四窗验证原始输出、全量逐窗 CSV、逐幅汇总和经检查的最终报告。[C03][C06][C07]

## 破坏性命令扫描

底单以接收补充 06 的本会话第 5145 行为起点，覆盖至第 5351 行，共 23 个父层调用。扫描与命令核对记录中的工作为本机文件读取、脚本和交付草稿写入及提交检查。补充 06 的服务器、GPU、H5 与标签访问计数为零。[C25][C26][C08]

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/REPORT_CL788_SUPPLEMENT_05_20261130.md | ea4136c58a459ed9105b26bcd645ffdb9f8e4c57e2420cfb102106f3ef4482f5
C02 | sha | cl788_wayformer_ledger_stage_b/CLAIMS_REPORT_CL788_SUPPLEMENT_05_20261130.txt | aff2d29d34fb6f9bef598c5416ff38d672f81392f35707f48fc0588be03dd739
C03 | sha | cl788_wayformer_ledger_stage_b/SUPPLEMENT_06_CL788_RANK_RATES_r4.md | 2e2f825a6ce9e0c2e2dd21766eb09e45e99386ed8cf59cb8da5e200a8c32069e
C04 | sha | cl788_wayformer_ledger_stage_b/CLAIMS_SUPPLEMENT_06_CL788_RANK_RATES_r4.txt | 8ad114e249e0893c47ffb1e8b23272107e85cf7c9dbfff06dbcb4986d99f8fbc
C05 | sha | cl788_wayformer_ledger_stage_b/records/S06_STEP0_BYTES_RAW.txt | 5e6da2e73e589fa0a5841c69637694d0fc720ad938f32fad9e37db1d11d443fc
C06 | sha | cl788_wayformer_ledger_stage_b/ACCEPTANCE_PLAN_CL788_SUPP06_RANK_RATES.md | 35e1608a426ae1a3f1675fa6bdaf946060e6d0f8a90a2f18ea0f379949a260f8
C07 | sha | cl788_wayformer_ledger_stage_b/CLAIMS_ACCEPTANCE_PLAN_CL788_SUPP06_RANK_RATES.txt | 0803f0ae3c697f72b8c470f5afb578c47abccc979a1c425753180e42c5f79620
C08 | sha | cl788_wayformer_ledger_stage_b/records/S06_PLAN_CLAIMS_DIAGNOSIS_RAW.txt | 0b5c146fc0fe80a9a80a35033b42b3c790c90494bd94cdc1e5f8afa01d8d5cad
C09 | sha | cl788_wayformer_ledger_stage_b/records/diagnose_s06_plan_claims.ps1 | a6adfd01bf263113add6d629c676e965a6bdd0773364e5ad05a4003b7cde8d75
C10 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C11 | sha | cl788_wayformer_ledger_stage_b/SUPPLEMENT_01_CL788_PROBE_SELF_FIX.md | ca8d954445e160422212fd6b37a9b501d1fc1c0dc214dbdb674cfb94ccfb24a3
C12 | sha | cl801_reviewer_tools_v5/commit_gate.py | 755a908666bc260db8b5b671214490df46deae168bb4dd71fc0b791985360489
C13 | sha | cl286_noise_controls_execution/stageB/code/cl286_forward.py | 713616707dde5e0e2eef5073ec3d16e1deda4e59b8fa0a1491fbc8d9934737d2
C14 | sha | cl286_noise_controls_execution/SHA256SUMS_CL286.txt | 6dffe04bb0247e8f4b5c82b5cf04886f87ad540cd48cf577ed78d29b94a6bee6
C15 | sha | cl286_noise_controls_execution/SHA256SUMS_CL286.txt | 6dffe04bb0247e8f4b5c82b5cf04886f87ad540cd48cf577ed78d29b94a6bee6
C16 | sha | cl286_noise_controls_execution/CODE_FREEZE_CL286.md | c077148909dbf8825ed1ec592ff9ea50381bc0f825c145314d6bcf2c1791a74f
C17 | sha | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C18 | sha | cl788_wayformer_ledger_stage_b/records/s05_full_01/history_cache.receipt.json | a6fff1c97bc58f37283d301a371b8d922f73e3456b803f881b66121bb6ba45ec
C19 | sha | cl788_wayformer_ledger_stage_b/records/s05_full_01/INPUT_PREFLIGHT.json | da21e253076a4d6e6415bf75ed3000514ae3adf9ef559cc9bf0e9484b27f16f9
C20 | sha | cl788_wayformer_ledger_stage_b/records/I3_R5_RAW.txt | 73acc7b9669eaa1fab46fc40d5412a31dbb6cf0aabb5b1808a44b9c0b1d88a26
C21 | sha | cl447_wayformer_train_h5_build/evidence/s14/real/real/plan.json | c54a86a681454e6cd11af7f6d388c9a680af0156c92e0033ad8df18b8e0dc9f0
C22 | sha | cl133_dev_to_241_and_783/deploy/code/base_dataset_provenance_cl133.py | 651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7
C23 | sha | cl788_wayformer_ledger_stage_b/code/rank_rates_s06.py | 00bb2dde60f5ace0667752af5a6b72b1af272510a06ff3b5f48ed92c15787af0
C24 | sha | cl788_wayformer_ledger_stage_b/records/check_rank_rates_s06.py | b55f7842ffbb238faf7d3ecda94fd0188de479c20b42093161ab305858c915d5
C25 | sha | cl788_wayformer_ledger_stage_b/records/S06_CODEX_SCAN_TO_STOP_RAW.txt | 17d9eccdf970cae9914dbe0a00033cc508533e14eee976455b4fd33c06ac88b4
C26 | sha | cl788_wayformer_ledger_stage_b/records/scan_cl788_s06.py | fdded131e5b2634fa4816f1ed71911560d6c9883fb46b01401e4e4d97cd4c5fb
C27 | line | cl447_wayformer_train_h5_build/code/run_full_wayformer_h5.py | 91 | contains "provenance base_dataset SHA mismatch"
C28 | line | cl133_dev_to_241_and_783/deploy/code/base_dataset_provenance_cl133.py | 629 | contains "object_dist_to_center[obj_trajs_mask[..., -1] == 0] = 1e10"
C29 | output | cl788_wayformer_ledger_stage_b/records/S06_PLAN_CLAIMS_DIAGNOSIS_RAW.txt | regex provenance base digests match True | exactly 1
```
