# REPORT_CL436_SUPPLEMENT_01：冻结前补齐的五件事

2026-11-21（UTC+08:00）。派发 `cl448_rulings_o4_reader_supplement_blind_fit\PROMPT_CL436_SUPPLEMENT_01.md`（SHA-256 `387e3e44faffce05adc4c0b0360a7cb8440db907007e22838e68666aab95885f`，已核）。原回报 `REPORT_CL436.md`（`ddbfbd82…`）；本补充取代原回报中被改动的部分（代码见第 5 节，未决事项的对照见第 8 节），其余照旧有效。原派发的科学约束全部照旧：没有读任何评估真值、标注内容或训练集表的数值；真实提供者一次也没有调用。

## 结论

1. **五件事全部完成：**
   - 16 行补上独立参照，与其余行一样做逐值比较；
   - 第 11 项分层秩相关的已定义分支，在一个加大的合成队列上有独立参照可比；“格子不足”的分支保留在基础队列；
   - 规格 Noise 类要求的早期数组检查单独实现；
   - 第 269 行的人口计数改由收据提供，并与本次普查核对，代码里不再有常量；
   - 放行文件改为逐项摘要绑定，不做密码学签名。
2. **“等真实产物”的两件事也做了能做的部分：**
   - **CL308 消费端改写。** 我按 CL308 钉住的生产代码（`cl308_common.py`／`cl308_consumer.py`）与 241 上已有的真实文件核对了封存格式，发现与我原先声明的模式不一致，已改写消费端与合成封存生成器。
   - **真实收据接进来。** 四项原始控件收据与八项噪声门收据改为直接读真实格式；干跑里用读取器的生产函数解析了 241 上已存在的真实收据。
   - **“全部凭据齐备时放行”的分支。** 用合成的齐备收据演练了一次，仍是替身提供者。
3. **全入口替身干跑（run 15）：** 十类比较全部通过，共 899 项检查，失败 0。逐量表 271 行：257 行有独立逐值比较（D），14 行是读法、字面量与等级行，做分支或字面量检查（B），只执行、无比较的行（X）为 0。
4. **真实提供者零次构造、零次查找**，每颗替身种子单次扫描；第 3 节有证据。
5. **未冻结。** 新的冻结候选是 `exec/stage/dev15.tar`（`e2dc3987215af34f6739d974cd69e391b2021038f205a4652939312779af2d81`），记录见更新后的 `FREEZE_CANDIDATE_CL436.md`，逐文件 SHA 见 `CODE_SHA256SUMS.txt`。之后由审查方安排一次最终差异审阅。
6. **仍未解决**（第 8 节）：
   - 真实提供者的两个函数只做最终差异逐行审，不做演练（按补充 01）；
   - CL308 的真实封存还没有产出：消费端在真实布局的合成封存上跑过全流程，在 241 上用生产函数对唯一一个已产出分区的已写出部分核对过（头文件、索引顺序、逐行行数与分片有无）；
   - 种子 20261008 的 CL308 收据尚不存在。

## 1. 五件事逐项

### 1.1 16 行的独立参照（第 016–017、084–085、163、169、171、173、175、177、191–196 行）

新文件 `standin/harness_extra5.py`，不导入任何生产模块，按冻结定义独立重写。

| 行 | 冻结定义来源 | 参照怎么写 | 比较内容 |
|---|---|---|---|
| 016–017 | CL152 `cl152_desc.structure`／`window_row`（`072fa085…`）；Hrule:7–21 | 出局 = 最后一个占用的 S0 槽位（原生最远）；入局 = 当前有效、距离有限的界外候选中最近者，距离完全相同按账本顺序；L = 0、出局无效或无有效候选即无定义 | 每颗种子：均值、支持数与 `boundary_defined` 计数；绝对值的均值与支持数 |
| 084–085 | CL176 WOMD 移植（W:62–67,81–83）；与 CL168 T4 对账 | 四个方向（a→b、b→a、a→a、b→b）各数“源最优替换不弃权且 L ≥ 2”“L = 1”的窗数；可替换窗上两颗种子同一动作、同时弃权的窗数 | `T2_transfer_split.csv` 与 `T3_checks.csv` 的计数；`RUN_CHECKS.json` 里 `same_oracle_windows` 的脚本值 = 目标值 = 我的计数 |
| 163、169、171、173、175、177 | PLACEBO_TRUTH_SPEC v1.0 第 3 节、`cl240_core` 的供体规则、CL253 v1.1 第 5 节、补充说明 04 A:318–327 的 WOMD 随机流 | 供体池：同 P3 速度层、另一场景、J(S0) > 0，按 (J(S0), UTF-8 ID) 排名取最近 20 个；抽取：`Generator(PCG64(SeedSequence([20261118, 12, 种子序号, 字典序全集编号])))` 的 `integers(0, len(pool), 20)`；e′ 缩放到本窗 J(S0)；换对象菜单与 S0 六个原生模态菜单各自的 H′；反号、旋转 90°／270° 平均 | 两菜单 × 三种安慰剂的逐种子比值点值、A95 带（抽样 0–19,999，严格族）、分子分母支持数、空供体池计数 |
| 191–196 | CL247 `cv_pred`、`a0_est`／`a0_tier`、`y_mix`（ProfileCore `4234d407…`）；CL254 | 常速度：最后两个有效历史帧的速度外推到输出帧；a0：第 10–20 帧二次最小二乘，±0.5 m/s² 分三档，不可估计者只从交叉格排除 | Top-1、混合、常速度三个预测器 × 12 格（P3 三格与 P3×a0 九格）× 1/2/3 s：计数、均值、中位数；≤4 只出计数；a0 与 CV 不可用计数 |

### 1.2 第 11 项分层秩相关的已定义分支

基础队列（160 个缓存场景）每个分层格都不足 30 窗，所以只走“格子不足”的分支；这一分支保留，原有比较照旧。

新增合成队列 `item11_large`：600 个缓存场景，L 取 1–6（另有三个 L = 0），只有一个场景处在静止速度层。它跑完生产入口全流程（三颗种子加联合步骤），独立参照 `harness_extra5.item11_ref` 重算以下各项，逐对比较：
- 可替换窗上 (E_A+E_B)/2 的五分位切点与 L 的三分位切点；
- 箱号：小于等于该值的切点个数；
- 不足 30 的格与常数格的计数；
- 已计格的窗数加权 Spearman 均值，以及偏相关。

同一队列里，那个孤立的静止场景没有供体，两个菜单的空供体池计数都不为零，第 175、177 行的非零分支因此也有了比较。

### 1.3 早期数组检查（规格 Noise 类）

`harness_supp.early_array_check` 的做法：
- 调用生产评分路径：先 `seed_main.bound_modules` 核对绑定 SHA，再用 `scoring.score_ledger_window` 与 `scoring.draw_row_ades`。
- 真值用账本自己的 S0 Top-1 轨迹，掩码新建为全真。
- 覆盖原始账本、N1/N1b 全部行（以原始 S0 为真值），以及 N2 账本（以各自扰动后的 S0′ 为真值）。

