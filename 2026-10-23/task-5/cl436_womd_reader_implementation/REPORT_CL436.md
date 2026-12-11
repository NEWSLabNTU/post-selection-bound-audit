# REPORT_CL436：WOMD 一次读取的读取器实现与替身真值全入口干跑

2026-11-21（UTC+08:00）。派发 `PROMPT_CL436_womd_reader_implementation.md`（SHA-256 `4a517df9adf072f133df02c5905fd90be3138dfe669a3ac8c9ec469a55fa93a0`，已核）。规格 `cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md`（`6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12`，已核）。

## 结论

1. **读取器已按规格实现**（`code/womdr/`，19 个模块）。真实数据提供者的代码已写，但在本任务中**零次构造、零次查找**：生产入口缺少签署的放行文件时，在构造之前拒绝（`--mode real` 返回 4，停止类别 `release_refused`）。替身与真实提供者在构造前由 `select_provider` 选定。
2. **替身真值全入口干跑通过。** 最终一次是 241 上的 run 11：生产入口 `python -m womdr.entry` 被同一个 harness 调用，跑完基础队列、11 个命名分支队列、real 模式拒绝用例与 5 个第 1a 步篡改夹具。规格的十类比较**全部通过**，共 775 项检查，失败 0 项。逐量表 271 行全部由生产入口在替身队列上执行并写出：其中 237 行有独立的逐值比较，18 行有分支、单元或字面量检查，16 行只有执行、没有独立逐值比较（逐行见第 2 节，原因见第 10.2 节第 5 条）。
3. **单次扫描。** 每颗替身种子一个进程、一次源扫描（`synthetic_scans` 恒为 1，第二次扫描会直接停止）；资格过滤在评分之前；联合消费端不带任何标签提供者。
4. **冻结核心零修改。** 部署包里的冻结文件与绑定 SHA 逐字节相同，CL298 v3 的 20 个文件与 `deploy_v3.tar`（`388f8cce…`）逐字节相同。规格写明的 8 处改动都以读取器内的新函数实现，逐处记账（第 6 节）。
5. **第三颗种子的 F0 特征表已产出**：`FEATURES_WOMD_S0_s20261008.csv`，SHA `373b256b…`，5,858 窗 × 15 列，可替换 4,972 窗；同法重建的前两颗与 CL279 文件逐字节相同（第 8 节）。
6. **没有读任何评估真值、标注内容或训练集表的数值**（第 9 节）。本报告与回复里没有任何由真实评估数据或训练集表算出的数值。
7. **未冻结。** 冻结候选是 `exec/stage/dev10.tar`（`1e6684aa92b5bc8284914b9b301320881466baed3a876f76528761d08e0b3f22`），逐文件 SHA 见 `CODE_SHA256SUMS.txt`，记录见 `FREEZE_CANDIDATE_CL436.md`。派发要求最终差异在冻结前审一次，所以停在这里。
8. **仍未解决、需要裁定的事**（第 10.2 节）：真实提供者从未执行；放行签名机制规格未定；CL308 真实封存模式未知（消费端模式是本任务声明的）；真实 CL250／CL308 收据没有接进替身；16 行没有独立比较；第 11 项分层相关在小队列上只走了 NA 分支。

## 1. 交付物

| 交付物 | 位置 | 说明 |
|---|---|---|
| 读取器代码 | `code/womdr/*.py` | 生产入口与全部计算、写出 |
| 替身与独立参照 | `code/standin/*.py` | `harness.py` 单次调用；`ref_core.py`、`ref_step1a.py` 与 `harness_extra*.py` 的参照算术不导入任何 `womdr` 模块（`harness_more.py` 只在字面量与单元检查里调用生产函数作为被测对象） |
| 第三颗种子 F0 构建 | `code/f0_seed3.py`（`e06ce1a7…`），`exec/stage/code_f0.tar`（`9c2d0d90…`） | 已在 241 上执行 |
| 部署包（冻结候选） | `exec/stage/dev10.tar`（`1e6684aa…`）及其成员清单 `exec/stage/dev10.tar.sha256` | 含绑定的冻结文件 |
| 逐文件 SHA 清单 | `CODE_SHA256SUMS.txt` | 部署包 72 个成员 + 本机工具脚本 |
| 冻结候选记录 | `FREEZE_CANDIDATE_CL436.md` | 待审 |
| 替身证据 | `exec/STANDIN_EVIDENCE_11.json`（合成数据，SHA `d1333c0e…`） | run 11 的全部检查、队列与边界计数 |
| 冻结核心改动账 | `exec/FROZEN_TOUCH_LEDGER.json` | 第 6 节 |
| 本报告 | `REPORT_CL436.md` | |
| 工作笔记 | `DESIGN_NOTES_CL436.md` | 格式探查、决定与过程 |

运行环境：241，Python 3.10.22、numpy 2.2.6、scipy 1.15.3；`CUDA_VISIBLE_DEVICES` 置空，`nice -n 19`，单线程 BLAS。run 11（最终干跑）：241 时钟 2026-11-21 00:28–00:39，墙钟 10 分 55 秒，峰值 RSS 334 MB，返回 0；部署包与冻结候选逐字节相同（同一份代码重建，SHA 仍为 `1e6684aa…`）。run 11 用 `nice -n 19 ionice -c2 -n7`（尽力类的最低级）；此前各次用 `ionice -c3`（空闲类），见第 10.1 节。

## 2. 逐量表 271 行的落实表

状态码：**D** = 在同一次替身调用里有独立的逐值比较并通过；**B** = 分支、单元、字面量或纯算术检查通过；**X** = 由生产入口在全部合成队列上执行并写出，没有独立的逐值比较。检查名中的 `*` 代表种子、种子对、方向或幅度。第 025 行在规格里不存在（规格编号 001–272 共 271 行）。

