# CL788 补充 06 · Wayformer 噪声输入的名次与 31 槽边界

Tier 1 - 结果用于修订 04 签字前的读法起草。绑定最终代码后按同一规格重算。
Action: none
写于 2026-11-30 15:36（台北时间）。

## 1 结果

本机 CPU 的完整历史缓存有 2,915 窗。10 个实验与幅度组合产生 29,150 行逐窗记录。独立读回复算全部分母、分子、逐窗分位数和 N1 名次变化。扰动前的对应输入在所有组的名次违反计数为 0。跨 checkpoint 使用同一输入与随机流，因此输入比例对应三颗 checkpoint 的共同输入。[C01][C31][C11][C22][C24][C25][C23][C39]

### 槽内名次违反

逐窗分位数在有输入的窗口上等权，并按线性法计算。总体份额以各组输入个数为分母。[C25][C23]

| 实验 | 幅度 m | 输入数 | 违反输入数 | 总体份额 | 窗中位数 | 窗 P90 | 窗最大值 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| N1 | 0.1 | 2,484,681 | 250,823 | 10.095% | 5.622% | 14.186% | 38.146% |
| N1 | 0.3 | 2,484,681 | 627,081 | 25.238% | 15.591% | 32.786% | 66.874% |
| N1 | 1 | 2,484,681 | 1,311,753 | 52.794% | 39.785% | 64.056% | 87.310% |
| N1 | 3 | 2,484,681 | 1,903,885 | 76.625% | 69.568% | 84.958% | 93.997% |
| N1b | 0.1 | 2,484,681 | 1,998,605 | 80.437% | 74.194% | 97.166% | 100.000% |
| N1b | 0.3 | 2,484,681 | 2,427,388 | 97.694% | 98.263% | 100.000% | 100.000% |
| N1b | 1 | 2,484,681 | 2,483,703 | 99.961% | 100.000% | 100.000% | 100.000% |
| N1b | 3 | 2,484,681 | 2,484,671 | 100.000% | 100.000% | 100.000% | 100.000% |
| N2 | 0.01 | 2,563,170 | 479,092 | 18.691% | 0.000% | 0.000% | 100.000% |
| N2 | 0.1 | 2,563,170 | 1,966,983 | 76.740% | 0.000% | 100.000% | 100.000% |

### L=0 窗

1,000 个 L=0 窗进入 N2 的原生和删除统计，两幅各 17,209 个输入。N1 与 N1b 在这 1,000 窗的抽样数为 0。[C01][C09][C25][C23]

| N2 幅度 m | 输入数 | 违反输入数 | 总体份额 | 窗中位数 | 窗 P90 | 窗最大值 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 0.01 | 17,209 | 530 | 3.080% | 0.000% | 0.000% | 93.750% |
| 0.1 | 17,209 | 3,258 | 18.932% | 0.000% | 90.909% | 100.000% |

### 31 槽边界

边界分母为 L>0 窗的输入数。向外事件用扰动后槽内最大有效距离与原槽外最小有效距离比较。N2 向内事件用扰动后槽外最小有效距离与原槽内最大有效距离比较。表中也给出双侧都扰动时的结果，以及双侧都扰动后相对原动作新增的越界。替换动作进入槽内的候选从该动作的槽外候选集合移出。精确并列按等距，锚帧无效候选不提供有效距离。无有效槽外候选的输入留在分母，逐窗表的 `boundary_comparable` 记录可比较数。[C01][C09][C19][C35][C25][C23]

| 实验 | 幅度 m | L>0 输入数 | 向外（个数 / 份额） | N2 向内 | N2 双侧扰动 | N2 双侧新增 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| N1 | 0.1 | 2,484,681 | 5,715 / 0.230% | — | — | — |
| N1 | 0.3 | 2,484,681 | 17,067 / 0.687% | — | — | — |
| N1 | 1 | 2,484,681 | 56,266 / 2.265% | — | — | — |
| N1 | 3 | 2,484,681 | 169,128 / 6.807% | — | — | — |
| N1b | 0.1 | 2,484,681 | 166,626 / 6.706% | — | — | — |
| N1b | 0.3 | 2,484,681 | 457,456 / 18.411% | — | — | — |
| N1b | 1 | 2,484,681 | 1,095,925 / 44.107% | — | — | — |
| N1b | 3 | 2,484,681 | 1,847,395 / 74.351% | — | — | — |
| N2 | 0.01 | 2,545,961 | 1,730,900 / 67.986% | 1,731,987 / 68.029% | 1,732,166 / 68.036% | 1,963 / 0.077% |
| N2 | 0.1 | 2,545,961 | 1,765,617 / 69.350% | 1,759,637 / 69.115% | 1,766,600 / 69.388% | 39,126 / 1.537% |