要求：
- 原生损失恰为 0.0；
- 任何动作或任何噪声行都没有正收益。

这一项与最终等价（Noise 类逐行逐位比较）分开记账。

### 1.4 第 269 行：计数改由收据提供

新模块 `womdr/receipts.py` 的 `bind_population` 读取以下绑定摘要的收据，均为真实格式：
- **评估**：`CONVERSION_SUMMARY.json`（分片、场景、转换、失败）与 `INPUT_SUMMARY.json`（原生前窗数、缓存窗数、原生排除数）；
- **训练**：CL211 的 `final_summary.json` 与 `final_aggregate.json`（逐分片的场景、转换、预处理跳过、样本与跳过原因）。

在每个种子进程里、任何源访问之前，与本次普查核对：
- 原生前窗数 = 本次普查的原生前场景数 = 转换数；
- 缓存窗数 = 缓存；
- 原生排除数 = 例外清单行数 = 映射里的原生失败数；
- 训练侧汇总与逐分片逐项相等，每 epoch 步数 = ⌈样本数 ÷ 批大小⌉；
- 若配置给了登记数（`registered`），逐项相等。

任何一项不符即停（`population_receipt`／`population_registered`），被停种子没有访问记录。联合步骤要求三颗种子绑定的收据相同，把计数写进 `RESULTS.csv` 第 269 行，并附本次普查（C、F、cap、n）与按原因的排除数。`readings.py` 里的常量已删除。

真实收据也解析过（241 上运行，标签无关）：真实的评估汇总与 CL211 训练收据由生产函数 `bind_population` 解析，在原生前 5,867、缓存 5,858、排除 9 与规格第 269 行的登记数下全部对上（见第 3 节）。

### 1.5 放行文件的验证方式

`provider.verify_release` 改写：
- **放行文件内容：** 15 项必需凭据各自列出路径与 SHA-256（一项可以是多个文件），另含用户放行裁定记录的路径与 SHA-256，以及时间戳推送的提交号（40 位十六进制）。
- **入口验证：** 逐项重算摘要，任何一项缺失或不符即拒绝。
- **交叉绑定：** 放行文件还必须列出本次运行实际绑定的每一个输入摘要（控件收据、八项噪声门收据、种子封存、普查与例外清单、训练收据、CL429 表单），否则拒绝。
- **签名字段：** `signed_by`／`signature` 两个字段不再存在。

验证通过后，`run/RELEASE_<seed>.json` 只记身份、摘要与时间。原清单只有一个 `run/RELEASE.json`，因为每颗种子各一个进程，改为逐种子文件，同属清单第一行（行政记录）。

**齐备时放行的分支**，用合成的齐备收据演练：
- 命名队列 `release_granted` 以 `--mode standin --release … --release-sha …` 跑完三颗种子与联合步骤；
- 每颗种子写出放行记录，摘要与放行文件一致；
- 计数器显示真实提供者零构造、零查找，替身扫描各一次。

**五种拒绝**，同一函数、替身模式，各自拒绝且说明对得上：
- 一项凭据摘要不符；
- 缺裁定记录；
- 提交号格式不对；
- 缺一项必需凭据；
- 没有列出本次绑定的 CL429 表单。

另有：放行文件自身摘要不符拒绝；`--mode real` 不给放行文件仍在构造前拒绝（返回 4）。

## 2. 真实产物：CL308 封存格式与收据

### 2.1 CL308 消费端按真实格式重写

我原先声明的 `ROOT_MANIFEST.json` 模式与 CL308 实际写出的不一致。CL308 钉住的生产代码（本机 `cl308_womd_noise_controls_presealing\wave1\code\cl308_common.py`、`cl308_consumer.py`）与 241 上已产出的文件显示的实际格式：