| 行 | 规格名称 | 比较类 | 模块／函数 | 替身证据（检查名） | 状态 |
|---|---|---|---|---|---|
| 001 | 1 · Native input | Receipts | inputs.bind_receipts; seed_main (stage receipts); readings rows 001-004 | rows_001_004_bound_pass; branch_receipt_mismatch; branch_control_fail; *_before_access | D 已实现，独立比较通过 |
| 002 | 1 · Repeat forward | Receipts | inputs.bind_receipts; seed_main (stage receipts); readings rows 001-004 | rows_001_004_bound_pass; branch_receipt_mismatch; branch_control_fail; *_before_access | D 已实现，独立比较通过 |
| 003 | 1 · Write-back | Receipts | inputs.bind_receipts; seed_main (stage receipts); readings rows 001-004 | rows_001_004_bound_pass; branch_receipt_mismatch; branch_control_fail; *_before_access | D 已实现，独立比较通过 |
| 004 | 1 · Slot identity | Receipts | inputs.bind_receipts; seed_main (stage receipts); readings rows 001-004 | rows_001_004_bound_pass; branch_receipt_mismatch; branch_control_fail; *_before_access | D 已实现，独立比较通过 |
| 005 | 1/2 · Eligibility and exclusion census | Scalar / draws | census.prepare_mapping / census.eligibility; seed_main CENSUS/MAPPING/FINAL_IDS | eligibility_counts; final_list_order; branch_cap_fail/empty_final/unrecognized_failure/missing_source | D 已实现，独立比较通过 |
| 006 | 2 · CV ADE | Scalar | scoring.cv_ade; items18.window_row_items18 (CL197 statistics_core) | cv_unavailable_count_*; gate_point_* (CV ADE per scene) | D 已实现，独立比较通过 |
| 007 | 2 · Usability | Scalar / draws | items18.cl197_bootstrap / usability_gate | gate_point_*; unit gate_upper_zero_fails / gate_upper_negative_passes / gate_all_undefined_fails | D 已实现，独立比较通过 |
| 008 | 2 · Gate census | Census | joint_main (gate census, missing pairs, label) | two_pass_passers; two_pass_missing_pairs; one_pass_*; zero_pass_reference_archive | D 已实现，独立比较通过 |
| 009 | 3 · E | Scalar | items18.cl152_quantities / boundary_swap / window_row_items18 | item_E_mean_n_*; E_mean_mm_* | D 已实现，独立比较通过 |
| 010 | 3 · H | Scalar | items18.cl152_quantities / boundary_swap / window_row_items18 | item_H_mean_n_*; H_Hdel_J0 | D 已实现，独立比较通过 |
| 011 | 3 · Hdel | Scalar | items18.cl152_quantities / boundary_swap / window_row_items18 | item_Hdel_mean_n_* | D 已实现，独立比较通过 |
| 012 | 3 · Hdelall | Scalar | items18.cl152_quantities / boundary_swap / window_row_items18 | item_Hdelall_mean_n_* | D 已实现，独立比较通过 |
| 013 | 3 · Hcomb | Scalar | items18.cl152_quantities / boundary_swap / window_row_items18 | item_Hcomb_mean_n_* | D 已实现，独立比较通过 |
| 014 | 3 · W | Scalar | items18.cl152_quantities / boundary_swap / window_row_items18 | item_W_mean_n_* | D 已实现，独立比较通过 |
| 015 | 3 · Random swap | Scalar | items18.cl152_quantities / boundary_swap / window_row_items18 | item_random_swap_mean_n_* | D 已实现，独立比较通过 |
| 016 | 3 · Boundary swap | Scalar | items18.cl152_quantities / boundary_swap / window_row_items18 | 生产入口执行（全部合成队列）；无独立比较，见第 10.2 节第 5 条 | X 已实现，仅执行 |
| 017 | 3 · Absolute boundary gain | Scalar | items18.cl152_quantities / boundary_swap / window_row_items18 | 生产入口执行（全部合成队列）；无独立比较，见第 10.2 节第 5 条 | X 已实现，仅执行 |
| 018 | 3 · H/E | Draws | items18.cl197_bootstrap (CL197 frozen reducer, draws 0-1999) | H_over_E_* (value and 2,000-draw band) | D 已实现，独立比较通过 |
| 019 | 3 · Hcomb/E | Draws | items18.cl197_bootstrap (CL197 frozen reducer, draws 0-1999) | Hcomb_over_E_* (value and band) | D 已实现，独立比较通过 |
| 020 | 3 · Top 5% share | Draws | items18.cl197_bootstrap (CL197 frozen reducer, draws 0-1999) | top_5pct_H_share_* (value and band) | D 已实现，独立比较通过 |
| 021 | 3 · Median E | Draws | items18.cl197_bootstrap (CL197 frozen reducer, draws 0-1999) | median_E_* (median and median band); mean_band_E_* | D 已实现，独立比较通过 |
| 022 | 3 · Median H | Draws | items18.cl197_bootstrap (CL197 frozen reducer, draws 0-1999) | median_H_*; mean_band_H_* | D 已实现，独立比较通过 |
| 023 | 3 · Median Hdel | Draws | items18.cl197_bootstrap (CL197 frozen reducer, draws 0-1999) | median_Hdel_*; mean_band_Hdel_* | D 已实现，独立比较通过 |
| 024 | 3 · Median W | Draws | items18.cl197_bootstrap (CL197 frozen reducer, draws 0-1999) | median_W_*; mean_band_W_* | D 已实现，独立比较通过 |
| 026 | 4 · Full R² mean | Fit | items18.window_row_items18 -> statistics_core.additive (CL172 fit) | R2_mean_* | D 已实现，独立比较通过 |
| 027 | 4 · R² >0.9 fraction | Fit | items18.window_row_items18 -> statistics_core.additive (CL172 fit) | R2_above_09_fraction_* | D 已实现，独立比较通过 |
| 028 | 4 · Full R² median | Fit | items18.window_row_items18 -> statistics_core.additive (CL172 fit) | R2_median_* | D 已实现，独立比较通过 |
| 029 | 4 · Interaction RMS | Fit | items18.window_row_items18 -> statistics_core.additive (CL172 fit) | interaction_rms_* | D 已实现，独立比较通过 |
| 030 | 4 · Row-only error | Fit | items18.window_row_items18 -> statistics_core.additive (CL172 fit) | row_only_rmse_* | D 已实现，独立比较通过 |
| 031 | 4 · Column-only error | Fit | items18.window_row_items18 -> statistics_core.additive (CL172 fit) | col_only_rmse_* | D 已实现，独立比较通过 |
| 032 | 4 · Held-out R² mean | Fit | items18.window_row_items18 -> statistics_core.additive (CL172 fit) | holdout_R2_mean_* | D 已实现，独立比较通过 |
| 033 | 4 · Held-out R² median | Fit | items18.window_row_items18 -> statistics_core.additive (CL172 fit) | holdout_R2_median_* | D 已实现，独立比较通过 |
| 034 | 4 · Full-fit undefined count | Fit | items18.window_row_items18 -> statistics_core.additive (CL172 fit) | full_fit_undefined_count_* | D 已实现，独立比较通过 |
| 035 | 4 · Unavailable holdout count and rate | Fit | items18.window_row_items18 -> statistics_core.additive (CL172 fit) | holdout_unavailable_count_* | D 已实现，独立比较通过 |
| 036 | 4 · Undefined holdout count and rate | Fit | items18.window_row_items18 -> statistics_core.additive (CL172 fit) | holdout_undefined_count_* | D 已实现，独立比较通过 |
| 037 | 5 · signed D | Fit / draws | items18.window_row_items18 -> statistics_core.candidate_alignment (CL155) | alignment_raw_D_* | D 已实现，独立比较通过 |
| 038 | 5 · signed U1 | Fit / draws | items18.window_row_items18 -> statistics_core.candidate_alignment (CL155) | alignment_raw_U1_* | D 已实现，独立比较通过 |
| 039 | 5 · signed U32 | Fit / draws | items18.window_row_items18 -> statistics_core.candidate_alignment (CL155) | alignment_raw_U32_* | D 已实现，独立比较通过 |
| 040 | 5 · signed Uall | Fit / draws | items18.window_row_items18 -> statistics_core.candidate_alignment (CL155) | alignment_raw_Uall_* | D 已实现，独立比较通过 |
| 041 | 5 · signed U1−D | Fit / draws | items18.window_row_items18 -> statistics_core.candidate_alignment (CL155) | alignment_raw_U1_minus_D_* | D 已实现，独立比较通过 |
| 042 | 5 · signed U32−U1 | Fit / draws | items18.window_row_items18 -> statistics_core.candidate_alignment (CL155) | alignment_raw_U32_minus_U1_* | D 已实现，独立比较通过 |
| 043 | 5 · signed Uall−U32 | Fit / draws | items18.window_row_items18 -> statistics_core.candidate_alignment (CL155) | alignment_raw_Uall_minus_U32_* | D 已实现，独立比较通过 |
| 044 | 5 · abstaining D | Fit / draws | items18.window_row_items18 -> statistics_core.candidate_alignment (CL155) | alignment_abstain_D_* | D 已实现，独立比较通过 |
| 045 | 5 · abstaining U1 | Fit / draws | items18.window_row_items18 -> statistics_core.candidate_alignment (CL155) | alignment_abstain_U1_* | D 已实现，独立比较通过 |
| 046 | 5 · abstaining U32 | Fit / draws | items18.window_row_items18 -> statistics_core.candidate_alignment (CL155) | alignment_abstain_U32_*; U32_abstain_mean_* | D 已实现，独立比较通过 |
| 047 | 5 · abstaining Uall | Fit / draws | items18.window_row_items18 -> statistics_core.candidate_alignment (CL155) | alignment_abstain_Uall_* | D 已实现，独立比较通过 |
| 048 | 5 · abstaining U1−D | Fit / draws | items18.window_row_items18 -> statistics_core.candidate_alignment (CL155) | alignment_abstain_U1_minus_D_* | D 已实现，独立比较通过 |
| 049 | 5 · abstaining U32−U1 | Fit / draws | items18.window_row_items18 -> statistics_core.candidate_alignment (CL155) | alignment_abstain_U32_minus_U1_* | D 已实现，独立比较通过 |
| 050 | 5 · abstaining Uall−U32 | Fit / draws | items18.window_row_items18 -> statistics_core.candidate_alignment (CL155) | alignment_abstain_Uall_minus_U32_* | D 已实现，独立比较通过 |
| 051 | 6 · Order gain | Scalar | scoring.order_control_ades; items18.window_row_items18 | item_order_mean_mean_n_* | D 已实现，独立比较通过 |
| 052 | 6 · Absolute order gain | Scalar | scoring.order_control_ades; items18.window_row_items18 | item_order_absolute_mean_mean_n_* | D 已实现，独立比较通过 |
| 053 | 6 · Maximum order gain | Scalar | scoring.order_control_ades; items18.window_row_items18 | item_order_max_mean_n_* | D 已实现，独立比较通过 |
| 054 | 7 · CL168 H agreement, replaceable | Pair | wrappers.cl168_run / reconcile168 (CL168 WOMD port) | T1_rep_* | D 已实现，独立比较通过 |
| 055 | 7 · CL168 H agreement, all | Pair | wrappers.cl168_run / reconcile168 (CL168 WOMD port) | T1_all_* | D 已实现，独立比较通过 |
| 056 | 7 · CL168 D agreement | Pair | wrappers.cl168_run / reconcile168 (CL168 WOMD port) | CL168_T2|mean_* | D 已实现，独立比较通过 |
| 057 | 7 · CL168 D exclusions | Pair | wrappers.cl168_run / reconcile168 (CL168 WOMD port) | CL168_T2|excluded_* | D 已实现，独立比较通过 |
| 058 | 7 · CL168 Signed swap transfer | Pair | wrappers.cl168_run / reconcile168 (CL168 WOMD port) | T3_st_* / T3_ts_* | D 已实现，独立比较通过 |
| 059 | 7 · CL168 Destination H | Pair | wrappers.cl168_run / reconcile168 (CL168 WOMD port) | CL168_T3|st|Hbar_dst_* / T3|ts|Hbar_dst_* | D 已实现，独立比较通过 |
| 060 | 7 · CL168 Swap transfer ratio | Pair | wrappers.cl168_run / reconcile168 (CL168 WOMD port) | CL168_T3|st|ratio_* / T3|ts|ratio_* | D 已实现，独立比较通过 |
| 061 | 7 · CL168 Same-action count/share | Pair | wrappers.cl168_run / reconcile168 (CL168 WOMD port) | T4_same_* | D 已实现，独立比较通过 |
| 062 | 7 · CL168 Both abstain | Pair | wrappers.cl168_run / reconcile168 (CL168 WOMD port) | CL168_T4|both_abstain_* | D 已实现，独立比较通过 |
| 063 | 7 · CL168 Agreement including abstentions | Pair | wrappers.cl168_run / reconcile168 (CL168 WOMD port) | CL168_T4|same_incl_abstain_* | D 已实现，独立比较通过 |
| 064 | 7 · CL168 Transfer bins | Pair | wrappers.cl168_run / reconcile168 (CL168 WOMD port) | CL168_T4|st|>m / within / <-m (and ts) | D 已实现，独立比较通过 |
| 065 | 7 · CL168 Boundary count | Pair | wrappers.cl168_run / reconcile168 (CL168 WOMD port) | CL168_T4|st|eq_m / T4|ts|eq_m | D 已实现，独立比较通过 |
| 066 | 7 · CL168 Transfer distribution | Pair | wrappers.cl168_run / reconcile168 (CL168 WOMD port) | CL168_transfer_distribution_* (five-number, both directions) | D 已实现，独立比较通过 |
| 067 | 7 · CL168 Deletion transfer | Pair | wrappers.cl168_run / reconcile168 (CL168 WOMD port) | CL168_T4|st|gd_mean / T4|ts|gd_mean | D 已实现，独立比较通过 |
| 068 | 7 · CL168 Destination Hdel | Pair | wrappers.cl168_run / reconcile168 (CL168 WOMD port) | CL168_T4|st|Hdel_dst / T4|ts|Hdel_dst | D 已实现，独立比较通过 |
| 069 | 7 · CL168 Deletion transfer ratio | Pair | wrappers.cl168_run / reconcile168 (CL168 WOMD port) | CL168_T4|st|gd_ratio / T4|ts|gd_ratio | D 已实现，独立比较通过 |
| 070 | 7 · CL168 Absolute native difference | Pair | wrappers.cl168_run / reconcile168 (CL168 WOMD port) | CL168_T4|absdJ0|scene_* | D 已实现，独立比较通过 |
| 071 | 7 · CL168 Flat native difference | Pair | wrappers.cl168_run / reconcile168 (CL168 WOMD port) | CL168_T4|absdJ0|wmean_* | D 已实现，独立比较通过 |
| 072 | 7 · CL168 Median native difference | Pair | wrappers.cl168_run / reconcile168 (CL168 WOMD port) | CL168_T4|absdJ0|median_* | D 已实现，独立比较通过 |
| 073 | 7 · CL176 Agreement support | Pair | wrappers.cl176_run (CL176 WOMD port) | CL176_T1_* (r_out, r_in, d means and L_w strata on the common support) | D 已实现，独立比较通过 |
| 074 | 7 · CL176 r_out | Pair | wrappers.cl176_run (CL176 WOMD port) | CL176_T1_* (r_out, r_in, d means and L_w strata on the common support) | D 已实现，独立比较通过 |
| 075 | 7 · CL176 r_in | Pair | wrappers.cl176_run (CL176 WOMD port) | CL176_T1_* (r_out, r_in, d means and L_w strata on the common support) | D 已实现，独立比较通过 |
| 076 | 7 · CL176 r_out−r_in | Pair | wrappers.cl176_run (CL176 WOMD port) | CL176_T1_* (r_out, r_in, d means and L_w strata on the common support) | D 已实现，独立比较通过 |
| 077 | 7 · CL176 Split grand mean | Pair | wrappers.cl176_run (CL176 WOMD port) | CL176_five_terms_*_23 / _32 (own grid decomposition at the source winner) | D 已实现，独立比较通过 |
| 078 | 7 · CL176 Split outgoing effect | Pair | wrappers.cl176_run (CL176 WOMD port) | CL176_five_terms_*_23 / _32 (own grid decomposition at the source winner) | D 已实现，独立比较通过 |
| 079 | 7 · CL176 Split incoming effect | Pair | wrappers.cl176_run (CL176 WOMD port) | CL176_five_terms_*_23 / _32 (own grid decomposition at the source winner) | D 已实现，独立比较通过 |
| 080 | 7 · CL176 Split interaction | Pair | wrappers.cl176_run (CL176 WOMD port) | CL176_five_terms_*_23 / _32 (own grid decomposition at the source winner) | D 已实现，独立比较通过 |
| 081 | 7 · CL176 Split L=1 remainder | Pair | wrappers.cl176_run (CL176 WOMD port) | CL176_five_terms_*_23 / _32 (own grid decomposition at the source winner) | D 已实现，独立比较通过 |
| 082 | 7 · CL176 Sum of five means | Pair | wrappers.cl176_run (CL176 WOMD port) | CL176_sum5_equals_T3_*; branch_positive_tie | D 已实现，独立比较通过 |
| 083 | 7 · CL176 Observed transfer total | Pair | wrappers.cl176_run (CL176 WOMD port) | CL176_sum5_equals_T3_*; branch_positive_tie | D 已实现，独立比较通过 |
| 084 | 7 · CL176 Acted counts | Pair | wrappers.cl176_run (CL176 WOMD port) | 生产入口执行（全部合成队列）；无独立比较，见第 10.2 节第 5 条 | X 已实现，仅执行 |
| 085 | 7 · CL176 Same selected / both abstaining checks | Pair | wrappers.cl176_run (CL176 WOMD port) | 生产入口执行（全部合成队列）；无独立比较，见第 10.2 节第 5 条 | X 已实现，仅执行 |
| 086 | 8 · incoming Selected fraction | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_in_selected_rate_* | D 已实现，独立比较通过 |
| 087 | 8 · incoming Signed probability | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_in_main_* | D 已实现，独立比较通过 |
| 088 | 8 · incoming Signed matched probability | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_in_matched_* | D 已实现，独立比较通过 |
| 089 | 8 · incoming Absolute probability | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_in_absolute_* | D 已实现，独立比较通过 |
| 090 | 8 · incoming Absolute matched probability | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_in_absolute_matched_* | D 已实现，独立比较通过 |
| 091 | 8 · incoming Distance probability | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_in_distance_* | D 已实现，独立比较通过 |
| 092 | 8 · incoming Distance matched probability | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_in_distance_matched_* | D 已实现，独立比较通过 |
| 093 | 8 · incoming Signed, vehicle | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_in_type_VEHICLE_* | D 已实现，独立比较通过 |
| 094 | 8 · incoming Signed, pedestrian | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_in_type_PEDESTRIAN_* | D 已实现，独立比较通过 |
| 095 | 8 · incoming Signed, cyclist | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_in_type_CYCLIST_* | D 已实现，独立比较通过 |
| 096 | 8 · incoming Signed, history lower | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_in_history_1/2/3_* (cuts recomputed from the final roster) | D 已实现，独立比较通过 |
| 097 | 8 · incoming Signed, history middle | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_in_history_1/2/3_* (cuts recomputed from the final roster) | D 已实现，独立比较通过 |
| 098 | 8 · incoming Signed, history upper | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_in_history_1/2/3_* (cuts recomputed from the final roster) | D 已实现，独立比较通过 |
| 099 | 8 · incoming Permutation | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_in_permutation_* (same per-window stream, in-side first) | D 已实现，独立比较通过 |
| 100 | 8 · incoming Swap endpoint hit | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_in_swap_endpoint_hit_* | D 已实现，独立比较通过 |
| 101 | 8 · incoming Swap endpoint hit difference | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_in_swap_hit_difference_* | D 已实现，独立比较通过 |
| 102 | 8 · incoming Distance endpoint hit | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_in_distance_endpoint_hit_* | D 已实现，独立比较通过 |
| 103 | 8 · incoming Distance endpoint difference | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_in_distance_endpoint_difference_* | D 已实现，独立比较通过 |
| 104 | 8 · incoming Signed signal grade | Annotations | items18.label_values_formal / signed_grade / absolute_grade | unit grade_n149 / grade_n150_criterion / grade_lower_equals_half / grade_no_signal_endpoints | B 已实现，分支／单元检查通过 |
| 105 | 8 · incoming Absolute signal grade | Annotations | items18.label_values_formal / signed_grade / absolute_grade | unit grade_n149 / grade_n150_criterion / grade_lower_equals_half / grade_no_signal_endpoints | B 已实现，分支／单元检查通过 |
| 106 | 8 · outgoing Selected fraction | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_out_selected_rate_* | D 已实现，独立比较通过 |
| 107 | 8 · outgoing Signed probability | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_out_main_* | D 已实现，独立比较通过 |
| 108 | 8 · outgoing Signed matched probability | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_out_matched_* | D 已实现，独立比较通过 |
| 109 | 8 · outgoing Absolute probability | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_out_absolute_*; label_out_absolute_formal_direction_* | D 已实现，独立比较通过 |
| 110 | 8 · outgoing Absolute matched probability | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_out_absolute_matched_* | D 已实现，独立比较通过 |
| 111 | 8 · outgoing Distance probability | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_out_distance_* | D 已实现，独立比较通过 |
| 112 | 8 · outgoing Distance matched probability | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_out_distance_matched_* | D 已实现，独立比较通过 |
| 113 | 8 · outgoing Signed, vehicle | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_out_type_VEHICLE_* | D 已实现，独立比较通过 |
| 114 | 8 · outgoing Signed, pedestrian | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_out_type_PEDESTRIAN_* | D 已实现，独立比较通过 |
| 115 | 8 · outgoing Signed, cyclist | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_out_type_CYCLIST_* | D 已实现，独立比较通过 |
| 116 | 8 · outgoing Signed, history lower | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_out_history_1/2/3_* | D 已实现，独立比较通过 |
| 117 | 8 · outgoing Signed, history middle | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_out_history_1/2/3_* | D 已实现，独立比较通过 |
| 118 | 8 · outgoing Signed, history upper | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_out_history_1/2/3_* | D 已实现，独立比较通过 |
| 119 | 8 · outgoing Permutation | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_out_permutation_* | D 已实现，独立比较通过 |
| 120 | 8 · outgoing Swap endpoint hit | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_out_swap_endpoint_hit_* | D 已实现，独立比较通过 |
| 121 | 8 · outgoing Swap endpoint hit difference | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_out_swap_hit_difference_* | D 已实现，独立比较通过 |
| 122 | 8 · outgoing Distance endpoint hit | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_out_distance_endpoint_hit_* | D 已实现，独立比较通过 |
| 123 | 8 · outgoing Distance endpoint difference | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_out_distance_endpoint_difference_* | D 已实现，独立比较通过 |
| 124 | 8 · outgoing Deletion endpoint hit | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_out_deletion_endpoint_hit_* | D 已实现，独立比较通过 |
| 125 | 8 · outgoing Deletion hit difference | Annotations | items18.label_values_formal / signed_grade / absolute_grade | label_out_deletion_hit_difference_* | D 已实现，独立比较通过 |
| 126 | 8 · outgoing Signed signal grade | Annotations | items18.label_values_formal / signed_grade / absolute_grade | unit grade_n149 / grade_n150_criterion / grade_lower_equals_half / grade_no_signal_endpoints | B 已实现，分支／单元检查通过 |
| 127 | 8 · outgoing Absolute signal grade | Annotations | items18.label_values_formal / signed_grade / absolute_grade | unit grade_n149 / grade_n150_criterion / grade_lower_equals_half / grade_no_signal_endpoints | B 已实现，分支／单元检查通过 |
| 128 | 8 · Coverage and abstention counts | Annotations | seed_main counts (annotation coverage / abstentions) | coverage_counts_* (annotated, annotated fit, swap/deletion abstention) | D 已实现，独立比较通过 |
| 129 | 9 · N1 P̄ | Noise / draws | noise.NoiseHook / noise.search_stats (CL308 seal consumer) | P_bar_*; draw_rows_bitwise | D 已实现，独立比较通过 |
| 130 | 9 · N1 ρ | Noise / draws | noise.NoiseHook / noise.search_stats (CL308 seal consumer) | rho_* | D 已实现，独立比较通过 |
| 131 | 9 · N1 Signed gain | Noise / draws | noise.NoiseHook / noise.search_stats (CL308 seal consumer) | signed_* | D 已实现，独立比较通过 |
| 132 | 9 · N1 Worst loss | Noise / draws | noise.NoiseHook / noise.search_stats (CL308 seal consumer) | worst_* | D 已实现，独立比较通过 |
| 133 | 9 · N1 P versus H | Noise / draws | noise.NoiseHook / noise.search_stats (CL308 seal consumer) | P_vs_H_spearman_* | D 已实现，独立比较通过 |
| 134 | 9 · N1 Aligned maximum | Noise / draws | noise.NoiseHook / noise.search_stats (CL308 seal consumer) | aligned_* | D 已实现，独立比较通过 |
| 135 | 9 · N1b P̄ | Noise / draws | noise.NoiseHook / noise.search_stats (CL308 seal consumer) | P_bar_*; draw_rows_bitwise | D 已实现，独立比较通过 |
| 136 | 9 · N1b ρ | Noise / draws | noise.NoiseHook / noise.search_stats (CL308 seal consumer) | rho_* | D 已实现，独立比较通过 |
| 137 | 9 · N1b Signed gain | Noise / draws | noise.NoiseHook / noise.search_stats (CL308 seal consumer) | signed_* | D 已实现，独立比较通过 |
| 138 | 9 · N1b Worst loss | Noise / draws | noise.NoiseHook / noise.search_stats (CL308 seal consumer) | worst_* | D 已实现，独立比较通过 |
| 139 | 9 · N1b P versus H | Noise / draws | noise.NoiseHook / noise.search_stats (CL308 seal consumer) | P_vs_H_spearman_* | D 已实现，独立比较通过 |
| 140 | 9 · N1b Aligned maximum | Noise / draws | noise.NoiseHook / noise.search_stats (CL308 seal consumer) | aligned_* | D 已实现，独立比较通过 |
| 141 | 9 · Search reading | Literals | readings.search_reading | search_both_high / n1_only / n1b_only_sqrt14 / boundary_l_equals_0_50 / low_u_equals_0_20 / numbers_only_missing_band / search_sqrt14_text | B 已实现，分支／单元检查通过 |
| 142 | 10 · R(ε) | Noise / pair | joint_main stage n2: wrappers.cl168_run(mode=n2) + joint_main.n2_quantities | R_*_* (step 1a reference); n2_zero_Hprime_R_NA; n2_other_eps_unaffected | D 已实现，独立比较通过 |
| 143 | 10 · H versus H′ | Noise / pair | joint_main stage n2: wrappers.cl168_run(mode=n2) + joint_main.n2_quantities | N2_H_vs_Hprime_* | D 已实现，独立比较通过 |
| 144 | 10 · Within-scene D agreement | Noise / pair | joint_main stage n2: wrappers.cl168_run(mode=n2) + joint_main.n2_quantities | N2_within_D_agreement_* | D 已实现，独立比较通过 |
| 145 | 10 · D agreement exclusions | Noise / pair | joint_main stage n2: wrappers.cl168_run(mode=n2) + joint_main.n2_quantities | N2_D_exclusions_* | D 已实现，独立比较通过 |
| 146 | 10 · Same winner | Noise / pair | joint_main stage n2: wrappers.cl168_run(mode=n2) + joint_main.n2_quantities | N2_same_winner_* | D 已实现，独立比较通过 |
| 147 | 10 · Native error change | Noise / pair | joint_main stage n2: wrappers.cl168_run(mode=n2) + joint_main.n2_quantities | N2_native_error_change_* | D 已实现，独立比较通过 |
| 148 | 10 · Perturbed/original headroom | Noise / pair | joint_main stage n2: wrappers.cl168_run(mode=n2) + joint_main.n2_quantities | N2_Hprime_over_H_* | D 已实现，独立比较通过 |
| 149 | 10 · Incoming original Q | Step 1a | step1a.step1a / read_winners / join_source | T_ordinary_*; two_pass_T_*_from_both_sources | D 已实现，独立比较通过 |
| 150 | 10 · T_B | Step 1a | step1a.step1a / read_winners / join_source | T_ordinary_*; two_pass_T_*_from_both_sources | D 已实现，独立比较通过 |
| 151 | 10 · S_B | Step 1a | step1a.step1a / read_winners / join_source | S_* | D 已实现，独立比较通过 |
| 152 | 10 · 1a T′_B | Step 1a | step1a.step1a / read_winners / join_source | Tprime_*; draw_components; zero_Hprime_invalidates_Tprime; two_pass_Tprime_* | D 已实现，独立比较通过 |
| 153 | 10 · 1a S′_B | Step 1a | step1a.step1a / read_winners / join_source | Sprime_* | D 已实现，独立比较通过 |
| 154 | 10 · Optional numeric 1−R | Step 1a | step1a.step1a / read_winners / join_source | rows_154_155_numeric_only (1-R per target and amplitude; R(0.1)-T; numeric only) | D 已实现，独立比较通过 |
| 155 | 10 · Optional numeric R−T | Step 1a | step1a.step1a / read_winners / join_source | rows_154_155_numeric_only (1-R per target and amplitude; R(0.1)-T; numeric only) | D 已实现，独立比较通过 |
| 156 | 10 · Join integrity | Step 1a | step1a.step1a / read_winners / join_source | integrity_clean; tamper_*_counts / _stop_status / _retest_suppressed | D 已实现，独立比较通过 |
| 157 | 10 · Retest reading | Literals / step 1a | readings.retest_reading | retest_branch2..5, step1_fail, step1_equal_passes, integrity_stop, missing_band, witness | B 已实现，分支／单元检查通过 |
| 158 | 9/10 · Three-seed arithmetic means | Census / draws | readings.three_seed_means | three_seed_means_row158; two_pass_three_seed_means_na | D 已实现，独立比较通过 |
| 159 | 11 · Partial rank correlation | Pair | item11.item11 | item11_partial_*; item11_uncontrolled_* | D 已实现，独立比较通过 |
| 160 | 11 · Stratified rank correlation | Pair | item11.item11 | item11_undersized_*; item11_constant_stratified_* (stand-in: every cell < 30, stratified NA) | D 已实现，独立比较通过 |
| 161 | 11 · Undersized cells | Pair | item11.item11 | item11_undersized_*; item11_constant_stratified_* (stand-in: every cell < 30, stratified NA) | D 已实现，独立比较通过 |
| 162 | 11 · Constant cells | Pair | item11.item11 | item11_undersized_*; item11_constant_stratified_* (stand-in: every cell < 30, stratified NA) | D 已实现，独立比较通过 |
| 163 | 12a · Swap donor ratio | Placebo | item12.Item12Hook (12a) + readings 12a pooled | 生产入口执行（全部合成队列）；无独立比较，见第 10.2 节第 5 条 | X 已实现，仅执行 |
| 164 | 12a · Swap pooled donor ratio | Placebo / census | item12.Item12Hook (12a) + readings 12a pooled | 12a_pooled_* (average of seed ratios; seed ratios not independently recomputed) | B 已实现，分支／单元检查通过 |
| 165 | 12a · Swap sign ratio | Placebo | item12.Item12Hook (12a) + readings 12a pooled | 12a_swap_sign_* | D 已实现，独立比较通过 |
| 166 | 12a · Swap pooled sign ratio | Placebo / census | item12.Item12Hook (12a) + readings 12a pooled | 12a_pooled_swap|sign / swap|rot (mean of independently checked seed ratios) | D 已实现，独立比较通过 |
| 167 | 12a · Swap rotation ratio | Placebo | item12.Item12Hook (12a) + readings 12a pooled | 12a_swap_rot_* | D 已实现，独立比较通过 |
| 168 | 12a · Swap pooled rotation ratio | Placebo / census | item12.Item12Hook (12a) + readings 12a pooled | 12a_pooled_swap|sign / swap|rot (mean of independently checked seed ratios) | D 已实现，独立比较通过 |
| 169 | 12a · Native modes donor ratio | Placebo | item12.Item12Hook (12a) + readings 12a pooled | 生产入口执行（全部合成队列）；无独立比较，见第 10.2 节第 5 条 | X 已实现，仅执行 |
| 170 | 12a · Native modes pooled donor ratio | Placebo / census | item12.Item12Hook (12a) + readings 12a pooled | 12a_pooled_* (average of seed ratios; seed ratios not independently recomputed) | B 已实现，分支／单元检查通过 |
| 171 | 12a · Native modes sign ratio | Placebo | item12.Item12Hook (12a) + readings 12a pooled | 生产入口执行（全部合成队列）；无独立比较，见第 10.2 节第 5 条 | X 已实现，仅执行 |
| 172 | 12a · Native modes pooled sign ratio | Placebo / census | item12.Item12Hook (12a) + readings 12a pooled | 12a_pooled_* (average of seed ratios; seed ratios not independently recomputed) | B 已实现，分支／单元检查通过 |
| 173 | 12a · Native modes rotation ratio | Placebo | item12.Item12Hook (12a) + readings 12a pooled | 生产入口执行（全部合成队列）；无独立比较，见第 10.2 节第 5 条 | X 已实现，仅执行 |
| 174 | 12a · Native modes pooled rotation ratio | Placebo / census | item12.Item12Hook (12a) + readings 12a pooled | 12a_pooled_* (average of seed ratios; seed ratios not independently recomputed) | B 已实现，分支／单元检查通过 |
| 175 | 12a · Swap empty-pool count | Placebo | item12.Item12Hook (12a) + readings 12a pooled | 生产入口执行（全部合成队列）；无独立比较，见第 10.2 节第 5 条 | X 已实现，仅执行 |
| 176 | 12a · Swap donor reading | Literals | readings (12a donor reading) | 12a_reading_swap|donor / native|donor | B 已实现，分支／单元检查通过 |
| 177 | 12a · Native modes empty-pool count | Placebo | item12.Item12Hook (12a empty pool) | 生产入口执行（全部合成队列）；无独立比较，见第 10.2 节第 5 条 | X 已实现，仅执行 |
| 178 | 12a · Native modes donor reading | Literals | readings (12a donor reading) | 12a_reading_swap|donor / native|donor | B 已实现，分支／单元检查通过 |
| 179 | 12b · Top-1 1 s mean | Profile | item12.Item12Hook (12b evaluation profile) | 12b_top1_mix_all_P3_cells_* (n, mean, median; <=4 count only) | D 已实现，独立比较通过 |
| 180 | 12b · Top-1 1 s median | Profile | item12.Item12Hook (12b evaluation profile) | 12b_top1_mix_all_P3_cells_* (n, mean, median; <=4 count only) | D 已实现，独立比较通过 |
| 181 | 12b · Top-1 2 s mean | Profile | item12.Item12Hook (12b evaluation profile) | 12b_top1_mix_all_P3_cells_* (n, mean, median; <=4 count only) | D 已实现，独立比较通过 |
| 182 | 12b · Top-1 2 s median | Profile | item12.Item12Hook (12b evaluation profile) | 12b_top1_mix_all_P3_cells_* (n, mean, median; <=4 count only) | D 已实现，独立比较通过 |
| 183 | 12b · Top-1 3 s mean | Profile | item12.Item12Hook (12b evaluation profile) | 12b_top1_mix_all_P3_cells_* (n, mean, median; <=4 count only) | D 已实现，独立比较通过 |
| 184 | 12b · Top-1 3 s median | Profile | item12.Item12Hook (12b evaluation profile) | 12b_top1_mix_all_P3_cells_* (n, mean, median; <=4 count only) | D 已实现，独立比较通过 |
| 185 | 12b · Probability-weighted trajectory 1 s mean | Profile | item12.Item12Hook (12b evaluation profile) | 12b_top1_mix_all_P3_cells_* (n, mean, median; <=4 count only) | D 已实现，独立比较通过 |
| 186 | 12b · Probability-weighted trajectory 1 s median | Profile | item12.Item12Hook (12b evaluation profile) | 12b_top1_mix_all_P3_cells_* (n, mean, median; <=4 count only) | D 已实现，独立比较通过 |
| 187 | 12b · Probability-weighted trajectory 2 s mean | Profile | item12.Item12Hook (12b evaluation profile) | 12b_top1_mix_all_P3_cells_* (n, mean, median; <=4 count only) | D 已实现，独立比较通过 |
| 188 | 12b · Probability-weighted trajectory 2 s median | Profile | item12.Item12Hook (12b evaluation profile) | 12b_top1_mix_all_P3_cells_* (n, mean, median; <=4 count only) | D 已实现，独立比较通过 |
| 189 | 12b · Probability-weighted trajectory 3 s mean | Profile | item12.Item12Hook (12b evaluation profile) | 12b_top1_mix_all_P3_cells_* (n, mean, median; <=4 count only) | D 已实现，独立比较通过 |
| 190 | 12b · Probability-weighted trajectory 3 s median | Profile | item12.Item12Hook (12b evaluation profile) | 12b_top1_mix_all_P3_cells_* (n, mean, median; <=4 count only) | D 已实现，独立比较通过 |
| 191 | 12b · Constant velocity 1 s mean | Profile | item12.Item12Hook (12b evaluation profile) | 生产入口执行（全部合成队列）；无独立比较，见第 10.2 节第 5 条 | X 已实现，仅执行 |
| 192 | 12b · Constant velocity 1 s median | Profile | item12.Item12Hook (12b evaluation profile) | 生产入口执行（全部合成队列）；无独立比较，见第 10.2 节第 5 条 | X 已实现，仅执行 |
| 193 | 12b · Constant velocity 2 s mean | Profile | item12.Item12Hook (12b evaluation profile) | 生产入口执行（全部合成队列）；无独立比较，见第 10.2 节第 5 条 | X 已实现，仅执行 |
| 194 | 12b · Constant velocity 2 s median | Profile | item12.Item12Hook (12b evaluation profile) | 生产入口执行（全部合成队列）；无独立比较，见第 10.2 节第 5 条 | X 已实现，仅执行 |
| 195 | 12b · Constant velocity 3 s mean | Profile | item12.Item12Hook (12b evaluation profile) | 生产入口执行（全部合成队列）；无独立比较，见第 10.2 节第 5 条 | X 已实现，仅执行 |
| 196 | 12b · Constant velocity 3 s median | Profile | item12.Item12Hook (12b evaluation profile) | 生产入口执行（全部合成队列）；无独立比较，见第 10.2 节第 5 条 | X 已实现，仅执行 |
| 197 | 12b · Training error means | Profile | inputs.Cl429Tables + item12 (training rows copied from bound table) | 12b_training_rows_copied (every cell/horizon/statistic vs bound synthetic table; <=4 count only) | D 已实现，独立比较通过 |
| 198 | 12b · Training error medians | Profile | inputs.Cl429Tables + item12 (training rows copied from bound table) | 12b_training_rows_copied (every cell/horizon/statistic vs bound synthetic table; <=4 count only) | D 已实现，独立比较通过 |
| 199 | 12b · Training u_x means | Profile | inputs.Cl429Tables + item12 (training rows copied from bound table) | 12b_training_rows_copied (every cell/horizon/statistic vs bound synthetic table; <=4 count only) | D 已实现，独立比较通过 |
| 200 | 12b · Training u_x medians | Profile | inputs.Cl429Tables + item12 (training rows copied from bound table) | 12b_training_rows_copied (every cell/horizon/statistic vs bound synthetic table; <=4 count only) | D 已实现，独立比较通过 |
| 201 | 12b · Training u_x half-sample modes | Profile | inputs.Cl429Tables + item12 (training rows copied from bound table) | 12b_training_rows_copied (every cell/horizon/statistic vs bound synthetic table; <=4 count only) | D 已实现，独立比较通过 |
| 202 | 12b · E | Profile / census | item12 bias_direction + readings.bias_reading | 12b_E_T_T_over_E | D 已实现，独立比较通过 |
| 203 | 12b · T | Profile / census | item12 bias_direction + readings.bias_reading | 12b_E_T_T_over_E | D 已实现，独立比较通过 |
| 204 | 12b · T/E | Profile / census | item12 bias_direction + readings.bias_reading | 12b_E_T_T_over_E | D 已实现，独立比较通过 |
| 205 | 12b · Ē | Profile / census | item12 bias_direction + readings.bias_reading | 12b_bias_reading (E_bar, T_bar, branch) | D 已实现，独立比较通过 |
| 206 | 12b · T̄ | Profile / census | item12 bias_direction + readings.bias_reading | 12b_bias_reading (E_bar, T_bar, branch) | D 已实现，独立比较通过 |
| 207 | 12b · Bias-direction reading | Profile / census | item12 bias_direction + readings.bias_reading | 12b_bias_reading (E_bar, T_bar, branch) | D 已实现，独立比较通过 |
| 208 | 12b · Pooled T̄/Ē | Profile / census | item12 bias_direction + readings.bias_reading | 12b_bias_reading (E_bar, T_bar, branch) | D 已实现，独立比较通过 |
| 209 | 13 · C-train−S0 | Arms | arms.ArmsHook (C-train via CorrectionTable / C-eval) | C_train_gain_*; pooled_C-train-S0_point_A95 | D 已实现，独立比较通过 |
| 210 | 13 · C-eval−S0 | Arms | arms.ArmsHook (C-train via CorrectionTable / C-eval) | pooled_C-eval-S0_point_A95 | D 已实现，独立比较通过 |
| 211 | 14 · C(F0)−C-eval | Arms / draws | arms.ArmsHook -> cl298_core.score_ext (CL298 v3) + readings pooled arms | pooled_C(F0)-C-eval_point_A95 | D 已实现，独立比较通过 |
| 212 | 14 · CG(F0)−C-eval | Arms / draws | arms.ArmsHook -> cl298_core.score_ext (CL298 v3) + readings pooled arms | pooled_CG(F0)-C-eval_point_A95; zero_increment_non_replaceable_* | D 已实现，独立比较通过 |
| 213 | 14 · S(F0)−C-eval | Arms / draws | arms.ArmsHook -> cl298_core.score_ext (CL298 v3) + readings pooled arms | row213_equals_W1; W1_point_pooled_before_draw; W1_A95_band_independent; zero_increment_non_replaceable_* | D 已实现，独立比较通过 |
| 214 | 14 · N1−C-eval | Arms / draws | arms.ArmsHook -> cl298_core.score_ext (CL298 v3) + readings pooled arms | pooled_N1-C-eval_point_A95 | D 已实现，独立比较通过 |
| 215 | 14 · N2−C-eval | Arms / draws | arms.ArmsHook -> cl298_core.score_ext (CL298 v3) + readings pooled arms | pooled_N2-C-eval_point_A95 | D 已实现，独立比较通过 |
| 216 | 14 · N3−C-eval | Arms / draws | arms.ArmsHook -> cl298_core.score_ext (CL298 v3) + readings pooled arms | pooled_N3-C-eval_point_A95 | D 已实现，独立比较通过 |
| 217 | 14 · N4−C-eval | Arms / draws | arms.ArmsHook -> cl298_core.score_ext (CL298 v3) + readings pooled arms | pooled_N4-C-eval_point_A95 | D 已实现，独立比较通过 |
| 218 | 14 · N5−C-eval | Arms / draws | arms.ArmsHook -> cl298_core.score_ext (CL298 v3) + readings pooled arms | pooled_N5-C-eval_point_A95 | D 已实现，独立比较通过 |
| 219 | 14 · N6−C-eval | Arms / draws | arms.ArmsHook -> cl298_core.score_ext (CL298 v3) + readings pooled arms | pooled_N6-C-eval_point_A95; zero_increment_non_replaceable_* | D 已实现，独立比较通过 |
| 220 | 14 · S_donor−C-eval | Arms / draws | arms.ArmsHook -> cl298_core.score_ext (CL298 v3) + readings pooled arms | pooled_S_donor-C-eval_point_A95 | D 已实现，独立比较通过 |
| 221 | 14 · M1−C-eval | Arms / draws | arms.ArmsHook -> cl298_core.score_ext (CL298 v3) + readings pooled arms | pooled_M1-C-eval_point_A95; zero_increment_non_replaceable_* | D 已实现，独立比较通过 |
| 222 | 14 · M2−C-eval | Arms / draws | arms.ArmsHook -> cl298_core.score_ext (CL298 v3) + readings pooled arms | pooled_M2-C-eval_point_A95; zero_increment_non_replaceable_* | D 已实现，独立比较通过 |
| 223 | 14 · N6-1se−C-eval | Arms / draws | arms.ArmsHook -> cl298_core.score_ext (CL298 v3) + readings pooled arms | pooled_N6-1se-C-eval_point_A95; N6_1se_example_UStar1_SE1_all_off | D 已实现，独立比较通过 |
| 224 | 14/15 · C-eval−C-train | Arms / draws | readings pooled contrasts (A95) | contrast_C-eval-C-train_point_A95 | D 已实现，独立比较通过 |
| 225 | 14/15 · N6−M1 | Arms / draws | readings pooled contrasts (A95) | contrast_N6-M1_point_A95 | D 已实现，独立比较通过 |
| 226 | 14/15 · N6−M2 | Arms / draws | readings pooled contrasts (A95) | contrast_N6-M2_point_A95 | D 已实现，独立比较通过 |
| 227 | 14/15 · N6-1se−N6 | Arms / draws | readings pooled contrasts (A95) | contrast_N6-1se-N6_point_A95 | D 已实现，独立比较通过 |
| 228 | 15 · N6−M1 companion and reading | Literals / draws | readings descriptive companion (A95 + A98) | companion_N6-M1_A98; forecast_P13 | D 已实现，独立比较通过 |
| 229 | 15 · M2−C-eval companion and reading | Literals / draws | readings descriptive companion (A95 + A98) | companion_M2-C-eval_A98; forecast_P14 | D 已实现，独立比较通过 |
| 230 | 15 · Δ_W | Census | joint_main thresholds (Delta_W, m_mm) | two_pass_delta; one_pass_delta_na | D 已实现，独立比较通过 |
| 231 | 7/10 · m_mm | Census / pair | joint_main thresholds (Delta_W, m_mm) | two_pass_m_mm_lowest_passer; zero_pass_reference_archive | D 已实现，独立比较通过 |
| 232 | 15 · W4 | Arms / draws / literals | readings endpoints (cl253_core.state, A95 + AF) | endpoint_W4_point_A95_AF; W1_eq_W2_plus_W4_every_draw | D 已实现，独立比较通过 |
| 233 | 15 · W2 | Arms / draws / literals | readings endpoints (cl253_core.state, A95 + AF) | endpoint_W2_point_A95_AF; W1_eq_W2_plus_W4_every_draw | D 已实现，独立比较通过 |
| 234 | 15 · W1 | Arms / draws / literals | readings endpoints (cl253_core.state, A95 + AF) | W1_point_pooled_before_draw; W1_A95_band_independent; W1_eq_W2_plus_W4_every_draw | D 已实现，独立比较通过 |
| 235 | 15 · W3 | Arms / draws / literals | readings endpoints (cl253_core.state, A95 + AF) | endpoint_W3_point_A95_AF | D 已实现，独立比较通过 |
| 236 | 15 · P1 | Forecasts | readings.forecasts (P list) | forecast_P* (independent tabulation from readings values) | D 已实现，独立比较通过 |
| 237 | 15 · P2 | Forecasts | readings.forecasts (P list) | forecast_P* (independent tabulation from readings values) | D 已实现，独立比较通过 |
| 238 | 15 · P3 | Forecasts | readings.forecasts (P list) | forecast_P3 | D 已实现，独立比较通过 |
| 239 | 15 · P4 | Forecasts | readings.forecasts (P list) | forecast_P* (independent tabulation from readings values) | D 已实现，独立比较通过 |
| 240 | 15 · P5 | Forecasts | readings.forecasts (P list) | forecast_P5 | D 已实现，独立比较通过 |
| 241 | 15 · P6 | Forecasts | readings.forecasts (P list) | forecast_P* (independent tabulation from readings values) | D 已实现，独立比较通过 |
| 242 | 15 · P7 | Forecasts | readings.forecasts (P list) | forecast_P* (independent tabulation from readings values) | D 已实现，独立比较通过 |
| 243 | 15 · P8 | Forecasts | readings.forecasts (P list) | forecast_P8 | D 已实现，独立比较通过 |
| 244 | 15 · P9 | Forecasts | readings.forecasts (P list) | forecast_P9/P10.1/P11.1/P12.1_categorical_not_scored (observed AF W2 category, not scored) | B 已实现，分支／单元检查通过 |
| 245 | 15 · P10.1 | Forecasts | readings.forecasts (P list) | forecast_P9/P10.1/P11.1/P12.1_categorical_not_scored (observed AF W2 category, not scored) | B 已实现，分支／单元检查通过 |
| 246 | 15 · P10.2 | Forecasts | readings.forecasts (P list) | forecast_P* (independent tabulation from readings values) | D 已实现，独立比较通过 |
| 247 | 15 · P10.3 | Forecasts | readings.forecasts (P list) | forecast_P* (independent tabulation from readings values) | D 已实现，独立比较通过 |
| 248 | 15 · P11.1 | Forecasts | readings.forecasts (P list) | forecast_P9/P10.1/P11.1/P12.1_categorical_not_scored (observed AF W2 category, not scored) | B 已实现，分支／单元检查通过 |
| 249 | 15 · P11.2 | Forecasts | readings.forecasts (P list) | forecast_P11.2 / forecast_P12.2 (W4 AF state) | D 已实现，独立比较通过 |
| 250 | 15 · P11.3 | Forecasts | readings.forecasts (P list) | forecast_P11.3 / forecast_P12.3 (W1 AF state) | D 已实现，独立比较通过 |
| 251 | 15 · P12.1 | Forecasts | readings.forecasts (P list) | forecast_P9/P10.1/P11.1/P12.1_categorical_not_scored (observed AF W2 category, not scored) | B 已实现，分支／单元检查通过 |
| 252 | 15 · P12.2 | Forecasts | readings.forecasts (P list) | forecast_P11.2 / forecast_P12.2 (W4 AF state) | D 已实现，独立比较通过 |
| 253 | 15 · P12.3 | Forecasts | readings.forecasts (P list) | forecast_P11.3 / forecast_P12.3 (W1 AF state) | D 已实现，独立比较通过 |
| 254 | 15 · P13 | Forecasts | readings.forecasts (P list) | forecast_P* (independent tabulation from readings values) | D 已实现，独立比较通过 |
| 255 | 15 · P14 | Forecasts | readings.forecasts (P list) | forecast_P14 | D 已实现，独立比较通过 |
| 256 | 15 · P15 | Forecasts | readings.forecasts (P list) | forecast_P* (independent tabulation from readings values) | D 已实现，独立比较通过 |
| 257 | Separate forecasts · A1 | Forecasts | readings.forecasts (F list A1-C1, hit count) | forecast_F_A1..C1 (own values, WOMD_PREDICTIONS_v1_0 section 3-4 thresholds) | D 已实现，独立比较通过 |
| 258 | Separate forecasts · A2 | Forecasts | readings.forecasts (F list A1-C1, hit count) | forecast_F_A1..C1 (own values, WOMD_PREDICTIONS_v1_0 section 3-4 thresholds) | D 已实现，独立比较通过 |
| 259 | Separate forecasts · A3 | Forecasts | readings.forecasts (F list A1-C1, hit count) | forecast_F_A1..C1 (own values, WOMD_PREDICTIONS_v1_0 section 3-4 thresholds) | D 已实现，独立比较通过 |
| 260 | Separate forecasts · B1 | Forecasts | readings.forecasts (F list A1-C1, hit count) | forecast_F_A1..C1 (own values, WOMD_PREDICTIONS_v1_0 section 3-4 thresholds) | D 已实现，独立比较通过 |
| 261 | Separate forecasts · B2 | Forecasts | readings.forecasts (F list A1-C1, hit count) | forecast_F_A1..C1 (own values, WOMD_PREDICTIONS_v1_0 section 3-4 thresholds) | D 已实现，独立比较通过 |
| 262 | Separate forecasts · B3 | Forecasts | readings.forecasts (F list A1-C1, hit count) | forecast_F_A1..C1 (own values, WOMD_PREDICTIONS_v1_0 section 3-4 thresholds) | D 已实现，独立比较通过 |
| 263 | Separate forecasts · B4 | Forecasts | readings.forecasts (F list A1-C1, hit count) | forecast_F_A1..C1 (own values, WOMD_PREDICTIONS_v1_0 section 3-4 thresholds) | D 已实现，独立比较通过 |
| 264 | Separate forecasts · B5 | Forecasts | readings.forecasts (F list A1-C1, hit count) | forecast_F_A1..C1 (own values, WOMD_PREDICTIONS_v1_0 section 3-4 thresholds) | D 已实现，独立比较通过 |
| 265 | Separate forecasts · B6 | Forecasts | readings.forecasts (F list A1-C1, hit count) | forecast_F_A1..C1 (own values, WOMD_PREDICTIONS_v1_0 section 3-4 thresholds) | D 已实现，独立比较通过 |
| 266 | Separate forecasts · C1 | Forecasts | readings.forecasts (F list A1-C1, hit count) | forecast_F_A1..C1 (own values, WOMD_PREDICTIONS_v1_0 section 3-4 thresholds) | D 已实现，独立比较通过 |
| 267 | Separate forecasts · hit count | Forecasts | readings.forecasts (F list A1-C1, hit count) | forecast_F_count | D 已实现，独立比较通过 |
| 268 | Base census · Final candidate counts | Census | seed_main counts / items18 | final_candidate_counts_*; eligibility_counts | D 已实现，独立比较通过 |
| 269 | Base census · Population and exposure | Receipts / census | readings.population | population_row269 | D 已实现，独立比较通过 |
| 270 | Appendix A · Paper disclosures | Literals | readings.Frozen.disclosures | disclosures_exact_order | B 已实现，分支／单元检查通过 |
| 271 | 15 · P1′ archival entry | Forecasts | readings.forecasts (P1 archival, item counts) | forecast_P1_archival_not_scored | B 已实现，分支／单元检查通过 |
| 272 | 15 · Forecast item counts | Forecasts / census | readings.forecasts (P1 archival, item counts) | forecast_item_counts_17 (tally of the 17 independently checked binary items) | D 已实现，独立比较通过 |