N2 原动作的边界事件为 1,730,482 / 2,545,961，即 **67.970%**。替换动作本身会将槽外候选追加进槽 31，因此边界事件的原动作基线与槽内名次基线是两个量。双侧新增以同一个动作的原状态为参照。[C27][C19][C25]

### N1 被移动对象的名次变化

名次定义为 1 加上严格更近的有效排序对象数，精确并列共享名次。名次数字变小表示前移。完整整数差直方图保存在逐窗表和汇总。[C19][C36][C25][C24]

| 幅度 m | 前移（个数 / 份额） | 持平 | 后移 | 名次差范围 |
| ---: | ---: | ---: | ---: | ---: |
| 0.1 | 125,078 / 5.034% | 2,233,855 / 89.905% | 125,748 / 5.061% | -4 至 4 |
| 0.3 | 311,488 / 12.536% | 1,857,599 / 74.762% | 315,594 / 12.702% | -7 至 7 |
| 1 | 640,431 / 25.775% | 1,172,927 / 47.206% | 671,323 / 27.018% | -13 至 13 |
| 3 | 888,296 / 35.751% | 580,793 / 23.375% | 1,015,592 / 40.874% | -27 至 27 |

## 2 实现与写入器基底

CL286 第二阶段冻结清单指向 `stageB/code/cl286_forward.py`，复算 SHA-256 为 `713616707dde5e0e2eef5073ec3d16e1deda4e59b8fa0a1491fbc8d9934737d2`。读取冻结源的指定函数定义，直接运行其 `n_angles`、`draw_vectors`、`shift_row` 与替身中的取样函数。Wayformer 把占用数 31、31L 和 N1b 的 √31 倍联合位移落实为函数参数与行数，函数体原样复用。全量编号按缓存 INDEX 中 `window_id` 的 UTF-8 字节序。N1 和 N1b 的计算使用完整平移的锚帧投影，替身和原函数生成的完整历史行逐项比对。N2 使用冻结的平移函数更新历史与位置字段，以同窗同对象向量重放原生、删除、替换。秩比较以源 dtype 的锚帧 xy 范数和 1e10 标记为准。[C14][C15][C16][C19][C21][C32][C17][C33][C34]

已绑定的 CL447 训练计划 `provenance_base_dataset` 与开发集写入器实测 SHA-256 一致，均为 `651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7`。训练入口的基底摘要检查保留其行证据。本次读取的是计划与源代码身份。[C18][C17][C37][C06][C22]

## 3 第 0 步、验收计划与自修

原补充 06 r4 的文件和旁置 CLAIMS 一致。首份计划的 C22 引到空白的第 628 行，实际代码在第 629 行。另有 ego 反例句漏引。经新放行第 3 节授权，另存 r2，改正两处引用并留下首份拒绝和诊断。r2 在首次验证前通过 v5。两个执行脚本摘要沿用首验计划。[C01][C02][C03][C04][C05][C06][C08][C09][C10]

四个原生演练窗的违反数均为 0，交换一个实机窗的两个相邻、有效且不等距的槽后检出违反。替身核对冻结随机向量、完整平移、无效与并列、N2 全动作和两个边界方向。实测原始运行输出记录 2,915 窗、29,150 行和约 92 秒的统计时间，读回检查独立复算全部十组。[C09][C13][C21][C38][C22][C23][C39][C26]

## 4 前提文件和审计