- `gates/SEED_SEAL_<seed>.json`（`passed`、`manifest_sha256`、`identity_map_sha256`）；
- `gates/SEED_MANIFEST_<seed>.jsonl`（逐文件：method、a、kind、path、sha256、bytes、scenario_id）；
- 共用的 `gates/IDENTITY_MAP.jsonl`（scenario_id、w、k、L、槽位与候选 ID、superset_index、缓存 meta/npz 摘要、counts）；
- 每个分区一组 `HEADER.json`、`INDEX.jsonl`、`LAUNCHES.jsonl`、`RUNS.jsonl`；
- N1/N1b 分片只有 `traj`、`probs`、`top1`，行号 q 隐含 (o, r) = (q // L + 1, q % L)；N2 分片另有三个动作键字段，原生行在前。

`womdr/noise.py` 改写后的 `Seal`：
- 种子封存记录按绑定摘要打开，要求 `passed`；
- 清单与身份表按封存记录里的摘要核对；
- 身份表逐场景与缓存核对：k、L、槽位与候选 ID、superset_index、meta/npz 摘要、各方法的行数；
- 每个分区的 `HEADER.json` 须与绑定的原始账本三个摘要和缓存索引摘要一致，方法、幅度序号、种子、实验号、幅度值与字段集也须一致；
- `INDEX.jsonl` 顺序须等于身份表的 w 顺序，逐行行数与 w 对得上，分片有无与行数一致；
- 分片按清单的字节数与摘要读取，再查字段集、形状、dtype 与 N2 的动作键；
- 清单里缺某个分区，即该整组输入不可用（照报，不填补）。

合成封存生成器 `standin/cohort.make_noise` 改为产出同一布局，替身参照 `ref_core.Cohort.noise` 也改为经清单读取。

在 241 上对真实格式做的核对（只读，标签无关）：
- CL308 目前只产出一个分区（`data/20261006/N1/a0`），仍在写，尚无种子封存。
- 用生产函数 `Seal.partition` 对已写出的部分做验证，全部通过：头文件与绑定的原始账本、缓存摘要一致，索引顺序是身份表顺序的前缀，逐行行数与分片有无一致。
- 整个分区（缺 `RUNS.jsonl`、索引未满）被正确地判为不完整。

### 2.2 收据接进来

- **第 001–004 行**：直接读 CL250 的 `VERIFICATION_PHASE_B*.json`（`seeds.<seed>.gate`）。规则：
  - 原生输入逐位通过数 = 窗数 = 缓存；
  - 重复前向逐位通过数 = 窗数，最大轨迹差 ≤ 1e−5 m，最大分数差 ≤ 1e−6，Top-1 不一致数为 0；
  - 写回数 = 各缓存窗占用槽位之和；
  - 槽位一致数 = 窗数。
  `RESULTS.csv` 第 001–004 行写出状态与“通过数／应有数”。
- **八项噪声门**：直接读 CL308 的 `GATE_P/T/U/K/PSEUDOTRUTH.json`、`GATE_R_<seed>.json`、`GATE_V_<seed>.json` 与 `SEED_SEAL_<seed>.json` 的 `passed`；逐种子的收据须写本种子。正样本封存收据必须与噪声消费端绑定的种子封存是同一个文件。
- **替身配置**用这些格式的合成收据，分支为：控件某一项不过、某项噪声门不过、收据摘要不符。
- **真实收据的解析**在干跑里完成（第 3 节）。CL308 的 `GATE_PSEUDOTRUTH.json` 写着“array arithmetic PASS / production equivalence pending”，这一“生产等价”属于读取器放行项 `scorer_equivalence`。

## 3. 全入口替身干跑（run 15）

| 类 | 检查数 | 通过 | 检查族（括号内为该族条目数） | 附带计数 |
|---|---|---|---|---|
| Receipts/Scalar | 117 | 117 | eligibility_counts; final_list_order; H_Hdel_J0; winners_tie_rule; item_E_mean_n (3); item_H_mean_n (3); item_W_mean_n (3); item_Hdel_mean_n (3); item_Hdelall_mean_n (3); item_Hcomb_mean_n (3); item_random_swap_mean_n (3); item_order_mean_mean_n (3); item_order_absolute_mean_mean_n (3); item_order_max_mean_n (3); E_mean_mm (3); gate_point (3); cv_unavailable_count (3); action_ade_bitwise; branch_cap_fail; branch_empty_final; branch_unrecognized_failure; branch_missing_source; branch_receipt_mismatch; branch_control_fail; branch_gate_fail; branch_population_mismatch; branch_registered_mismatch; receipt_mismatch_before_access; control_fail_before_access; gate_fail_before_access; population_mismatch_before_access; registered_mismatch_before_access; rows_001_004_bound_pass; unit_gate_upper_zero_fails; unit_gate_upper_negative_passes; unit_gate_all_undefined_fails; unit_grade_n149; unit_grade_n150_criterion; unit_grade_lower_equals_half; unit_grade_no_signal_endpoints; unit_strict_band_one_undefined_draw_NA; unit_missing_ignoring_band_defined; unit_ordinary_quantile_any_nonfinite_NA; unit_levels_exact; final_candidate_counts (3); boundary_swap_mean_n (3); boundary_absolute_mean_n (3); release_granted_verifies; release_item_mismatch_refused; release_ruling_missing_refused; release_bad_commit_refused; release_missing_item_refused; release_unbound_input_refused; release_detached_digest_mismatch_refused; release_checks_no_real_construction; release_granted_seed (3); release_granted_joint_complete; real_cl250_controls (3); real_cl308_gates (3); real_cl308_K_*_passed_flag (3); real_cl308_P_*_passed_flag (3); real_cl308_R_*_passed_flag (2); real_cl308_T_*_passed_flag (3); real_cl308_U_*_passed_flag (3); real_cl308_V_*_passed_flag (2); real_cl308_pseudo_reference_array_*_passed_flag (3); real_population_receipts_reconcile_with_registered_counts | actions_compared=36516 |
| Noise | 183 | 183 | P_bar (24); signed (24); worst (24); aligned (24); draw_rows_bitwise; N2_native_error_change (6); rho (24); P_vs_H_spearman (24); N2_H_vs_Hprime (6); N2_Hprime_over_H (6); N2_same_winner (6); N2_within_D_agreement (6); N2_D_exclusions (6); early_array_zero_native_loss; early_array_no_positive_gain | rows_compared=236208, rows_bitwise=236208, early_ledger_windows=480, early_ledger_actions=36774, early_noise_rows=237552, early_n2_windows=960, early_n2_actions=73548 |
| Fit/Annotations | 198 | 198 | R2_mean (3); holdout_R2_mean (3); R2_above_09_fraction (3); full_fit_undefined_count (3); U32_abstain_mean (3); label_in_main (3); label_out_absolute_formal_direction (3); interaction_rms (3); row_only_rmse (3); col_only_rmse (3); alignment_raw_D (3); alignment_raw_U1 (3); alignment_raw_U32 (3); alignment_raw_Uall (3); alignment_raw_U1_minus_D (3); alignment_raw_U32_minus_U1 (3); alignment_raw_Uall_minus_U32 (3); alignment_abstain_D (3); alignment_abstain_U1 (3); alignment_abstain_U32 (3); alignment_abstain_Uall (3); alignment_abstain_U1_minus_D (3); alignment_abstain_U32_minus_U1 (3); alignment_abstain_Uall_minus_U32 (3); label_in_selected_rate (3); label_in_swap_endpoint_hit (3); label_in_swap_hit_difference (3); label_in_distance_endpoint_hit (3); label_in_distance_endpoint_difference (3); label_out_selected_rate (3); label_out_main (3); label_out_distance (3); label_out_absolute (3); label_out_matched (3); label_out_distance_matched (3); label_out_absolute_matched (3); label_out_type_VEHICLE (3); label_out_type_PEDESTRIAN (3); label_out_type_CYCLIST (3); label_out_history_2 (3); label_out_history_3 (3); label_out_permutation (3); label_out_swap_endpoint_hit (3); label_out_swap_hit_difference (3); label_out_distance_endpoint_hit (3); label_out_distance_endpoint_difference (3); label_out_deletion_endpoint_hit (3); label_out_deletion_hit_difference (3); label_in_distance (3); label_in_absolute (3); label_in_matched (3); label_in_distance_matched (3); label_in_absolute_matched (3); label_in_history_3 (3); label_in_permutation (3); label_out_history_1 (3); label_in_type_PEDESTRIAN (3); label_in_type_CYCLIST (3); label_in_history_1 (3); label_in_history_2 (3); label_in_type_VEHICLE (3); R2_median (3); holdout_R2_median (3); holdout_unavailable_count (3); holdout_undefined_count (3); coverage_counts (3) |  |
| Pair | 136 | 136 | T1_rep (3); T1_all (3); T3_st (3); T3_ts (3); T4_same (3); CL176_sum5_equals_T3 (3); branch_positive_tie; n2_zero_Hprime_R_NA; n2_other_eps_unaffected; CL176_five_terms (6); item11_constant_stratified (3); item11_partial (3); item11_uncontrolled (3); item11_undersized (3); CL168_T2/mean (3); CL168_T2/excluded (3); CL168_T4/both_abstain (3); CL168_T4/same_incl_abstain (3); CL168_T3/st/Hbar_dst (3); CL168_T3/ts/Hbar_dst (3); CL168_T3/st/ratio (3); CL168_T3/ts/ratio (3); CL168_T4/st/>m (3); CL168_T4/st/<-m (3); CL168_T4/st/within (3); CL168_T4/st/eq_m (3); CL168_T4/ts/>m (3); CL168_T4/ts/<-m (3); CL168_T4/ts/within (3); CL168_T4/ts/eq_m (3); CL168_T4/st/gd_mean (3); CL168_T4/ts/gd_mean (3); CL168_T4/st/Hdel_dst (3); CL168_T4/ts/Hdel_dst (3); CL168_T4/st/gd_ratio (3); CL168_T4/ts/gd_ratio (3); CL168_T4/absdJ0/scene (3); CL168_T4/absdJ0/wmean (3); CL168_T4/absdJ0/median (3); CL176_T1 (3); CL168_transfer_distribution (3); CL176_acted_counts (3); CL176_same_both_abstain (3); item11_large_stratified_defined (3); item11_large_partial (3); item11_large_cells (3); item11_large_at_least_one_counted_cell |  |
| Draws | 63 | 63 | prefix_independent; matrix_digest_independent; W1_point_pooled_before_draw; W1_A95_band_independent; W1_eq_W2_plus_W4_every_draw; H_over_E (3); Hcomb_over_E (3); top_5pct_H_share (3); median_E (3); mean_band_E (3); median_H (3); mean_band_H (3); median_Hdel (3); mean_band_Hdel (3); median_W (3); mean_band_W (3); pooled_C-train-S0_point_A95; pooled_C-eval-S0_point_A95; pooled_C(F0)-C-eval_point_A95; pooled_N4-C-eval_point_A95; pooled_S_donor-C-eval_point_A95; pooled_M2-C-eval_point_A95; pooled_N6-1se-C-eval_point_A95; row213_equals_W1; pooled_CG(F0)-C-eval_point_A95; pooled_S(F0)-C-eval_point_A95; pooled_N1-C-eval_point_A95; pooled_N2-C-eval_point_A95; pooled_N3-C-eval_point_A95; pooled_N5-C-eval_point_A95; pooled_N6-C-eval_point_A95; pooled_M1-C-eval_point_A95; contrast_N6-M1_point_A95; contrast_N6-M2_point_A95; contrast_N6-1se-N6_point_A95; contrast_C-eval-C-train_point_A95; companion_N6-M1_A98; companion_M2-C-eval_A98; endpoint_W2_point_A95_AF; endpoint_W3_point_A95_AF; endpoint_W4_point_A95_AF |  |
| Placebo/Profile | 81 | 81 | 12a_swap_sign (3); 12a_swap_rot (3); 12b_top1_3s_high_mean (3); 12b_small_cell_count_only (3); 12b_top1_mix_all_P3_cells (3); 12a_pooled_swap/donor; 12a_reading_swap/donor; 12a_pooled_native/donor; 12a_reading_native/donor; 12a_pooled_swap/sign; 12a_pooled_native/sign; 12a_pooled_swap/rot; 12a_pooled_native/rot; 12b_training_rows_copied; 12b_E_T_T_over_E; 12b_bias_reading; 12a_swap_donor (3); 12a_empty_pool_swap (3); 12a_native_donor (3); 12a_empty_pool_native (3); 12a_native_sign (3); 12a_native_rot (3); 12b_top1_all_12_cells_3_horizons (3); 12b_mix_all_12_cells_3_horizons (3); 12b_cv_all_12_cells_3_horizons (3); 12b_a0_and_cv_unavailable_counts (3); 12a_large_swap_donor (3); 12a_large_empty_pool_swap (3); 12a_large_swap_sign (3); 12a_large_swap_rot (3); 12a_large_native_donor (3); 12a_large_empty_pool_native (3); 12a_large_native_sign (3); 12a_large_native_rot (3); 12a_large_empty_pool_exercised |  |
| Arms | 7 | 7 | C_train_gain (3); zero_increment_non_replaceable (3); N6_1se_example_UStar1_SE1_all_off |  |
| Census/Forecasts | 52 | 52 | two_pass_passers; two_pass_delta; two_pass_m_mm_lowest_passer; two_pass_label; two_pass_search_na; two_pass_missing_pairs; two_pass_T_*_from_both_sources (2); two_pass_Tprime (2); two_pass_three_seed_means_na; one_pass_delta_na; one_pass_endpoints_na; one_pass_forecasts_inapplicable; zero_pass_reference_archive; three_seed_means_row158; forecast_P1; forecast_P2; forecast_P6; forecast_P7; forecast_P10.2; forecast_P10.3; forecast_P4; forecast_P15; forecast_P13; forecast_P5; forecast_P8; forecast_P14; results_rows_209_229_present; forecast_P3; forecast_P9_categorical_not_scored; forecast_P10.1_categorical_not_scored; forecast_P11.1_categorical_not_scored; forecast_P12.1_categorical_not_scored; forecast_P11.2; forecast_P12.2; forecast_P11.3; forecast_P12.3; forecast_item_counts_17; forecast_F_A1; forecast_F_A2; forecast_F_A3; forecast_F_B1; forecast_F_B2; forecast_F_B3; forecast_F_B4; forecast_F_B5; forecast_F_B6; forecast_F_C1; forecast_F_count; population_row269_from_receipts; population_registered_compared |  |
| Step 1a | 42 | 42 | R (6); Tprime (6); Sprime (6); T_ordinary (3); S (3); integrity_clean; draw_components; tamper_duplicate_record_counts; tamper_duplicate_record_stop_status; tamper_duplicate_record_retest_suppressed; tamper_missing_record_counts; tamper_missing_record_stop_status; tamper_missing_record_retest_suppressed; tamper_misbound_id_counts; tamper_misbound_id_stop_status; tamper_misbound_id_retest_suppressed; tamper_unmatched_action_counts; tamper_unmatched_action_stop_status; tamper_unmatched_action_retest_suppressed; tamper_abstention_valid_counts; tamper_abstention_valid_stop_status; zero_Hprime_invalidates_Tprime; rows_154_155_numeric_only |  |
| Literals | 20 | 20 | disclosures_exact_order; base_retest_sentence_exact; search_both_high; search_n1_only; search_n1b_only_sqrt14; search_boundary_l_equals_0_50; search_low_u_equals_0_20; search_numbers_only_missing_band; search_sqrt14_text; retest_branch3; retest_branch4_equality; retest_branch5_endpoints; retest_branch2_Sprime_only; retest_branch2_order_S_then_Sprime; retest_step1_fail; retest_step1_equal_passes; retest_integrity_stop; retest_missing_band_numbers_only; retest_witness_despite_missing_band; forecast_P1_archival_not_scored |  |

合计 899 项检查，899 项通过。
未通过：无

边界证据：
- 放行文件缺失：refused；计数器 {"real_annotation_lookups": 0, "real_constructed": 0, "real_lookups": 0, "synthetic_scans": {}}
- 放行文件摘要不符：refused；计数器 {"real_annotation_lookups": 0, "real_constructed": 0, "real_lookups": 0, "synthetic_scans": {}}
- 生产入口以 `--mode real` 且不给放行文件启动：rc 4，停止记录 {"category": "release_refused", "detail": "no release supplied", "stage": "provider"}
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
| gate_fail | {"20261006": null, "20261007": "complete", "20261008": "complete"} | noise_gate_failed / receipts |  |
| population_mismatch | {"20261006": null, "20261007": null, "20261008": null} | population_receipt / receipts |  |
| registered_mismatch | {"20261006": null, "20261007": null, "20261008": null} | population_registered / receipts |  |
| control_fail | {"20261006": "complete", "20261007": "complete", "20261008": null} | label_free_control_failed / receipts |  |
| positive_tie | {"20261006": "complete", "20261007": "complete", "20261008": "complete"} | cl176_positive_tie / joint:ordinary_pairs |  |
| n2_zero_Hprime | {"20261006": "complete", "20261007": "complete", "20261008": "complete"} | — | passing [20261006, 20261007, 20261008]; m_mm ref 20261007; endpoints {"W1": "丁", "W2": "丁", "W3": "丁", "W4": "丁"}; search numbers only; retest step 1 failed or required R missing: investigate |
| two_pass_no_ref | {"20261006": "complete", "20261007": "complete", "20261008": "complete"} | — | passing [20261006, 20261008]; m_mm ref 20261006; endpoints {"W1": "丁", "W2": "丁", "W3": "丁", "W4": "丁"}; search not applicable; retest not applicable |
| one_pass | {"20261006": "complete", "20261007": "complete", "20261008": "complete"} | — | passing [20261008]; m_mm ref 20261008; endpoints {"W1": null, "W2": null, "W3": null, "W4": null}; search not applicable; retest not applicable |
| zero_pass | {"20261006": "complete", "20261007": "complete", "20261008": "complete"} | — | passing []; m_mm ref 20261007; endpoints {"W1": null, "W2": null, "W3": null, "W4": null}; search not applicable; retest not applicable |
| release_granted | null | — |  |
| item11_large | {"20261006": "complete", "20261007": "complete", "20261008": "complete"} | — |  |

补充 01 的专项证据：

- 放行拒绝的五种变体（替身模式，同一验证函数）：item_mismatch → item file absent or digest mismatch: checkpoints；ruling_missing → user release ruling absent；bad_commit → timestamp push commit absent or malformed；missing_item → required item absent: scorer_equivalence；unbound_input → release does not bind the configured input: cl429_tables_bound
- 齐备放行队列：三颗种子 rc {"20261006": 0, "20261007": 0, "20261008": 0}，联合 rc 0，停止记录 None
- 241 上真实收据的解析（生产函数）：CL250 控件 {"20261006": {"native_input": "pass", "repeat_forward": "pass", "write_back": "pass", "slot_identity": "pass"}, "20261007": {"native_input": "pass", "repeat_forward": "pass", "write_back": "pass", "slot_identity": "pass"}, "20261008": {"native_input": "pass", "repeat_forward": "pass", "write_back": "pass", "slot_identity": "pass"}}；CL308 噪声门 {"20261006": {"present": ["K", "P", "R", "T", "U", "V", "pseudo_reference_array"], "refused": "receipt_binding", "detail": "noise gate positive_seal absent", "missing": ["positive_seal"]}, "20261007": {"present": ["K", "P", "R", "T", "U", "V", "pseudo_reference_array"], "refused": "receipt_binding", "detail": "noise gate positive_seal absent", "missing": ["positive_seal"]}, "20261008": {"present": ["K", "P", "T", "U", "pseudo_reference_array"], "refused": "receipt_binding", "detail": "noise gate R absent", "missing": ["R", "V", "positive_seal"]}}；人口收据 {"checks": {"eval_converted_plus_failures": true, "eval_before_native_equals_census": true, "eval_cached_equals_cache": true, "eval_exclusions_equal_exception_manifest": true, "eval_before_minus_exclusions": true, "training_shards": true, "training_scenes": true, "training_targets": true, "training_exclusions_by_reason": true, "training_steps_per_epoch": true}, "registered_compared": true}
- 早期数组检查覆盖：early_ledger_windows 480，early_ledger_actions 36774，early_noise_rows 237552，early_n2_windows 960，early_n2_actions 73548
- 加大队列 `item11_large`：种子状态 {"20261006": "complete", "20261007": "complete", "20261008": "complete"}，停止记录 None
- 补充步骤的异常：无

基础队列写出的文件（全部在封闭清单内）：

| 文件（相对运行根） | 个数 | 允许的类别 | 合成队列中的总字节 |
|---|---|---|---|
| `joint/DONE` | 1 | K 键 | 31 |
| `joint/FORECASTS.csv` | 1 | G 登记聚合 + K 键 + L 访问后标量 | 3035 |
| `joint/INTEGRITY.json` | 1 | G 登记聚合 + L 访问后标量 + K 键 | 3199 |
| `joint/READINGS.json` | 1 | G 登记聚合 + K 键 + L 访问后标量 | 36639 |
| `joint/RESULTS.csv` | 1 | G 登记聚合 + K 键 + L 访问后标量 | 17544 |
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
| `seed/<seed>/SEED_AGGREGATES.json` | 3 | G 登记聚合 + L 访问后标量 + K 键 | 160028 |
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

## 4. 逐量表 271 行（更新）

状态码同原回报：D = 同一次替身调用里的独立逐值比较通过；B = 分支、单元、字面量或纯算术检查通过；X = 只执行、无独立比较（本次为 0 行）。

| 行 | 规格名称 | 比较类 | 模块／函数 | 替身证据（检查名） | 状态 |
|---|---|---|---|---|---|
| 001 | 1 · Native input | Receipts | receipts.bind_controls; seed_main (stage receipts); readings rows 001-004 | rows_001_004_bound_pass; branch_receipt_mismatch; branch_control_fail; *_before_access; real_cl250_controls_* (real CL250 receipts on 241) | D 已实现，独立比较通过 |
| 002 | 1 · Repeat forward | Receipts | receipts.bind_controls; seed_main (stage receipts); readings rows 001-004 | rows_001_004_bound_pass; branch_receipt_mismatch; branch_control_fail; *_before_access; real_cl250_controls_* (real CL250 receipts on 241) | D 已实现，独立比较通过 |
| 003 | 1 · Write-back | Receipts | receipts.bind_controls; seed_main (stage receipts); readings rows 001-004 | rows_001_004_bound_pass; branch_receipt_mismatch; branch_control_fail; *_before_access; real_cl250_controls_* (real CL250 receipts on 241) | D 已实现，独立比较通过 |
| 004 | 1 · Slot identity | Receipts | receipts.bind_controls; seed_main (stage receipts); readings rows 001-004 | rows_001_004_bound_pass; branch_receipt_mismatch; branch_control_fail; *_before_access; real_cl250_controls_* (real CL250 receipts on 241) | D 已实现，独立比较通过 |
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
| 016 | 3 · Boundary swap | Scalar | items18.cl152_quantities / boundary_swap / window_row_items18 | boundary_swap_mean_n_* (own CL152 endpoint rule) | D 已实现，独立比较通过 |
| 017 | 3 · Absolute boundary gain | Scalar | items18.cl152_quantities / boundary_swap / window_row_items18 | boundary_absolute_mean_n_* | D 已实现，独立比较通过 |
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
| 084 | 7 · CL176 Acted counts | Pair | wrappers.cl176_run (CL176 WOMD port) | CL176_acted_counts_* (all four directions) | D 已实现，独立比较通过 |
| 085 | 7 · CL176 Same selected / both abstaining checks | Pair | wrappers.cl176_run (CL176 WOMD port) | CL176_same_both_abstain_* (with CL168 T4 reconciliation) | D 已实现，独立比较通过 |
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
| 129 | 9 · N1 P̄ | Noise / draws | noise.Seal / noise.NoiseHook / noise.search_stats (CL308 seal consumer, real layout) | P_bar_*; draw_rows_bitwise; early_array_zero_native_loss; early_array_no_positive_gain | D 已实现，独立比较通过 |
| 130 | 9 · N1 ρ | Noise / draws | noise.Seal / noise.NoiseHook / noise.search_stats (CL308 seal consumer, real layout) | rho_* | D 已实现，独立比较通过 |
| 131 | 9 · N1 Signed gain | Noise / draws | noise.Seal / noise.NoiseHook / noise.search_stats (CL308 seal consumer, real layout) | signed_* | D 已实现，独立比较通过 |
| 132 | 9 · N1 Worst loss | Noise / draws | noise.Seal / noise.NoiseHook / noise.search_stats (CL308 seal consumer, real layout) | worst_* | D 已实现，独立比较通过 |
| 133 | 9 · N1 P versus H | Noise / draws | noise.Seal / noise.NoiseHook / noise.search_stats (CL308 seal consumer, real layout) | P_vs_H_spearman_* | D 已实现，独立比较通过 |
| 134 | 9 · N1 Aligned maximum | Noise / draws | noise.Seal / noise.NoiseHook / noise.search_stats (CL308 seal consumer, real layout) | aligned_* | D 已实现，独立比较通过 |
| 135 | 9 · N1b P̄ | Noise / draws | noise.Seal / noise.NoiseHook / noise.search_stats (CL308 seal consumer, real layout) | P_bar_*; draw_rows_bitwise; early_array_zero_native_loss; early_array_no_positive_gain | D 已实现，独立比较通过 |
| 136 | 9 · N1b ρ | Noise / draws | noise.Seal / noise.NoiseHook / noise.search_stats (CL308 seal consumer, real layout) | rho_* | D 已实现，独立比较通过 |
| 137 | 9 · N1b Signed gain | Noise / draws | noise.Seal / noise.NoiseHook / noise.search_stats (CL308 seal consumer, real layout) | signed_* | D 已实现，独立比较通过 |
| 138 | 9 · N1b Worst loss | Noise / draws | noise.Seal / noise.NoiseHook / noise.search_stats (CL308 seal consumer, real layout) | worst_* | D 已实现，独立比较通过 |
| 139 | 9 · N1b P versus H | Noise / draws | noise.Seal / noise.NoiseHook / noise.search_stats (CL308 seal consumer, real layout) | P_vs_H_spearman_* | D 已实现，独立比较通过 |
| 140 | 9 · N1b Aligned maximum | Noise / draws | noise.Seal / noise.NoiseHook / noise.search_stats (CL308 seal consumer, real layout) | aligned_* | D 已实现，独立比较通过 |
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
| 160 | 11 · Stratified rank correlation | Pair | item11.item11 | item11_large_stratified_defined_*; item11_large_at_least_one_counted_cell; item11_constant_stratified_* (base: NA branch) | D 已实现，独立比较通过 |
| 161 | 11 · Undersized cells | Pair | item11.item11 | item11_undersized_*; item11_large_cells_* | D 已实现，独立比较通过 |
| 162 | 11 · Constant cells | Pair | item11.item11 | item11_undersized_*; item11_large_cells_* | D 已实现，独立比较通过 |
| 163 | 12a · Swap donor ratio | Placebo | item12.Item12Hook (12a) + readings 12a pooled | 12a_swap_donor_* (own CL240 pools and WOMD stream; point, A95, supports); 12a_large_swap_donor_* | D 已实现，独立比较通过 |
| 164 | 12a · Swap pooled donor ratio | Placebo / census | item12.Item12Hook (12a) + readings 12a pooled | 12a_pooled_* (mean of independently recomputed seed ratios) | D 已实现，独立比较通过 |
| 165 | 12a · Swap sign ratio | Placebo | item12.Item12Hook (12a) + readings 12a pooled | 12a_swap_sign_*; 12a_swap_sign (band) | D 已实现，独立比较通过 |
| 166 | 12a · Swap pooled sign ratio | Placebo / census | item12.Item12Hook (12a) + readings 12a pooled | 12a_pooled_* (mean of independently recomputed seed ratios) | D 已实现，独立比较通过 |
| 167 | 12a · Swap rotation ratio | Placebo | item12.Item12Hook (12a) + readings 12a pooled | 12a_swap_rot_*; 12a_swap_rot (band) | D 已实现，独立比较通过 |
| 168 | 12a · Swap pooled rotation ratio | Placebo / census | item12.Item12Hook (12a) + readings 12a pooled | 12a_pooled_* (mean of independently recomputed seed ratios) | D 已实现，独立比较通过 |
| 169 | 12a · Native modes donor ratio | Placebo | item12.Item12Hook (12a) + readings 12a pooled | 12a_native_donor_*; 12a_large_native_donor_* | D 已实现，独立比较通过 |
| 170 | 12a · Native modes pooled donor ratio | Placebo / census | item12.Item12Hook (12a) + readings 12a pooled | 12a_pooled_* (mean of independently recomputed seed ratios) | D 已实现，独立比较通过 |
| 171 | 12a · Native modes sign ratio | Placebo | item12.Item12Hook (12a) + readings 12a pooled | 12a_native_sign_* | D 已实现，独立比较通过 |
| 172 | 12a · Native modes pooled sign ratio | Placebo / census | item12.Item12Hook (12a) + readings 12a pooled | 12a_pooled_* (mean of independently recomputed seed ratios) | D 已实现，独立比较通过 |
| 173 | 12a · Native modes rotation ratio | Placebo | item12.Item12Hook (12a) + readings 12a pooled | 12a_native_rot_* | D 已实现，独立比较通过 |
| 174 | 12a · Native modes pooled rotation ratio | Placebo / census | item12.Item12Hook (12a) + readings 12a pooled | 12a_pooled_* (mean of independently recomputed seed ratios) | D 已实现，独立比较通过 |
| 175 | 12a · Swap empty-pool count | Placebo | item12.Item12Hook (12a) + readings 12a pooled | 12a_empty_pool_swap_*; 12a_large_empty_pool_swap_*; 12a_large_empty_pool_exercised | D 已实现，独立比较通过 |
| 176 | 12a · Swap donor reading | Literals | readings (12a donor reading) | 12a_reading_swap|donor / native|donor | B 已实现，分支／单元检查通过 |
| 177 | 12a · Native modes empty-pool count | Placebo | item12.Item12Hook (12a empty pool) | 12a_empty_pool_native_*; 12a_large_empty_pool_native_*; 12a_large_empty_pool_exercised | D 已实现，独立比较通过 |
| 178 | 12a · Native modes donor reading | Literals | readings (12a donor reading) | 12a_reading_swap|donor / native|donor | B 已实现，分支／单元检查通过 |
| 179 | 12b · Top-1 1 s mean | Profile | item12.Item12Hook (12b evaluation profile) | 12b_top1_all_12_cells_3_horizons_*; 12b_mix_all_12_cells_3_horizons_* | D 已实现，独立比较通过 |
| 180 | 12b · Top-1 1 s median | Profile | item12.Item12Hook (12b evaluation profile) | 12b_top1_all_12_cells_3_horizons_*; 12b_mix_all_12_cells_3_horizons_* | D 已实现，独立比较通过 |
| 181 | 12b · Top-1 2 s mean | Profile | item12.Item12Hook (12b evaluation profile) | 12b_top1_all_12_cells_3_horizons_*; 12b_mix_all_12_cells_3_horizons_* | D 已实现，独立比较通过 |
| 182 | 12b · Top-1 2 s median | Profile | item12.Item12Hook (12b evaluation profile) | 12b_top1_all_12_cells_3_horizons_*; 12b_mix_all_12_cells_3_horizons_* | D 已实现，独立比较通过 |
| 183 | 12b · Top-1 3 s mean | Profile | item12.Item12Hook (12b evaluation profile) | 12b_top1_all_12_cells_3_horizons_*; 12b_mix_all_12_cells_3_horizons_* | D 已实现，独立比较通过 |
| 184 | 12b · Top-1 3 s median | Profile | item12.Item12Hook (12b evaluation profile) | 12b_top1_all_12_cells_3_horizons_*; 12b_mix_all_12_cells_3_horizons_* | D 已实现，独立比较通过 |
| 185 | 12b · Probability-weighted trajectory 1 s mean | Profile | item12.Item12Hook (12b evaluation profile) | 12b_top1_all_12_cells_3_horizons_*; 12b_mix_all_12_cells_3_horizons_* | D 已实现，独立比较通过 |
| 186 | 12b · Probability-weighted trajectory 1 s median | Profile | item12.Item12Hook (12b evaluation profile) | 12b_top1_all_12_cells_3_horizons_*; 12b_mix_all_12_cells_3_horizons_* | D 已实现，独立比较通过 |
| 187 | 12b · Probability-weighted trajectory 2 s mean | Profile | item12.Item12Hook (12b evaluation profile) | 12b_top1_all_12_cells_3_horizons_*; 12b_mix_all_12_cells_3_horizons_* | D 已实现，独立比较通过 |
| 188 | 12b · Probability-weighted trajectory 2 s median | Profile | item12.Item12Hook (12b evaluation profile) | 12b_top1_all_12_cells_3_horizons_*; 12b_mix_all_12_cells_3_horizons_* | D 已实现，独立比较通过 |
| 189 | 12b · Probability-weighted trajectory 3 s mean | Profile | item12.Item12Hook (12b evaluation profile) | 12b_top1_all_12_cells_3_horizons_*; 12b_mix_all_12_cells_3_horizons_* | D 已实现，独立比较通过 |
| 190 | 12b · Probability-weighted trajectory 3 s median | Profile | item12.Item12Hook (12b evaluation profile) | 12b_top1_all_12_cells_3_horizons_*; 12b_mix_all_12_cells_3_horizons_* | D 已实现，独立比较通过 |
| 191 | 12b · Constant velocity 1 s mean | Profile | item12.Item12Hook (12b evaluation profile) | 12b_cv_all_12_cells_3_horizons_*; 12b_a0_and_cv_unavailable_counts_* | D 已实现，独立比较通过 |
| 192 | 12b · Constant velocity 1 s median | Profile | item12.Item12Hook (12b evaluation profile) | 12b_cv_all_12_cells_3_horizons_*; 12b_a0_and_cv_unavailable_counts_* | D 已实现，独立比较通过 |
| 193 | 12b · Constant velocity 2 s mean | Profile | item12.Item12Hook (12b evaluation profile) | 12b_cv_all_12_cells_3_horizons_*; 12b_a0_and_cv_unavailable_counts_* | D 已实现，独立比较通过 |
| 194 | 12b · Constant velocity 2 s median | Profile | item12.Item12Hook (12b evaluation profile) | 12b_cv_all_12_cells_3_horizons_*; 12b_a0_and_cv_unavailable_counts_* | D 已实现，独立比较通过 |
| 195 | 12b · Constant velocity 3 s mean | Profile | item12.Item12Hook (12b evaluation profile) | 12b_cv_all_12_cells_3_horizons_*; 12b_a0_and_cv_unavailable_counts_* | D 已实现，独立比较通过 |
| 196 | 12b · Constant velocity 3 s median | Profile | item12.Item12Hook (12b evaluation profile) | 12b_cv_all_12_cells_3_horizons_*; 12b_a0_and_cv_unavailable_counts_* | D 已实现，独立比较通过 |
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
| 269 | Base census · Population and exposure | Receipts / census | receipts.bind_population; readings.population | population_row269_from_receipts; branch_population_mismatch; branch_registered_mismatch; real_population_receipts_reconcile_with_registered_counts | D 已实现，独立比较通过 |
| 270 | Appendix A · Paper disclosures | Literals | readings.Frozen.disclosures | disclosures_exact_order | B 已实现，分支／单元检查通过 |
| 271 | 15 · P1′ archival entry | Forecasts | readings.forecasts (P1 archival, item counts) | forecast_P1_archival_not_scored | B 已实现，分支／单元检查通过 |
| 272 | 15 · Forecast item counts | Forecasts / census | readings.forecasts (P1 archival, item counts) | forecast_item_counts_17 (tally of the 17 independently checked binary items) | D 已实现，独立比较通过 |

## 5. 代码改动（`dev10.tar` → `dev15.tar`）

冻结文件零改动：包内 `cl131/`、`frozen/`、`scorer/`、`cl298/` 与管辖文本逐字节不变，冻结核心改动账（`exec/FROZEN_TOUCH_LEDGER.json`，8 处）不变。改动的 17 个文件：

| 文件 | dev10 | dev15 |
|---|---|---|
| `receipts_real/cl211/final_aggregate.json` | （新文件） | `02fd9f3cbcaf…` |
| `receipts_real/cl211/final_summary.json` | （新文件） | `66630da45e46…` |
| `standin/cohort.py` | `8ed368c7f482…` | `b281c5143ef1…` |
| `standin/harness.py` | `db474e575b6b…` | `94fb3bf22269…` |
| `standin/harness_extra.py` | `fd8d643318ec…` | `40d7e5b38f5b…` |
| `standin/harness_extra5.py` | （新文件） | `252aa7c93513…` |
| `standin/harness_more.py` | `96619d0ce423…` | `43e9cb29bab1…` |
| `standin/harness_supp.py` | （新文件） | `773410c010e5…` |
| `standin/ref_core.py` | `b508e3b55ea9…` | `182423f3fb26…` |
| `womdr/inputs.py` | `c86238f06d50…` | `e7c42a75a463…` |
| `womdr/item12.py` | `5533ce93845e…` | `24f43a39cf36…` |
| `womdr/noise.py` | `76073d237aa4…` | `7d061c0903b5…` |
| `womdr/provider.py` | `4133bcf9778f…` | `76875f53b2b4…` |
| `womdr/readings.py` | `6880ee304c41…` | `5a13b9b6879b…` |
| `womdr/receipts.py` | （新文件） | `8b20a1e3f70d…` |
| `womdr/seed_main.py` | `9025f0401efe…` | `b33ba7f3857f…` |
| `womdr/writers.py` | `c4091381c98e…` | `ae7eb4086d49…` |


生产代码的改动，逐文件：
- `provider.py`：放行验证（第 1.5 节）；`select_provider` 返回（提供者, 放行摘要），替身模式给了放行文件时同样验证；`RealProvider` 从验证结果读取定位表与标注绑定，这两项只在内存里，不写出。
- `receipts.py`（新）：第 001–004 行、八项噪声门与第 269 行的收据绑定（第 1.4、2.2 节）。
- `seed_main.py`：收据阶段改用新的绑定函数，在提供者之前核对人口收据、正样本封存与噪声封存的一致性；写出 `run/RELEASE_<seed>.json`。
- `noise.py`：CL308 消费端按真实格式重写（第 2.1 节）。
- `readings.py`：第 001–004 行写出通过数与应有数；第 269 行来自收据，删除常量。
- `item12.py`：记下 CL429 训练侧记录数（只是计数）。
- `inputs.py`：删除旧的收据绑定函数。
- `writers.py`：白名单加 `run/RELEASE_<seed>.json`。

替身与参照：
- `cohort.py`：真实格式的合成收据、人口收据、CL308 布局的合成封存、放行文件生成器；
- `harness.py`：新队列与检查的编排，每个补充步骤出错都记为失败检查并留下回溯；
- `harness_extra5.py`、`harness_supp.py`：新检查；
- `ref_core.py`、`harness_more.py`、`harness_extra.py`：改为经清单读取噪声分片，删去旧的第 269 行常量检查。

部署包另带 CL211 的两份训练收据（`receipts_real/cl211/`，标签无关，本机原件 SHA 与 CL211 清单一致），供干跑解析真实格式。

## 6. 写出文件

封闭清单只多了一类：`run/RELEASE_<seed>.json`，属 K/L（行政记录：身份、摘要与时间）。基础队列在 run 15 中写出的文件全部落在清单之内，列表见第 3 节。

## 7. 本补充访问过的路径；声明

241 上新增的只读访问，只读键名、字段类型或计数，均为标签无关：
- CL308 的 `work/gates`：列目录；`GATE_*.json` 与 `IDENTITY_MAP.jsonl` 读键名与 `passed`；
- CL308 的 `work/data/20261006/N1/a0`：列目录，读 `HEADER.json`、`INDEX.jsonl`；生产函数 `Seal.partition` 做的验证没有打开任何分片；
- `formal_v1/`、`phase_b_r3/`、`phase_b_s3/`：列目录；
- `VERIFICATION_PHASE_B.json`、`VERIFICATION_PHASE_B_S3.json`：读 `seeds.<seed>.gate` 字段；
- `INPUT_SUMMARY.json`、`CONVERSION_SUMMARY.json`：读结构，干跑里由生产函数解析。

ssh 调用：#864、#866、#867、#878、#882、#883、#887、#889、#892、#894–896、#898、#901–904、#911–913 、#958–961 及之后 run 15 的等待与取证。

本机读了：
- CL308 钉住的代码（`cl308_consumer.py`、`cl308_common.py`、`tests/cl308_reference.py`）；
- CL211 的 `final_summary.json`、`final_aggregate.json`；
- CL250 的 `REPORT_CL250_PHASE_B.md`；
- 规格来源表里的冻结文本（PLACEBO_TRUTH_SPEC、CL253 v1.1 第 5 节、补充说明 04 第 4 节，以及 B2、StageA 的相应行）。

声明：本补充没有打开、列出或读取任何含未来帧标签的内容、标注内容或 CL429 训练集表的数值；真实提供者零次构造、零次查找；本报告与回复中没有任何由真实评估数据或训练集表算出的数值。出现的计数（5,858、5,867、9、77,678 与第 269 行的训练侧计数）都是登记稿与已有回报里的标签无关计数。

## 8. 仍未解决的事项

1. **真实提供者**：`RealProvider.scan`／`annotations` 按补充 01 不做演练，留待最终差异审阅逐行审。
2. **CL308 真实封存**：尚未产出。消费端已按 CL308 钉住的代码与已产出分区的前缀核对过；种子封存与全部 10 个分区齐备之后，应在不读真值的前提下用生产函数 `Seal` 对真实封存完整打开一次（只读清单、索引、头文件与分片的摘要和形状）。若不一致，就改消费端并重跑干跑。种子 20261008 的 CL308 收据要等第二波。
3. **噪声门收据的种子覆盖**：P、T、U、K、伪真值五项是共用文件，我只要求 `passed` 为真，没有核对它们的覆盖范围包含哪一颗种子；它们的内部字段（如 `per_seed`）等真实全部收据出来后再确定是否要逐种子核对。
4. **第 269 行的登记数**：只在 `registered` 配置给出时逐项比较。正式读取的配置应给出规格第 269 行的数；干跑里已用真实收据确认这些数逐项对上。
5. **14 行 B**（等级、读法、字面量、P9–P12 类别项、P1′、附录披露）仍按分支、字面量检查，没有数值可逐值比较。
6. 对照原回报第 10.2 节九条：
   - 第 1 条（真实提供者）仍未决，见上面第 1 条；
   - 第 2 条（签名）按审查方定的逐项摘要绑定解决；
   - 第 3 条（CL308 封存格式）消费端已对齐，待真实封存，见上面第 2 条；
   - 第 4 条（收据）改为直接读真实格式，并解析了已有的真实收据；
   - 第 5–7、9 条已解决；
   - 第 8 条（凭据齐备时放行）用合成的齐备收据演练过；真实凭据齐备后的放行仍要等真实收据。