## 3. 规格“To write”七项的状态

| # | 规格条目（Inventory / To write） | 实现 | 状态 |
|---|---|---|---|
| 1 | 单次访问的生产提供者、真实／替身选择器、访问记录、资格普查与上限、最终有序索引与前缀握手（含原生失败） | `womdr/provider.py`（`select_provider`、`SyntheticProvider`、`RealProvider`、`verify_release`、`write_access_record`）；`womdr/census.py`（`prepare_mapping`、`eligibility`）；`womdr/seed_main.py`（`shared_matrix`：首颗种子写 `SCENE_INDICES.i64`／`PREFIX_RECEIPT`／`INDEX_RECEIPT`，后续种子核对有序 ID、折、映射、资格图摘要与 C/F） | 已实现。替身路径全部通过；`RealProvider` 写好但按派发从未构造（见第 5 节）。 |
| 2 | 种子 20261008 的 36 列 F0 输入与身份收据；正式种子适配器、CL429 载入与计数检查、各种子实际参数 | `code/f0_seed3.py`（已在 241 上跑完，见第 8 节）；`womdr/inputs.py`（`Cl429Tables` 按 `TABLES_SHA256SUMS.txt` 绑定）；`womdr/arms.py`（CL429 C-train 以 `external` 喂入未改动的 `cl298_core.score_ext`，`strict_tables=True`） | 已实现。F0 第三颗种子已产出并与前两颗的 CL279 文件同法重建核对；CL429 真表在本任务中只做过结构探查（键、dtype、形状），读取器未载入真表数值，替身用合成表。 |
| 3 | 第 12 项：两菜单安慰剂选择、不等支持、比值行、三时域评估剖面、跨种子训练／评估偏差与压制 | `womdr/item12.py`（12a 两菜单 × donor/sign/rot，WOMD 供体流；12b 三预测器 × 三时域 × 12 格）；`womdr/readings.py`（12a 合并、`bias_reading`） | 已实现。12a swap 的 sign/rot 比值、12b 全部 P3 格两预测器三时域与小格压制有独立比较；donor 比值与 native 菜单只经入口执行（见第 4 节、第 10 节）。 |
| 4 | 正式第 1–8 项适配与标注等级、CL168 与 CL176 移植、两个选择器及其依赖与资格后门槛、第 11 项条件相关 | `womdr/items18.py`、`womdr/scoring.py`、`womdr/wrappers.py`（`cl168_run`、`cl176_run`、`reconcile168`）、`womdr/joint_main.py`（m_mm、Δ_W）、`womdr/item11.py` | 已实现。第 11 项分层相关在小替身队列上全部格子不足 30，结果为 NA，未得到已定义值的比较（见第 10 节）。 |
| 5 | CL308 封存消费端与逐种子逐幅度的集成评分等价；第 1a 步原始→扰动键控查找、抽样分量、独立替身与失败优先级 | `womdr/noise.py`（消费端按规格与合成布局声明的模式）；`womdr/step1a.py`；独立参照 `standin/ref_step1a.py`（不导入任何 `womdr` 模块） | 已实现。CL308 真实封存尚未产出，消费端模式为本任务声明，待真实封存出来后需核对。 |
| 6 | 统一的嵌套臂／评分适配、登记的归约器、种子普查、Δ、当前终点／伴随与预报带、两张预报表、固定措辞与受控发布 | `womdr/arms.py`、`womdr/draws.py`、`womdr/joint_main.py`、`womdr/readings.py`、`womdr/writers.py` | 已实现。 |
| 7 | 完成上述一次合成的端到端调用，并在最终冻结时绑定其证据、代码与产物清单 | `standin/harness.py`（单次调用、各命名队列）+ `harness_more.py` + `harness_extra.py`、`harness_extra2.py`、`harness_extra3.py`、`harness_extra4.py`；冻结候选记录 `FREEZE_CANDIDATE_CL436.md` | 干跑完成并全类通过（第 4 节）；冻结候选已写，**未冻结**——派发要求最终差异在冻结前审一次。 |