| 角色 | 文件与证据 | 支撑结果 |
| --- | --- | --- |
| 前提 | 补充 06 r4、后续第 3 节修正授权、两版计划与首份诊断。[C01][C08][C09][C05][C06] | `3 步序与修复。 |
| 前提 | 已验收的全量缓存回执、输入验收、原四窗 I3。[C11][C12][C13] | `1 实测范围与 `3 正反例。 |
| 前提 | 冻结随机函数和清单、Wayformer 的幅度和动作用法、开发写入器。[C16][C15][C31][C32][C17] | `1 与 `2 的随机、距离、并列与边界口径。 |
| 前提 | 实测逐窗数据、汇总、原始运行及独立读回。[C24][C25][C22][C23] | `1 所有表。 |
| 前提 | CL447 绑定计划、训练入口、开发基底。[C18][C37][C17] | `2 写入器基底。 |
| 工具 | CPU 脚本、验收脚本、发布 SHA-256 清单及自有扫描器。[C19][C20][C26][C29] | 可重算与审计。 |
| 背景 | 前次停步报告与本次使用的缓存传输完成报告。[C07][C30] | 接续范围及缓存来源。 |

原始父层扫描从本会话接收补充 06 的第 5145 行到第 5702 行，共 65 个工具调用。该区间也覆盖后来单独放行的 142 账本任务。补充 06 的实测和复核只在本机 CPU 上用历史字段执行，`1 表由其 CSV 与原始输出导出。[C28][C29][C01][C08][C22][C23]

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/SUPPLEMENT_06_CL788_RANK_RATES_r4.md | 2e2f825a6ce9e0c2e2dd21766eb09e45e99386ed8cf59cb8da5e200a8c32069e
C02 | sha | cl788_wayformer_ledger_stage_b/CLAIMS_SUPPLEMENT_06_CL788_RANK_RATES_r4.txt | 8ad114e249e0893c47ffb1e8b23272107e85cf7c9dbfff06dbcb4986d99f8fbc
C03 | sha | cl788_wayformer_ledger_stage_b/records/S06_STEP0_BYTES_RAW.txt | 5e6da2e73e589fa0a5841c69637694d0fc720ad938f32fad9e37db1d11d443fc
C04 | sha | cl788_wayformer_ledger_stage_b/ACCEPTANCE_PLAN_CL788_SUPP06_RANK_RATES.md | 35e1608a426ae1a3f1675fa6bdaf946060e6d0f8a90a2f18ea0f379949a260f8
C05 | sha | cl788_wayformer_ledger_stage_b/CLAIMS_ACCEPTANCE_PLAN_CL788_SUPP06_RANK_RATES.txt | 0803f0ae3c697f72b8c470f5afb578c47abccc979a1c425753180e42c5f79620
C06 | sha | cl788_wayformer_ledger_stage_b/records/S06_PLAN_CLAIMS_DIAGNOSIS_RAW.txt | 0b5c146fc0fe80a9a80a35033b42b3c790c90494bd94cdc1e5f8afa01d8d5cad
C07 | sha | cl788_wayformer_ledger_stage_b/REPORT_CL788_SUPP06_RANK_RATES_STOP_20261130.md | 5c218bbbfc9b2daafa3d69a56d3fa9b0ee6081d06e24defe13f440e69601ca6f
C08 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_RELEASE_02_CL788_FULL_LEDGER_r2.md | a6d99fd06f59576369560f2874e664c88b6cfb98003d562f4a742898f4e14dea
C09 | sha | cl788_wayformer_ledger_stage_b/ACCEPTANCE_PLAN_CL788_SUPP06_RANK_RATES_r2.md | c29a422a23981a5c425c04c340c9f2ffe68e7593176d80c7331e73b98bf538b1
C10 | sha | cl788_wayformer_ledger_stage_b/CLAIMS_ACCEPTANCE_PLAN_CL788_SUPP06_RANK_RATES_r2.txt | 3674bb1ae1d2c636bda8689fedf964c78d0fa9d93f811d2fe4de0f441e80ff3e
C11 | sha | cl788_wayformer_ledger_stage_b/records/s05_full_01/history_cache.receipt.json | a6fff1c97bc58f37283d301a371b8d922f73e3456b803f881b66121bb6ba45ec
C12 | sha | cl788_wayformer_ledger_stage_b/records/s05_full_01/INPUT_PREFLIGHT.json | da21e253076a4d6e6415bf75ed3000514ae3adf9ef559cc9bf0e9484b27f16f9
C13 | sha | cl788_wayformer_ledger_stage_b/records/I3_R5_RAW.txt | 73acc7b9669eaa1fab46fc40d5412a31dbb6cf0aabb5b1808a44b9c0b1d88a26
C14 | sha | cl286_noise_controls_execution/CODE_FREEZE_CL286.md | c077148909dbf8825ed1ec592ff9ea50381bc0f825c145314d6bcf2c1791a74f
C15 | sha | cl286_noise_controls_execution/SHA256SUMS_CL286.txt | 6dffe04bb0247e8f4b5c82b5cf04886f87ad540cd48cf577ed78d29b94a6bee6
C16 | sha | cl286_noise_controls_execution/stageB/code/cl286_forward.py | 713616707dde5e0e2eef5073ec3d16e1deda4e59b8fa0a1491fbc8d9934737d2
C17 | sha | cl133_dev_to_241_and_783/deploy/code/base_dataset_provenance_cl133.py | 651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7
C18 | sha | cl447_wayformer_train_h5_build/evidence/s14/real/real/plan.json | c54a86a681454e6cd11af7f6d388c9a680af0156c92e0033ad8df18b8e0dc9f0
C19 | sha | cl788_wayformer_ledger_stage_b/code/rank_rates_s06.py | 00bb2dde60f5ace0667752af5a6b72b1af272510a06ff3b5f48ed92c15787af0
C20 | sha | cl788_wayformer_ledger_stage_b/records/check_rank_rates_s06.py | b55f7842ffbb238faf7d3ecda94fd0188de479c20b42093161ab305858c915d5
C21 | sha | cl788_wayformer_ledger_stage_b/records/S06_FIXTURE_RAW.txt | b7feef37a06bbae2fc4e91aa04442cecbcc71d0a1f6278e7bc6f9bb8454172da
C22 | sha | cl788_wayformer_ledger_stage_b/records/S06_FULL_RAW.txt | 0f63d72ce96bbbce80ca536a64d4ff40eaf184ffcf60fc218a1ae230772d8d18
C23 | sha | cl788_wayformer_ledger_stage_b/records/S06_READBACK_RAW.txt | 9f10cc4f8d1686189a7c4a41f8d689c6a48219a2bfe5a98e7a9a94873b2bfe70
C24 | sha | cl788_wayformer_ledger_stage_b/records/s06_rank_rates_01/RANK_RATES_BY_WINDOW.csv | b77fc966d6743769a1fab0e74604579860252710c017bf4a54920724ba8e7a5c
C25 | sha | cl788_wayformer_ledger_stage_b/records/s06_rank_rates_01/RANK_RATES_SUMMARY.json | 5100458985aecef7a669d2ff7148185c2effc01b78170c5ed0476d56882e553c
C26 | sha | cl788_wayformer_ledger_stage_b/SHA256SUMS_CL788_SUPP06_RANK_RATES.txt | b004316928fb073ec1fcc6bbfaea9ff3c57eeb9a567f8c7e3a9509fe7720c327
C27 | sha | cl471_wayformer_training/cl787_stage_a/wfledger/history.py | 14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f
C28 | sha | cl788_wayformer_ledger_stage_b/records/S06_CODEX_SCAN_COMPLETE_RAW.txt | 7ac6c2110b2191ddf86dc42313c077c7f107df64c56ee0f64d4843ad43e2b889
C29 | sha | cl788_wayformer_ledger_stage_b/records/scan_cl788_s06.py | fdded131e5b2634fa4816f1ed71911560d6c9883fb46b01401e4e4d97cd4c5fb
C30 | sha | cl788_wayformer_ledger_stage_b/REPORT_CL788_SUPPLEMENT_05_20261130.md | ea4136c58a459ed9105b26bcd645ffdb9f8e4c57e2420cfb102106f3ef4482f5
C31 | line | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 272 | contains "PCG64/SeedSequence [20261117,实验号,幅度序号,窗序号]"
C32 | line | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 276 | contains "只平移指定对象有效历史 xy"
C33 | line | cl133_dev_to_241_and_783/deploy/code/base_dataset_provenance_cl133.py | 627 | contains "np.linalg.norm"
C34 | line | cl133_dev_to_241_and_783/deploy/code/base_dataset_provenance_cl133.py | 629 | contains "= 1e10"
C35 | line | cl788_wayformer_ledger_stage_b/code/rank_rates_s06.py | 191 | contains "outward = after_inside > before_outside"
C36 | line | cl788_wayformer_ledger_stage_b/code/rank_rates_s06.py | 222 | contains "rank_before = (before[None, :] < before[:, None]).sum(axis=1)"
C37 | line | cl447_wayformer_train_h5_build/code/run_full_wayformer_h5.py | 91 | contains "provenance base_dataset SHA mismatch"
C38 | output | cl788_wayformer_ledger_stage_b/records/S06_FIXTURE_RAW.txt | regex ^S06_FIXTURE_PASS | exactly 1
C39 | output | cl788_wayformer_ledger_stage_b/records/S06_READBACK_RAW.txt | regex ^S06_READBACK_PASS | exactly 1
```