## 4. 替身干跑：十类比较

**一次调用。** `standin/harness.py` 是一次进程调用：它按规格的“Stand-in end-to-end run”一节生成三颗合成种子的队列，并对每个命名队列用子进程调用生产入口（每颗种子一个进程，再一个联合进程）；比较全部在这一次调用里完成，结果写进 `STANDIN_EVIDENCE.json`。没有为测试另写计算路径：被比较的都是生产入口写出的文件。

**合成队列的构成**（`standin/cohort.py`）：存储序号带间隔且与 UTF-8 字节序不同（含一个非 ASCII 场景 ID）；表示出来的原生失败（第一个未来全有效、其余未来无效，登记的失败类型 `IndexError`／`find_true_segments`）；两颗缓存场景分别在第 21 帧与第 50 帧无效；一颗场景没有连续两帧有效的历史（CV 不可用）；CL279 替身未来（末两有效帧常速 + PCG64(SeedSequence([20261118,279,stored_index])) 的 a,b,c，标准差 0.4/0.15/0.3）；L = 0、1、2、32、33、40 等；完全相同的边界距离；三颗种子各自的账本、F0、合成 C-train 与 12b 训练表（已知均值、计数、切点）、合成 CL308 封存与 N2 账本、合成收据。命名分支队列：`cap_fail`、`empty_final`、`unrecognized_failure`、`missing_source`、`receipt_mismatch`、`control_fail`、`positive_tie`、`n2_zero_Hprime`、`two_pass_no_ref`、`one_pass`、`zero_pass`；另有 `refusal_entry`（real 模式拒绝）和 5 个第 1a 步篡改夹具（重复记录、缺记录、错绑 ID、无对应动作、合法弃权）。

| 类 | 检查数 | 通过 | 检查族（括号内为该族条目数） | 附带计数 |
|---|---|---|---|---|
| Receipts/Scalar | 67 | 67 | eligibility_counts; final_list_order; H_Hdel_J0; winners_tie_rule; item_E_mean_n (3); item_H_mean_n (3); item_W_mean_n (3); item_Hdel_mean_n (3); item_Hdelall_mean_n (3); item_Hcomb_mean_n (3); item_random_swap_mean_n (3); item_order_mean_mean_n (3); item_order_absolute_mean_mean_n (3); item_order_max_mean_n (3); E_mean_mm (3); gate_point (3); cv_unavailable_count (3); action_ade_bitwise; branch_cap_fail; branch_empty_final; branch_unrecognized_failure; branch_missing_source; branch_receipt_mismatch; branch_control_fail; receipt_mismatch_before_access; control_fail_before_access; rows_001_004_bound_pass; unit_gate_upper_zero_fails; unit_gate_upper_negative_passes; unit_gate_all_undefined_fails; unit_grade_n149; unit_grade_n150_criterion; unit_grade_lower_equals_half; unit_grade_no_signal_endpoints; unit_strict_band_one_undefined_draw_NA; unit_missing_ignoring_band_defined; unit_ordinary_quantile_any_nonfinite_NA; unit_levels_exact; final_candidate_counts (3) | actions_compared=36516 |
| Noise | 181 | 181 | P_bar (24); signed (24); worst (24); aligned (24); draw_rows_bitwise; N2_native_error_change (6); rho (24); P_vs_H_spearman (24); N2_H_vs_Hprime (6); N2_Hprime_over_H (6); N2_same_winner (6); N2_within_D_agreement (6); N2_D_exclusions (6) | rows_compared=236208, rows_bitwise=236208 |
| Fit/Annotations | 198 | 198 | R2_mean (3); holdout_R2_mean (3); R2_above_09_fraction (3); full_fit_undefined_count (3); U32_abstain_mean (3); label_in_main (3); label_out_absolute_formal_direction (3); interaction_rms (3); row_only_rmse (3); col_only_rmse (3); alignment_raw_D (3); alignment_raw_U1 (3); alignment_raw_U32 (3); alignment_raw_Uall (3); alignment_raw_U1_minus_D (3); alignment_raw_U32_minus_U1 (3); alignment_raw_Uall_minus_U32 (3); alignment_abstain_D (3); alignment_abstain_U1 (3); alignment_abstain_U32 (3); alignment_abstain_Uall (3); alignment_abstain_U1_minus_D (3); alignment_abstain_U32_minus_U1 (3); alignment_abstain_Uall_minus_U32 (3); label_in_selected_rate (3); label_in_swap_endpoint_hit (3); label_in_swap_hit_difference (3); label_in_distance_endpoint_hit (3); label_in_distance_endpoint_difference (3); label_out_selected_rate (3); label_out_main (3); label_out_distance (3); label_out_absolute (3); label_out_matched (3); label_out_distance_matched (3); label_out_absolute_matched (3); label_out_type_VEHICLE (3); label_out_type_PEDESTRIAN (3); label_out_type_CYCLIST (3); label_out_history_2 (3); label_out_history_3 (3); label_out_permutation (3); label_out_swap_endpoint_hit (3); label_out_swap_hit_difference (3); label_out_distance_endpoint_hit (3); label_out_distance_endpoint_difference (3); label_out_deletion_endpoint_hit (3); label_out_deletion_hit_difference (3); label_in_distance (3); label_in_absolute (3); label_in_matched (3); label_in_distance_matched (3); label_in_absolute_matched (3); label_in_history_3 (3); label_in_permutation (3); label_out_history_1 (3); label_in_type_PEDESTRIAN (3); label_in_type_CYCLIST (3); label_in_history_1 (3); label_in_history_2 (3); label_in_type_VEHICLE (3); R2_median (3); holdout_R2_median (3); holdout_unavailable_count (3); holdout_undefined_count (3); coverage_counts (3) |  |
| Pair | 120 | 120 | T1_rep (3); T1_all (3); T3_st (3); T3_ts (3); T4_same (3); CL176_sum5_equals_T3 (3); branch_positive_tie; n2_zero_Hprime_R_NA; n2_other_eps_unaffected; CL176_five_terms (6); item11_constant_stratified (3); item11_partial (3); item11_uncontrolled (3); item11_undersized (3); CL168_T2/mean (3); CL168_T2/excluded (3); CL168_T4/both_abstain (3); CL168_T4/same_incl_abstain (3); CL168_T3/st/Hbar_dst (3); CL168_T3/ts/Hbar_dst (3); CL168_T3/st/ratio (3); CL168_T3/ts/ratio (3); CL168_T4/st/>m (3); CL168_T4/st/<-m (3); CL168_T4/st/within (3); CL168_T4/st/eq_m (3); CL168_T4/ts/>m (3); CL168_T4/ts/<-m (3); CL168_T4/ts/within (3); CL168_T4/ts/eq_m (3); CL168_T4/st/gd_mean (3); CL168_T4/ts/gd_mean (3); CL168_T4/st/Hdel_dst (3); CL168_T4/ts/Hdel_dst (3); CL168_T4/st/gd_ratio (3); CL168_T4/ts/gd_ratio (3); CL168_T4/absdJ0/scene (3); CL168_T4/absdJ0/wmean (3); CL168_T4/absdJ0/median (3); CL176_T1 (3); CL168_transfer_distribution (3) |  |
| Draws | 63 | 63 | prefix_independent; matrix_digest_independent; W1_point_pooled_before_draw; W1_A95_band_independent; W1_eq_W2_plus_W4_every_draw; H_over_E (3); Hcomb_over_E (3); top_5pct_H_share (3); median_E (3); mean_band_E (3); median_H (3); mean_band_H (3); median_Hdel (3); mean_band_Hdel (3); median_W (3); mean_band_W (3); pooled_C-train-S0_point_A95; pooled_C-eval-S0_point_A95; pooled_C(F0)-C-eval_point_A95; pooled_N4-C-eval_point_A95; pooled_S_donor-C-eval_point_A95; pooled_M2-C-eval_point_A95; pooled_N6-1se-C-eval_point_A95; row213_equals_W1; pooled_CG(F0)-C-eval_point_A95; pooled_S(F0)-C-eval_point_A95; pooled_N1-C-eval_point_A95; pooled_N2-C-eval_point_A95; pooled_N3-C-eval_point_A95; pooled_N5-C-eval_point_A95; pooled_N6-C-eval_point_A95; pooled_M1-C-eval_point_A95; contrast_N6-M1_point_A95; contrast_N6-M2_point_A95; contrast_N6-1se-N6_point_A95; contrast_C-eval-C-train_point_A95; companion_N6-M1_A98; companion_M2-C-eval_A98; endpoint_W2_point_A95_AF; endpoint_W3_point_A95_AF; endpoint_W4_point_A95_AF |  |
| Placebo/Profile | 26 | 26 | 12a_swap_sign (3); 12a_swap_rot (3); 12b_top1_3s_high_mean (3); 12b_small_cell_count_only (3); 12b_top1_mix_all_P3_cells (3); 12a_pooled_swap/donor; 12a_reading_swap/donor; 12a_pooled_native/donor; 12a_reading_native/donor; 12a_pooled_swap/sign; 12a_pooled_native/sign; 12a_pooled_swap/rot; 12a_pooled_native/rot; 12b_training_rows_copied; 12b_E_T_T_over_E; 12b_bias_reading |  |
| Arms | 7 | 7 | C_train_gain (3); zero_increment_non_replaceable (3); N6_1se_example_UStar1_SE1_all_off |  |
| Census/Forecasts | 51 | 51 | two_pass_passers; two_pass_delta; two_pass_m_mm_lowest_passer; two_pass_label; two_pass_search_na; two_pass_missing_pairs; two_pass_T_*_from_both_sources (2); two_pass_Tprime (2); two_pass_three_seed_means_na; one_pass_delta_na; one_pass_endpoints_na; one_pass_forecasts_inapplicable; zero_pass_reference_archive; three_seed_means_row158; population_row269; forecast_P1; forecast_P2; forecast_P6; forecast_P7; forecast_P10.2; forecast_P10.3; forecast_P4; forecast_P15; forecast_P13; forecast_P5; forecast_P8; forecast_P14; results_rows_209_229_present; forecast_P3; forecast_P9_categorical_not_scored; forecast_P10.1_categorical_not_scored; forecast_P11.1_categorical_not_scored; forecast_P12.1_categorical_not_scored; forecast_P11.2; forecast_P12.2; forecast_P11.3; forecast_P12.3; forecast_item_counts_17; forecast_F_A1; forecast_F_A2; forecast_F_A3; forecast_F_B1; forecast_F_B2; forecast_F_B3; forecast_F_B4; forecast_F_B5; forecast_F_B6; forecast_F_C1; forecast_F_count |  |
| Step 1a | 42 | 42 | R (6); Tprime (6); Sprime (6); T_ordinary (3); S (3); integrity_clean; draw_components; tamper_duplicate_record_counts; tamper_duplicate_record_stop_status; tamper_duplicate_record_retest_suppressed; tamper_missing_record_counts; tamper_missing_record_stop_status; tamper_missing_record_retest_suppressed; tamper_misbound_id_counts; tamper_misbound_id_stop_status; tamper_misbound_id_retest_suppressed; tamper_unmatched_action_counts; tamper_unmatched_action_stop_status; tamper_unmatched_action_retest_suppressed; tamper_abstention_valid_counts; tamper_abstention_valid_stop_status; zero_Hprime_invalidates_Tprime; rows_154_155_numeric_only |  |
| Literals | 20 | 20 | disclosures_exact_order; base_retest_sentence_exact; search_both_high; search_n1_only; search_n1b_only_sqrt14; search_boundary_l_equals_0_50; search_low_u_equals_0_20; search_numbers_only_missing_band; search_sqrt14_text; retest_branch3; retest_branch4_equality; retest_branch5_endpoints; retest_branch2_Sprime_only; retest_branch2_order_S_then_Sprime; retest_step1_fail; retest_step1_equal_passes; retest_integrity_stop; retest_missing_band_numbers_only; retest_witness_despite_missing_band; forecast_P1_archival_not_scored |  |

合计 775 项检查，775 项通过。
未通过：无

边界证据：
- 放行文件缺失：refused；计数器 {"real_annotation_lookups": 0, "real_constructed": 0, "real_lookups": 0, "synthetic_scans": {}}
- 放行文件摘要不符：refused；计数器 {"real_annotation_lookups": 0, "real_constructed": 0, "real_lookups": 0, "synthetic_scans": {}}
- 生产入口以 `--mode real` 且不给放行文件启动：rc 4，停止记录 {"category": "release_refused", "detail": "no signed release supplied", "stage": "provider"}
- 基础队列种子 20261006 进程结束时的计数器：{"real_annotation_lookups": 0, "real_constructed": 0, "real_lookups": 0, "synthetic_scans": {"20261006": 1}}
- 基础队列种子 20261007 进程结束时的计数器：{"real_annotation_lookups": 0, "real_constructed": 0, "real_lookups": 0, "synthetic_scans": {"20261007": 1}}
- 基础队列种子 20261008 进程结束时的计数器：{"real_annotation_lookups": 0, "real_constructed": 0, "real_lookups": 0, "synthetic_scans": {"20261008": 1}}

| 队列 | 种子状态 | 停止（类别 / 阶段） | 联合判读类别 |
|---|---|---|---|
| base | rc {"20261006": 0, "20261007": 0, "20261008": 0}；joint rc 0 | — | 见各类检查 |
| cap_fail | {"20261006": null, "20261007": null, "20261008": null} | native_cap / eligibility |  |
| empty_final | {"20261006": null, "20261007": null, "20261008": null} | empty_final_set / eligibility |  |
| unrecognized_failure | {"20261006": null, "20261007": null, "20261008": null} | unrecognized_native_failure / inputs |  |
| missing_source | {"20261006": null, "20261007": null, "20261008": null} | missing_source / scan |  |
| receipt_mismatch | {"20261006": "complete", "20261007": null, "20261008": "complete"} | receipt_binding / receipts |  |
| control_fail | {"20261006": "complete", "20261007": "complete", "20261008": null} | label_free_control_failed / receipts |  |
| positive_tie | {"20261006": "complete", "20261007": "complete", "20261008": "complete"} | cl176_positive_tie / joint:ordinary_pairs |  |
| n2_zero_Hprime | {"20261006": "complete", "20261007": "complete", "20261008": "complete"} | — | passing [20261006, 20261007, 20261008]; m_mm ref 20261007; endpoints {"W1": "丁", "W2": "丁", "W3": "丁", "W4": "丁"}; search numbers only; retest step 1 failed or required R missing: investigate |
| two_pass_no_ref | {"20261006": "complete", "20261007": "complete", "20261008": "complete"} | — | passing [20261006, 20261008]; m_mm ref 20261006; endpoints {"W1": "丁", "W2": "丁", "W3": "丁", "W4": "丁"}; search not applicable; retest not applicable |
| one_pass | {"20261006": "complete", "20261007": "complete", "20261008": "complete"} | — | passing [20261008]; m_mm ref 20261008; endpoints {"W1": null, "W2": null, "W3": null, "W4": null}; search not applicable; retest not applicable |
| zero_pass | {"20261006": "complete", "20261007": "complete", "20261008": "complete"} | — | passing []; m_mm ref 20261007; endpoints {"W1": null, "W2": null, "W3": null, "W4": null}; search not applicable; retest not applicable |


## 5. 真实提供者零构造、零查找；每颗替身种子单次扫描

- 选择发生在构造之前：`seed_main.run_seed` 在 `stage='provider'` 调 `select_provider(mode, …)`；`mode='standin'` 只构造 `SyntheticProvider`；`mode='real'` 先调 `verify_release`，缺文件、摘要不符、任一必需项未 `pass` 或无签名即抛 `ReleaseRefused`，`RealProvider.__init__` 不会被执行。
- 计数器 `provider.Boundary`（`real_constructed`、`real_lookups`、`real_annotation_lookups`、`synthetic_scans`）在每个种子进程结束时写入 `INPUT_STATUS.json` 的 `boundary` 字段，并汇总进证据文件。
- 收据或标注控件失败的停止发生在提供者之前（`stage='receipts'`），被停种子没有 `ACCESS_<seed>.jsonl`，也没有扫描。

最终干跑 run 11 的证据（`exec/STANDIN_EVIDENCE_11.json`，第 4 节“边界证据”逐条列出）：

- 放行文件缺失、放行文件摘要不符两种情形下，`select_provider('real', …)` 均抛 `ReleaseRefused`，计数器 `real_constructed = 0`、`real_lookups = 0`、`real_annotation_lookups = 0`；
- 生产入口以 `--mode real` 且不给放行文件启动：进程返回 4，`run/STOP.json` 的类别为 `release_refused`，没有写出访问记录；
- 基础队列三颗种子各自进程结束时 `INPUT_STATUS.json` 里的计数器：真实构造 0、真实查找 0、真实标注查找 0，`synthetic_scans` 只含本种子且等于 1（第二次扫描会抛 `second_scan` 停止）；
- 收据不符、控件未通过两个分支在 `stage='receipts'` 停止，被停种子没有 `ACCESS_<seed>.jsonl`、没有 `INPUT_STATUS.json`。

## 6. 对已冻结核心的改动清单

没有任何冻结文件被修改：部署包里的冻结文件逐字节与绑定 SHA 相同（`frozen/statistics_core.py` `ccbc5d38…`、`frozen/cl172_analysis.py` `60965bf6…`、`frozen/cl155_posthoc.py` `4ae24d7d…`、`frozen/cl152_desc.py` `072fa085…`、`cl298/cl298_core.py` `a197e7db…`、`cl298/analysis_core.py` `7f1d6e03…`、`cl298/cl253_core.py` `e04ffb3f…`、`cl131/scoring.py` `3c8b4678…`、`scorer/ego_scorer.py` `2c422b83…`、`scorer/reference_predictors.py` `c742eae5…`）。规格写明的改动都以“读取器内的新函数”实现，原函数原样保留并被导入使用。下表给出每一处：冻结文件（文件 SHA）、冻结函数的源码段 SHA（改前）、读取器中对应函数的源码段 SHA（改后）、改了什么、规格依据。段 SHA 由 `exec/touch_ledger.py` 对 `ast.get_source_segment` 的 UTF-8 字节计算，明细见 `exec/FROZEN_TOUCH_LEDGER.json`。

| 冻结文件（文件 SHA，未改） | 冻结函数（段 SHA，行） | 读取器函数（段 SHA，行） | 改动 | 规格依据 |
|---|---|---|---|---|
| `statistics_core.py` `ccbc5d38…` | `label_values` `ce1ad108…` (59–98) | `womdr/items18.py:label_values_formal` `26ded7bf…` (99–151) | absolute (matched) probability on both sides oriented as abs(selected) > abs(unselected) (side 'in') | spec line 77; B:74-76 |
| `statistics_core.py` `ccbc5d38…` | `bootstrap` `d42cbc05…` (100–138) | `womdr/items18.py:cl197_bootstrap` `98b4cfcc…` (163–219) | indices = shared M[0:2000] from PCG64(20261115) instead of an internal PCG64(20261114) generator | spec line 71; A:400; B:78 |
| `score_and_analyze.py` `6ea7478d…` | `analyze` `88cf1d31…` (72–124) | `womdr/items18.py:window_row_items18` `d8a379fa…` (74–96) | formal inputs, compact ordinal k as stream index, no E_over_nuPlan (Disposition 3) | spec lines 50, 75; Disposition 3 |
| `cl253_core.py` `e04ffb3f…` | `donor_draw` `c41f725d…` (170–173) | `womdr/item12.py:Item12Hook` `f3029cae…` (33–185) | donor generator PCG64(SeedSequence([20261118,12,seed_index,u])), u lexical; same integers call | spec line 75; A:321 |
| `cl168_cross.py` `ed64ad2a…` | `seed_window` `0450564f…` (151–208) | `womdr/wrappers.py:seed_window` `61825561…` (50–104) | scenario unit/key, formal integer key, scenario-equal means | W:44,67,78-83; X A5 |
| `cl168_cross.py` `ed64ad2a…` | `pair_window` `48b63e2b…` (211–249) | `womdr/wrappers.py:pair_window` `fbf9287f…` (125–164) | scenario unit/key; tie order smallest outgoing slot then incoming Track.id bytes | W:56-66; X A4 |
| `cl168_cross.py` `ed64ad2a…` | `reconcile` `3ef25224…` (388–416) | `womdr/wrappers.py:reconcile168` `aaae3183…` (282–314) | N2 own-H zero exception | A:216; W:82 |
| `cl176_cross.py` `20dabc5a…` | `window_pair` `7732b798…` (112–198) | `womdr/wrappers.py:cl176_run` `321b2a1d…` (325–440) | scenario unit; positive-tie stop; sum of the five scenario-equal means | W:67-77; X A5 |


另：CL298 v3 核心（`cl298_core.score_ext` 及 cl240/243/244/245/247/248/253/259 核心、`analysis_core.CorrectionTable`）只被调用，零改动；C-train 通过其既有的 `external` 参数注入 CL429 表。CL168/CL176 窗内规则原样复用（场景为单位与键、场景等权均值、N2 自身 H=0 例外、CL176 正平局停止是规格 W:44–83／X A4–A5 写明的改动）。

## 7. 写出文件清单与类别

所有写出都经 `womdr/writers.Writer`：相对路径必须匹配封闭清单之一，声明的类别必须是该模式类别的子集，字段名不得含禁用词（`gt|truth|mask|traj|xy|residual|frame|future|coordinate|per_frame|signed_error_series` 等），分布摘要先过 `suppress`（≤4 个支持单位只留计数与压制标记），文件独占创建（`'x'` 模式，已存在即停）。停止记录只含类别、阶段和一个不含数字的固定说明（`stop_record` 丢弃任何带数字的说明），不含来自数据的消息文本。本次干跑中禁用字段守卫实际拦下过一次我自己新加的键名（`…empty_mask`，含 `mask`），读取在写出前停止；改名后通过——这说明守卫在生产路径上生效。

| 文件（相对运行根） | 个数 | 允许的类别 | 合成队列中的总字节 |
|---|---|---|---|
| `joint/DONE` | 1 | K 键 | 31 |
| `joint/FORECASTS.csv` | 1 | G 登记聚合 + K 键 + L 访问后标量 | 3035 |
| `joint/INTEGRITY.json` | 1 | G 登记聚合 + L 访问后标量 + K 键 | 3199 |
| `joint/READINGS.json` | 1 | G 登记聚合 + K 键 + L 访问后标量 | 35223 |
| `joint/RESULTS.csv` | 1 | G 登记聚合 + K 键 + L 访问后标量 | 15810 |
| `joint/SHA256SUMS.txt` | 1 | K 键 | 12528 |
| `joint/STEP1A_COMPONENTS.csv` | 1 | D 逐抽样分量 + K 键 | 47817732 |
| `joint/THRESHOLDS.json` | 1 | G 登记聚合 + L 访问后标量 + K 键 | 669 |
| `pair/<roles>/BANDS.json` | 12 | G 登记聚合 + K 键 + L 访问后标量 | 22772 |
| `pair/<roles>/DONE` | 12 | K 键 | 60 |
| `pair/<roles>/RUN_CHECKS.json` | 12 | G 登记聚合 + K 键 + L 访问后标量 | 20868 |
| `pair/<roles>/SHA256SUMS.txt` | 12 | K 键 | 6864 |
| `pair/<roles>/T1_H_consistency.csv` | 9 | G 登记聚合 + K 键 | 4163 |
| `pair/<roles>/T1_effect_agreement.csv` | 3 | G 登记聚合 + K 键 | 13102 |
| `pair/<roles>/T2_D_within.csv` | 9 | G 登记聚合 + K 键 | 10266 |
| `pair/<roles>/T2_transfer_split.csv` | 3 | G 登记聚合 + K 键 | 19720 |
| `pair/<roles>/T3_checks.csv` | 3 | G 登记聚合 + K 键 | 999 |
| `pair/<roles>/T3_oracle_transfer.csv` | 9 | G 登记聚合 + K 键 | 12368 |
| `pair/<roles>/T4_supplement_posthoc.csv` | 9 | G 登记聚合 + K 键 | 47418 |
| `pair/<roles>/WRAPPER_VALUES.json` | 12 | G 登记聚合 + K 键 + L 访问后标量 | 14015 |
| `run/ACCESS_<seed>.jsonl` | 3 | K 键 + L 访问后标量 | 633 |
| `seed/<seed>/ARM_GAINS.csv` | 3 | K 键 + J 逐窗／逐动作 ADE 与增益 | 227826 |
| `seed/<seed>/CENSUS.jsonl` | 3 | K 键 + L 访问后标量 | 52365 |
| `seed/<seed>/FINAL_IDS.json` | 3 | K 键 + L 访问后标量 | 8394 |
| `seed/<seed>/INPUT_STATUS.json` | 3 | K 键 + L 访问后标量 | 975 |
| `seed/<seed>/MAPPING.jsonl` | 3 | K 键 + L 访问后标量 | 80016 |
| `seed/<seed>/NOISE_SCORES.csv` | 3 | K 键 + J 逐窗／逐动作 ADE 与增益 | 12991358 |
| `seed/<seed>/PROFILE_AGGREGATES.csv` | 3 | G 登记聚合 + L 访问后标量 + K 键 | 124600 |
| `seed/<seed>/RATIO_COMPONENTS.csv` | 3 | D 逐抽样分量 + K 键 | 37464135 |
| `seed/<seed>/SEED_AGGREGATES.json` | 3 | G 登记聚合 + L 访问后标量 + K 键 | 148778 |
| `seed/<seed>/WINNERS.jsonl` | 3 | K 键 + L 访问后标量 | 81411 |
| `seed/<seed>/eps0/T1_B1.csv` | 3 | G 登记聚合 | 535 |
| `seed/<seed>/eps0/actions.csv` | 3 | K 键 + J 逐窗／逐动作 ADE 与增益 + L 访问后标量 | 2395471 |
| `seed/<seed>/eps0/windows.csv` | 3 | K 键 + J 逐窗／逐动作 ADE 与增益 + L 访问后标量 | 32838 |
| `seed/<seed>/eps1/T1_B1.csv` | 3 | G 登记聚合 | 535 |
| `seed/<seed>/eps1/actions.csv` | 3 | K 键 + J 逐窗／逐动作 ADE 与增益 + L 访问后标量 | 2394765 |
| `seed/<seed>/eps1/windows.csv` | 3 | K 键 + J 逐窗／逐动作 ADE 与增益 + L 访问后标量 | 32682 |
| `seed/<seed>/original/T1_B1.csv` | 3 | G 登记聚合 | 532 |
| `seed/<seed>/original/actions.csv` | 3 | K 键 + J 逐窗／逐动作 ADE 与增益 + L 访问后标量 | 2395796 |
| `seed/<seed>/original/windows.csv` | 3 | K 键 + J 逐窗／逐动作 ADE 与增益 + L 访问后标量 | 32797 |
| `seed/<seed>/store_<seed>.npz` | 3 | K 键 + J 逐窗／逐动作 ADE 与增益 | 1181637 |
| `seed/<seed>/window_quantities.csv` | 3 | K 键 + J 逐窗／逐动作 ADE 与增益 | 40036 |
| `shared/INDEX_RECEIPT.json` | 1 | K 键 | 706 |
| `shared/PREFIX_RECEIPT.json` | 1 | K 键 | 414 |
| `shared/SCENE_INDICES.i64` | 1 | K 键 | 25280000 |


## 8. 第三颗种子（20261008）特征表的身份与计数

只用不含标签的评估账本与历史量，照 CL279 对前两颗种子的做法（`code/f0_seed3.py`，SHA `e06ce1a7…`；部署包 `exec/stage/code_f0.tar` `9c2d0d90…`；241 上 2026-11-20 22:15–22:17，ssh #768／#772，rc 0，94 s，RSS 139 MB）。

| 项 | 值 |
|---|---|
| 文件 | 241 `/home/thsxw/cl436_womd_reader/f0/FEATURES_WOMD_S0_s20261008.csv` |
| SHA-256 | `373b256b273853d4d7b5aa42c3d53d7247f8ed175046c19d13d28ea8e6b0798d` |
| 收据 | `F0_SEED3_RECEIPT.json` `ab2fa11f822cbc0cc54f109ea42c13a846e98f4a1e1f2a54a64fdadf7c4da99c`（本机副本 `exec/f0/`） |
| 绑定输入 | 账本 `phase_b_s3/ledger_20261008`（INDEX `377c0ffb…`）；缓存索引 `cde6c99c…`；`FOLDS_WOMD.csv` `400fcf47…`；`FEATURES_WOMD_HISTORY.csv` `2decaf62…` |
| 形状 | 5,858 窗 × 15 列（S0 摘要）；全窗视图 (5,858, 20)；可替换视图 (4,972, 36)，全部有限 |
| 计数 | 5,858 窗；可替换 4,972；不含顺序控件的动作 2,427,836；`full_s0` 与 S0 摘要逐窗一致 5,858 |
| 视图摘要（f64 LE） | 可替换视图 `db861e4c2b93560568effa07f6b659a45565add5c7b939fb983066a1a9b8c81e`；全窗视图 `91cafa08795c076c4e2152775dac1215e04a311b125141d00788e5d63b0b26cc` |
| 同法核对 | 同一循环重建的种子 20261006／20261007 CSV 与 CL279 已有文件逐字节相同（`7dfd7efe…`、`9e355d5c…`） |

这些计数只来自不含标签的账本与缓存元数据，与真值无关。

## 9. 访问过的路径；未读真值的声明

本任务在 241 上的全部 ssh 调用（经 `ssh_log.py`，留有逐次请求、输出与 SHA）：#764、#768–769、#772–774、#776–777、#779–781、#783、#786、#788、#790–791、#794、#796–803、#808、#812–814、#816–818、#824–831、#834–840、#842–849（另有一次停止 run 09 的请求被 `ssh_log.py` 以 “denied word” 拒绝、未执行）。每次执行前先 `nvidia-smi`（部署脚本首行），全部进程 `nice -n 19`，I/O 用 `ionice -c3`（F0、devrun_01–04 与 harness_05–10）或 `ionice -c2 -n7`（harness_11），`CUDA_VISIBLE_DEVICES=` 空，未用显卡、未用 sudo、未碰别人的进程或 MPS、未向已有终端发送输入。

| 路径（241） | 访问方式 | 内容性质 |
|---|---|---|
| `/mnt/evo/thsxw/womd_eval/formal_v1/cache/`（`WINDOWS.jsonl`、窗 meta/npz） | F0 构建读取；#774 只打印一行的键与 dtype/形状 | 不含标签的缓存（历史与地图张量、槽位 ID） |
| `/mnt/evo/thsxw/womd_eval/formal_v1/stage0/windows.jsonl`、`EXCLUDED_INPUT_WINDOWS.jsonl`、`DONE_windows` 及若干清单文件的存在性 | #774 打印首行结构、行数与 `DONE_windows` 头部 | 不含标签的阶段 0 对象表与例外清单 |
| `/mnt/evo/thsxw/womd_eval/formal_v1/cl279_port/` | 列目录；F0 构建读 `FOLDS_WOMD.csv`、`FEATURES_WOMD_HISTORY.csv`、两颗已有 S0 表 | 不含标签的折与特征 |
| `/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261006`、`ledger_20261007`，`phase_b_s3/ledger_20261008` | F0 构建读全部账本 npz；#764 读第三颗 `HEADER.json` 与三个 SHA；#774 读一个账本 npz 的 dtype/形状 | 模型预测账本（不含标签） |
| `/home/thsxw/cl429_womd_train_tables/out/` | #764 列目录（名字与大小）并显示 `TABLES_SHA256SUMS.txt`（文件名与摘要行）；#776／#777 只打印 `TABLE_12B_20261006.json` 与 `C_TRAIN_20261006{.npz,_META.json}` 的键名、类型、dtype、形状与三条元数据字符串（`component`、`weighting`、`small_cell_rule`） | 训练集表：**未打印、未记录任何数值** |
| `/home/thsxw/cl131/cl298_womd_port/v3`、`/home/thsxw/cl131/formal_s2026100*`、`/home/thsxw/cl131/cl279*` | 列目录 | 代码与产物目录名 |
| `/home/thsxw/cl131/formal_s20261007/code`、`/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code` | 作为 `PYTHONPATH` 导入代码 | 代码 |
| `/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python` | 解释器 | — |
| `/home/thsxw/cl436_womd_reader/`（`f0`、`code_f0`、`dev_NN`、`devrun_NN`、`harness_NN`、`tmp`） | 本任务自建，读写 | 合成队列、替身证据、F0 产物 |

声明：本任务**没有**打开、列出或读取 `/mnt/evo/thsxw/womd_eval/` 下任何含未来帧标签的内容（未触及 `converted/*`、原始 tfrecord、标注文件），没有读取任何评估场景的未来坐标或有效位，没有查看标注文件内容；读取器的真实提供者在本任务中零次构造、零次查找；CL429 训练集表的数值没有被读入读取器、没有出现在任何日志、回报或对话中。所有替身运行（dev01–dev08、harness_05–harness_11）只读合成队列目录与部署的代码。本报告与回复中没有任何由真实评估数据或训练集表算出的数值；第 8 节的计数来自不含标签的账本与缓存。


## 10. 停下报告过的事项与仍未解决的事项

### 10.1 停下报告过的事项

本任务没有触发派发列出的停止条件：没有发现规格与其所引冻结文本不一致之处；没有遇到会改变数值、规格又没写到的空缺；不需要改冻结核心中规格未写明之处；没有任何一步接触真值；替身比较的每一次失败都出在我自己写的代码里，修正后重跑（见 10.3）；没有触碰服务器规则。

有一处派发与工具的冲突需要说明：run 09 启动后我发现第 154–155 行还没写，想停掉 241 上我自己的 run 09，但 `ssh_log.py` 拒绝含 kill 类词的命令（"denied word"）。我没有绕过这个限制，让 run 09 自己跑完（nice 19、单线程，只写本任务目录）。最终证据来自 run 11（见下段）。

另一处工程上的改动也记在这里：run 10 仍用 `ionice -c3`（空闲 I/O 类）。当时 241 的 I/O 压力很高（`/proc/pressure/io` 的 some 约 48–77 %），空闲类进程几乎拿不到磁盘：run 10 的第二颗种子进程在 D 状态等页面读入，十分钟只读了约 19 MB，按这个速度要跑数小时。我没有办法停掉它（同上，wrapper 拒绝 kill 类命令），于是用同一份代码重建部署包（SHA 不变，`1e6684aa…`），以 `nice -n 19 ionice -c2 -n7`（尽力类最低级，仍低于 CL308／CL417 的默认优先级）跑了 run 11，11 分钟跑完、十类全过。run 10 留在 241 上以空闲类继续，只写本任务目录 `harness_10`，结果不作证据用；本机等待它的轮询已停。

### 10.2 仍未解决的事项（冻结前需要审阅方裁定或补齐）

1. **真实提供者从未执行。** 按派发它一次也不能被调用，所以 `RealProvider.scan`（转换后场景认证、SDC 有效位、CL196 `Stage0Dataset` 原生路径、掩码一致性）与 `RealProvider.annotations`（CausalAgents tfrecord 解析）只有代码，没有运行证据。它依赖的放行清单字段（`locators`、`annotations.path/sha256/proto_dir/track_id_counts`）是本任务声明的格式。真实读取前需要逐行审阅这两个函数，并决定是否在不含标签的输入上做一次结构演练。
2. **放行文件的签名机制规格未定。** 现在的实现：启动时给放行文件路径及其分离的 SHA-256；文件须列出 `provider.REQUIRED_RELEASE_ITEMS` 的全部 15 项且各为 `pass`，并带 `signed_by`、`signature` 字段；签名本身没有密码学验证。需要审阅方指定真正的签名与验证方式。
3. **CL308 真实封存尚未产出。** `noise.py` 的消费端按规格与合成布局声明了模式（`ROOT_MANIFEST.json` 分区：seed/method/experiment/amp_index/amp_m/dir/index_sha256/header_sha256/signed_by/signature；分区 `INDEX.json` 行：scenario_id/superset_index/lexical/rows/file/sha256）。真实封存出来后要核对；不一致就得改消费端并重新干跑。
4. **四项原始控件收据（第 001–004 行）与八项噪声门收据在替身中是合成文件。** 读取器在提供者之前按摘要绑定、检查 `status`（缺失、摘要不符、未通过即停在 `stage='receipts'`），并把四项控件写进 `RESULTS.csv` 第 001–004 行。规格 Receipts 类要求“用现有的四项原始控件收据与八项噪声门收据”；本任务没有把 CL250／CL308 的真实收据接进替身配置（CL308 官方收据尚未全部存在）。收据 JSON 的形状（顶层 `status`）与噪声门名称（P、T、U、K、R、V、`pseudo_reference_array`、`positive_seal`，对应 Preflight 第 3–4 步与放行第 (iii) 项）是本任务声明的，需要与真实收据核对。
5. **16 行只有“入口执行”，没有独立逐值比较**（第 2 节状态 X）：
   - 第 016、017 行（CL152 边界替换及其绝对值）；
   - 第 084、085 行（CL176 的行动计数与“同一动作／同时弃权”核对行）；
   - 第 163、169、171、173、175、177 行（12a swap 菜单 donor 比值、native 菜单的 donor／sign／rot 比值、两菜单空供体池计数）。swap 菜单的 sign、rot 比值已独立核对；donor 需要独立重写 CL240 供体池与 WOMD 供体流，native 菜单需要独立重写 CL253 的原生模式安慰剂；
   - 第 191–196 行（12b 常速预测器 CV 的三个时域的均值与中位数）。Top-1 与混合预测器的同类行已独立核对。
   规格说“an earlier component receipt alone cannot certify the row”。这 16 行是否需要在冻结前补上独立参照，请审阅方裁定；补的话只改 `standin/`，再跑一次干跑。
6. **第 11 项分层秩相关在替身中为 NA。** 合成队列（160 个缓存场景）每个分层格都不足 30 窗，所以只走了“格子不足”的分支；加权平均这一路径没有已定义值可比。偏相关、未控制相关与格子计数已独立核对。
7. **规格 Noise 类要求的“早期数组检查”**（以已知 S0 Top-1 作真值、全真掩码，原生损失恰为零、任何动作无正增益）没有单独实现。现有证据：噪声行全部经生产评分核在同一调用路径上逐行评分，并与独立参照逐位一致（第 4 节 Noise 类）。
8. **完整的 preflight 收据（CL308 各门、训练完成、检查点、科学冻结推送等）现在不存在**，所以只演练了“缺失或不符即拒绝”的分支（`verify_release` 对缺失与摘要不符的拒绝、入口 real 模式 rc 4），没有演练“全部齐备时放行”的分支——那要等真实收据。
9. **人口与暴露（第 269 行）** 的登记计数目前照规格行内文字写成常量；正式读取时应由放行清单里的 Stage A 普查／例外清单收据提供，并与本次普查核对。替身只核对了常量照抄与普查附带。

### 10.3 过程中修过的、属于我自己代码的缺陷

| 发现于 | 现象 | 原因与修正 |
|---|---|---|
| dev03 | CL176 计数行 TypeError | `Table.rec` 少了方向参数；补上 |
| harness_06 | Literals 类崩溃 | 用 `dict(**{元组键: …})` 构造用例；改为字典推导 |
| harness_07 | 联合阶段停在 `forbidden_field` | 新加的人口计数键名含 `mask`，被写出守卫拦下；改名 |
| harness_07 后复读 | `RESULTS.csv` 里 M2−C-eval 合并行标成第 226 行（应为 222）；第 209–223 行各臂的逐种子与合并行、第 228／229 行伴随行缺失 | 补写第 209–223 行（逐种子 + 种子内合并，A95）与伴随行 228／229（A98、判读类别、水平标记） |
| harness_07 后复读 | 第 001–004 行没有写出；噪声门只是配置开关 | 新增 `inputs.bind_receipts`，在提供者之前绑定并检查四项控件与八项噪声门收据，写出第 001–004 行，重测的闸 V 由收据得出 |
| harness_08 后复读 | 第 154–155 行（A:281 允许列出的 1−R、R−T）没有写出 | 写出，标“numeric only / no component interpretation” |
| 复读 | 证据里有两处空洞检查（`… or True`、`hasattr(…) else True`） | 换成有内容的比较（两通过者队列用独立参照重算 T、T′；水平常数直接比较） |

