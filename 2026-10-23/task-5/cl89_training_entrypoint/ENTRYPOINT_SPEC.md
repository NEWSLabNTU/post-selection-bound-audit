# ENTRYPOINT_SPEC：裁定 → 实现 → 测试对照表（CL v0.89 P1；DRAFT_NOT_FROZEN）

状态：**实现候选的对照表**，不是批准、冻结或放行记录。优先级：批准附言 `APPROVAL_NOTE_CL_v0_89.md`（6a8b4b26…）> §1.1 用户裁定原文 > 提示（968bf26f…）> 草稿。草稿里的候选没有写成要求。

文件简称：
- `附言` = `cl89_training_entrypoint\APPROVAL_NOTE_CL_v0_89.md`
- `1357` / `1403` / `1409` / `1417` = `cl86_training_gate_prep\RULINGS_2026-10-30_<时刻>_*.md`
- `1859` = `cl86_training_gate_prep\RULINGS_2026-10-28_1859.md`
- `A86` = `cl86_training_gate_prep\APPROVAL_NOTE_CL_v0_86.md`
- `提示` = `PROMPT_CL_v0_89_training_entrypoint_local.md`

「闭合」列：**能** = 本地纯逻辑可闭合实现层；**替身** = 只能在替身 / 夹具上走通控制流；**服务器** = 须另批的服务器步骤才能闭合。本表的「能」只指实现逻辑，不指真实训练行为。

## 0. 冲突核对结论

逐条对读附言、六份裁定原文和提示后，**未发现裁定之间的冲突**，也未发现依据 SHA 不符。附言已明确解决的提示内部差异（提示作废部分）：

| 提示位置 | 原写法 | 处理依据 |
|---|---|---|
| 第 11 行 | 不得为测试填入候选值 | 附言第 35 行：夹具可用标明合成用途的值，不回填模板、不成缺省、不进正式运行 |
| 第 62 行 | 种子执行顺序待核 | 附言第 22 行与 1859 第 45 行：20261006 先行，另两种子为必补项；不是批准训练 |
| 第 70 行 | 记录进程级环境变量 | 附言第 19 行：只采集预先列明的白名单，未设置也记录 |
| 第 89–90 行 | 沿续跑关系回溯；epoch 1–100 恰好一次 | 附言第 15–16 行：沿同分支顺序前驱，连接处核恢复来源；运行中只查前缀，冻结才查 1–100 |
| 第 105、118 行 | 服务器 ABI 4 | 附言第 23 行与第 51 行附注：有直接探测证据，写「服务器 Landlock ABI 4，来源为 10/30 两次运行时探测；服务器重启或更换内核后须重测」 |
| 第 108 行 | 逐张量 | 附言第 26 行：递归核对键、类型、数组 / 张量、标量 |

源码上有四处影响设计、但**不构成裁定冲突**的事实（行号都已核对），写在这里供审查：

1. **读取布局不需要新建目录。** `base_dataset.py` 第 47–48 行由 `train_data_path` 末两段与 `cache_path` 拼出 `cache_path/<dataset_name>/<phase>`；生产产物是 `…/data/h5/<batch>/file_list.pkl`（`run_full_autobot_h5.py` 第 274 行）。取 `cache_path=…/data`、`train_data_path=<占位>/<batch>/h5` 可对上，无软链接、无复制。这只是**选项**，相关字段仍是待裁定（#7、#9、#12），未填值。
2. **记录键来源。** 键 = `data_loaded_keys[idx]`（第 108、503 行），即 H5 组名 `<dataset_name>-<worker>-<cnt>-<i>`（第 138 行）；生产写入时 `dataset_name=<batch_id>_sample`（`native_write`），`h5_path=<product>/0.h5`。第 98 行 `data_loaded.update(file_list)` 对跨根同键**静默覆盖**，所以清单核对必须按根核计数，不能只看全局。
3. **Lightning 2.1.4 的 epoch 末顺序（本机旁证，服务器版本待核）。** `fit_loop.py` 第 372–382 行：`on_train_epoch_end` 钩子先于 epoch 级 `update_lr_schedulers`。按此顺序，epoch 末 checkpoint 里的调度器尚未 step。这直接影响里程碑（10/20/30/40/50）在恢复后的行为，已列入 `SERVER_TEST_PLAN.md` 的学习率里程碑测试，并让入口把每步学习率写入步日志。
4. **Lightning 2.1.4 的迭代器时点（本机旁证，服务器版本待核）。** `fit_loop.py` 第 258 行 `iter(data_fetcher)` 在 `setup_data` 内，早于第 323 行 `on_train_start`；`training_epoch_loop.py` 第 168 行恢复时不重建迭代器。所以 generator 必须在 `on_load_checkpoint` 还原，全局 RNG 在首个恢复 epoch 的 `on_train_epoch_start` 还原。详见 `RESUME_STATE_PLAN.md`。

## 1. 附言（最高优先）

| ID | 原文引用 | 实现机制 | 代码位置 | 测试名 | 闭合 |
|---|---|---|---|---|---|
| P-1a | 附言 15「沿同一分支的顺序前驱收集」 | 主链从叶子沿 `prev_same_branch` 走；到分支首行才跳 `resume_origin` | `lineage_check.py` `main_chain` | `test_chain_40_resume_30_to_100` | 能 |
| P-1b | 附言 15「连接处核对恢复来源」 | 分支首行须满足 origin 存在、SHA 相符、epoch = origin+1、global_step 递增 | `lineage_check.py` `check_structure` | `test_junction_epoch_gap_rejected`、`test_junction_origin_sha_mismatch_rejected` | 能 |
| P-1c | 附言 15「不能跳过中间 epoch，也不能混入被放弃分支」 | 主链只含叶子回溯到的行；放弃分支单列 `abandoned` | `lineage_check.py` `main_chain` | `test_chain_40_resume_30_to_100`、`test_abandoned_branch_not_in_candidates` | 能 |
| P-1d | 附言 16「运行中检查已完成前缀；最终冻结才要求 1–100」 | `check_running_prefix` 与 `check_final` 分开 | `lineage_check.py` | `test_running_prefix_epoch_1_ok`、`test_final_requires_all_100`、`test_running_prefix_gap_rejected` | 能 |
| P-2 | 附言 19「环境变量白名单；不整份导出；未设置也记录」 | `ENV_WHITELIST` 常量，未设置记 `unset`，不读其它键 | `entry_determinism.py` `snapshot_env` | `test_env_whitelist_records_unset`、`test_env_snapshot_excludes_secrets` | 能 |
| P-3a | 附言 22「20261006 先行，另两种子为必补项」 | `seed_policy` 常量；其它种子须给 20261006 的 lineage SHA | `entry_config.py` `check_seed` | `test_seed_outside_locked_set_rejected`、`test_followup_seed_needs_first_seed_evidence` | 能 |
| P-3b | 附言 23「服务器 ABI 不凭内核版本；本地 ABI 只属本地」 | 报告用语按第 51 行附注；WSL 读数单独登记 | `landlock_shell_candidate.py`、`REPORT.md`、`SERVER_TEST_PLAN.md` | `test_abi_is_probed_at_runtime` | 服务器 |
| P-3c | 附言 24「Lightning、解释器、保存 / 恢复接口保持待验证」 | 模板字段标待验证；运行记录写实际值 | `RUN_CONFIG_TEMPLATE.json`、`train_entry.py` `write_run_record` | `test_template_marks_runtime_unverified` | 服务器 |
| P-4a | 附言 26「比较器递归核对键、类型、数组 / 张量、标量，不跳过非张量」 | `deep_compare`；未知类型判不相同 | `compare_runs.py` | `test_deep_compare_detects_scheduler_scalar`、`test_deep_compare_detects_python_rng_tuple`、`test_deep_compare_detects_numpy_rng_array`、`test_deep_compare_key_set_difference`、`test_deep_compare_type_difference`、`test_deep_compare_unknown_type_not_skipped` | 能 |
| P-4b | 附言 27「说明有序清单、sampler、generator、worker 随机状态如何恢复或确定性重建」 | 文档 + 代码：清单 SHA 绑定、generator 状态入 checkpoint、`persistent_workers=False`、世界状态校验 | `RESUME_STATE_PLAN.md`、`entry_checkpoint.py` `capture_rng_state` / `verify_resume_binding` | `test_resume_rejects_manifest_mismatch`、`test_rng_roundtrip_all_sources`、`test_resume_matches_uninterrupted_on_standin` | 替身；服务器闭合 |
| P-4c | 附言 28「曝光以进入训练步骤为准，分 rank 与全局，不计预取」 | `on_train_batch_start` 记录；按 rank 落盘，汇总单列 | `entry_samples.py` `ExposureRecorder` / `aggregate_exposure` | `test_exposure_excludes_prefetched`、`test_exposure_rank_and_global_tables` | 替身 |
| P-5a | 附言 31「可实现预算 / 写入接口及夹具反例，记录保存峰值如何受约束」 | `BudgetGuard`、`BoundedWriter` | `entry_budget.py` | `test_budget_reservation_short`、`test_budget_global_below_floor`、`test_budget_two_copy_peak_exceeds`、`test_bounded_writer_stops_mid_write`、`test_budget_mid_write_recheck_stops` | 能 |
| P-5b | 附言 31「真实接入未闭合时必须拒绝正式运行；不能拿一次实测当硬上界」 | 非 `test` 模式一律拒绝；上界只来自配置的写入硬限，不来自实测 | `entry_budget.py` `RealLedgerBackend`、`train_entry.py` | `test_formal_refused_while_ledger_not_closed`、`test_guard_has_no_measured_size_input` | 能（拒绝逻辑） |
| P-5c | 附言 32「不记到 autobot_h5，不新增阶段或账本语义」 | 不 import 账本；只出选项 | `LEDGER_FIT_REVIEW.md` | `test_entry_does_not_touch_ledger` | 能 |
| P-6 | 附言 35「合成值不回填模板、不成缺省、不进正式运行」 | `synthetic_test_values` 只在 `test` 模式可用；正式模式出现即拒绝 | `entry_config.py` | `test_synthetic_values_refused_in_formal`、`test_template_has_no_synthetic_values`、`test_no_silent_default_for_pending` | 能 |

## 2. 1357（训练配置）

| ID | 原文引用 | 实现机制 | 代码位置 | 测试名 | 闭合 |
|---|---|---|---|---|---|
| R1357-1 | 第 10 行「不构建或读取 dev loader，sanity 为 0，无依赖验证指标的调度、早停、选模」 | 只调用一次 `build_dataset(cfg, val=False)`；`fit` 不传 `val_dataloaders`；`num_sanity_val_steps=0`；无 EarlyStopping | `train_entry.py` `build_trainer_kwargs` / `run_fit` | `test_flow_no_val_dataset_no_val_loader`、`test_trainer_kwargs_sanity_zero`、`test_validation_path_in_config_rejected` | 替身 |
| R1357-2 | 第 11 行「dev 最优 = 训练后在预定 checkpoint 集合上的补充结果；主检查点是最后 epoch」 | `lineage_check.py freeze` 出候选清单与主检查点 | `lineage_check.py` `candidate_list` | `test_main_checkpoint_is_last_epoch`、`test_abandoned_branch_not_in_candidates` | 能 |
| R1357-3 | 第 14 行「每个完成的 epoch 保存，不按 dev 淘汰，monitor=None；保存参数须按绑定版本核实」 | `EpochPublishCheckpoint`（`Checkpoint` 公开基类子类），`monitor=None`，不淘汰。**未用 ModelCheckpoint**（理由见偏离登记 #5） | `entry_checkpoint.py` | `test_callback_monitor_none_saves_every_epoch`、`test_callback_never_deletes` | 替身；服务器核版本 |
| R1357-4 | 第 15 行「禁止按 mtime 自动续训；新训练 ckpt_path=None；恢复须路径、SHA、运行身份」 | 入口无搜索逻辑；`resume` 必填三项并与 lineage 比对 | `train_entry.py`、`entry_checkpoint.py` `resolve_resume` | `test_train_mode_ckpt_path_none`、`test_mtime_newest_unregistered_refused`、`test_resume_requires_path_sha_identity`、`test_resume_sha_mismatch_refused`、`test_source_has_no_mtime_search` | 能 |
| R1357-5 | 第 16 行「保留范围、恢复状态、空间预算训练前闭合」 | 保留全部；预算字段必填；未闭合拒绝 | `entry_budget.py`、`entry_config.py` | `test_pending_budget_rejected`、`test_formal_refused_while_ledger_not_closed` | 服务器 |
| R1357-6 | 第 19 行「不重排针对 agent / 槽位及 S0 输入基线」 | 入口不触碰 record 内容；只包一层索引 | `entry_samples.py` `IdentityTrackingDataset` | `test_tracking_dataset_record_unchanged` | 替身 |
| R1357-7 | 第 21 行「须核 strategy、sampler、shuffle、set_epoch、drop_last、种子」 | `#5` 必填；训练开始写 `sampler_record`；探针记录 `set_epoch` 调用 | `entry_samples.py` `describe_sampler`、`train_entry.py` `build_recorder` | `test_sampler_record_written`、`test_set_epoch_calls_recorded` | 替身 |
| R1357-8 | 第 23 行「max_data_num ≥ |H|；不等式不能独自证明成员完整」 | 配置校验 + 清单核对两道 | `entry_config.py` `_check_roots`、`entry_samples.py` `check_membership` | `test_max_data_num_below_H_rejected`、`test_max_data_num_null_allowed`、`test_truncation_detected_by_manifest` | 能 |
| R1357-9 | 第 24 行「成员与曝光两层；numpy 种子在构建前设定；绑定加载调用次序」 | `ShuffleTrace` 记录每次 `np.random.shuffle` 的调用行、长度、前后状态 SHA | `entry_determinism.py` `ShuffleTrace`、`train_entry.py` | `test_shuffle_trace_real_base_dataset_line_528`、`test_shuffle_trace_extra_call_rejected`、`test_shuffle_trace_problem_stops_the_entry`、`test_seed_set_before_dataset_build` | 替身（真实 `get_data_list` 源码 + 替身依赖） |

## 3. 1403（入口规则）

| ID | 原文引用 | 实现机制 | 代码位置 | 测试名 | 闭合 |
|---|---|---|---|---|---|
| R1403-1 | 第 9 行「严格确定性；不支持就报错；不降为 warning」 | `use_deterministic_algorithms(True, warn_only=False)`、核回读；`Trainer(deterministic=True)` 不用 `"warn"`；on_train_start 再核 | `entry_determinism.py` `enable_strict_determinism` / `assert_strict` | `test_strict_mode_real_torch_cpu`、`test_warn_only_rejected`、`test_trainer_deterministic_true` | 替身；CUDA 须服务器 |
| R1403-2 | 第 9 行「绑定版本、精度、随机源、DataLoader/sampler、进程级环境变量」 | 运行记录写全；`required_process_env` 必填，取值由版本决定（未填）；缺失即拒绝 | `train_entry.py` `write_run_record`、`entry_determinism.py` `check_required_env` | `test_run_record_contents`、`test_required_env_mismatch_refused` | 替身；服务器 |
| R1403-3 | 第 10–14 行「固定小段两次独立启动：身份与顺序、初始状态、未舍入逐步损失、指定检查点状态一致」 | `segment` 模式；`compare_runs.py` 四类比对 | `train_entry.py`、`compare_runs.py` | `test_compare_identical_runs_pass`、`test_compare_last_ulp_loss_differs`、`test_compare_one_tensor_differs`、`test_compare_order_differs`、`test_two_independent_standin_runs_match` | 替身；服务器 |
| R1403-4 | 第 16 行「不能只比 epoch 平均，不能用整文件 SHA；只宣称该绑定环境与测试范围内复现；另做短程恢复测试」 | 工具不读 SHA 作判据；结论句固定 | `compare_runs.py` `conclude` | `test_compare_ignores_file_sha_same_state`、`test_conclusion_wording_limited` | 能 |
| R1403-5 | 第 17 行「无 dev 依赖：源码 / 调用链检查 + 连续访问记录或有效拒绝机制」 | 入口静态检查 + Landlock 候选；未部署前不算闭合 | `tests/test_static_checks.py`、`landlock_shell_candidate.py` | `test_entry_has_no_dev_path_constant`、`test_entry_never_builds_val` | 替身；服务器 |
| R1403-6 | 第 18–20 行「候选 = 主链 1–100 各一；恢复前有效的仍属集合；多版本按主链选一；不完整不得称全部 100」 | `candidate_list`；`claims_all_100` 字段 | `lineage_check.py` | `test_chain_40_resume_30_to_100`、`test_incomplete_chain_does_not_claim_all_100` | 能 |
| R1403-7 | 第 23 行「身份 = 根 / 产物 + 记录键；有序清单；序列化固定；SHA」 | canonical JSON Lines；身份字段固定 | `entry_samples.py` `build_manifest` / `manifest_sha256` | `test_manifest_serialization_fixed`、`test_manifest_order_sensitive` | 能 |
| R1403-8 | 第 24 行「每根及全局无遗漏、无额外、无重复，数量 = Σ|H|；不只比总数或去重集合」 | 按根 Counter 比较 | `entry_samples.py` `check_membership` | `test_membership_missing`、`test_membership_extra`、`test_membership_duplicate`、`test_membership_count_mismatch`、`test_membership_swap_between_roots` | 能 |
| R1403-9 | 第 25 行「次数表与 sampler、drop_last、分布式补齐逐项对上」 | `expected_counts` 三类规则 + 逐样本比较 | `entry_samples.py` `reconcile_exposure` | `test_reconcile_sequential_ok`、`test_reconcile_drop_last`、`test_reconcile_distributed_padding`、`test_reconcile_mismatch_named` | 能 |
| R1403-10 | 第 27 行「小夹具只验实现，真实成员须获准读取」 | 措辞与计划 | `SERVER_TEST_PLAN.md` | 不适用（文档） | 服务器 |
| R1403-11 | 第 29–30 行「预算覆盖临时、last / 恢复副本、日志、失败留存；分逻辑 / 分配；保存前查、保存后核；不扩容、不删；计两份峰值」 | `BudgetGuard` 字段与行为 | `entry_budget.py` | `test_budget_two_copy_peak_exceeds`、`test_post_save_logical_and_allocated_separate`、`test_guard_never_deletes_or_extends`、`test_failure_leftover_counted` | 能（夹具） |

## 4. 1409（外壳、主链、覆盖）

| ID | 原文引用 | 实现机制 | 代码位置 | 测试名 | 闭合 |
|---|---|---|---|---|---|
| R1409-1 | 第 11 行「施加前已打开的 fd 不受约束；兄弟线程不自动受限；干净启动；检查继承资源」 | 施加前查 `/proc/self/fd` 与线程数，多余即拒绝 | `landlock_shell_candidate.py` | `test_inherited_fd_refused`、`test_extra_thread_refused`（WSL） | WSL；服务器 |
| R1409-2 | 第 12 行「不放行包含 dev 的共同父目录；不放宽到项目根」 | 白名单校验：祖先判定、根目录判定 | `landlock_shell_candidate.py` `validate_whitelist` | `test_whitelist_parent_of_forbidden_rejected`、`test_whitelist_root_rejected`、`test_whitelist_not_normalized_rejected` | 能 |
| R1409-3 | 第 13 行「访问被拒与有完整记录是两件事」 | 只记应用层 errno；报告不称审计 | `landlock_shell_candidate.py`、`REPORT.md` | `test_sentinel_denied_after_readable`（WSL） | WSL；服务器 |
| R1409-4 | 第 15 行「旧外壳不动；变体另批」 | 新文件，标 `CANDIDATE`，不 import 旧外壳 | `landlock_shell_candidate.py` | `test_candidate_marked_and_standalone` | 能 |
| R1409-5 | 第 17 行「RUN_LINEAGE.jsonl；写完并核验后才追加；未登记不入评估」 | 发布后回读 SHA 再追加；`unregistered_files` | `entry_checkpoint.py` `_publish`、`lineage_check.py` | `test_lineage_written_only_after_publish`、`test_failed_publish_no_lineage_line`、`test_unregistered_file_not_candidate` | 替身 |
| R1409-6 | 第 18 行「由恢复关系和选定分支推导；不靠 mtime；无永久主链标志」 | 行内无主链字段；检查器拒绝该字段 | `lineage_check.py` | `test_main_flag_field_rejected` | 能 |
| R1409-7 | 第 19 行「本任务剩余预占和实时全局空间都要过；账本适配须验证」 | `before_save` 同查两者 | `entry_budget.py`、`LEDGER_FIT_REVIEW.md` | `test_budget_reservation_short`、`test_budget_global_below_floor` | 能 |
| R1409-8 | 第 21–22 行「预先列明覆盖；代表性子集不是全部路径；首次不支持即停」 | `coverage` 清单：观测项与声明项分开；未覆盖单列 | `compare_runs.py` `coverage_report`、`train_entry.py` | `test_coverage_lists_uncovered`、`test_coverage_separates_observed_declared`、`test_nondeterministic_op_stops_run` | 替身；服务器 |

## 5. 1417（收口）

| ID | 原文引用 | 实现机制 | 代码位置 | 测试名 | 闭合 |
|---|---|---|---|---|---|
| R1417-1 | 第 9 行「查询实际 ABI 并实测」 | 运行时 syscall 取 ABI，写进回执 | `landlock_shell_candidate.py` `probe_abi` | `test_abi_is_probed_at_runtime` | WSL；服务器 |
| R1417-2 | 第 10 行「候选证据组合，不称全程审计；哨兵先证存在可读，再证打不开；不读真实 dev」 | 哨兵测试三步；对照白名单内文件 | `tests/wsl_landlock_sentinel.py` | `test_sentinel_denied_after_readable`、`test_allowed_control_readable` | WSL |
| R1417-3 | 第 11 行「训练根逐个绑定，不放行 data/h5」 | 同 R1409-2 | `landlock_shell_candidate.py` | `test_whitelist_parent_of_forbidden_rejected` | 能 |
| R1417-4 | 第 15–18 行「两种关系分开；无环、父 SHA、epoch / global_step 顺序、1–100 恰好一次」 | 行内两字段；四类检查 | `lineage_check.py` | `test_cycle_rejected`、`test_parent_sha_missing_rejected`、`test_parent_sha_mismatch_rejected`、`test_epoch_duplicate_rejected`、`test_epoch_skip_rejected`、`test_global_step_not_increasing_rejected` | 能 |
| R1417-5 | 第 19 行「叶子只追加；改选须预定理由，不依 dev；评估前冻结叶子和清单」 | `leaf_decision`、`candidate_freeze` 行 | `lineage_check.py` | `test_leaf_change_without_reason_rejected`、`test_leaf_change_with_dev_basis_rejected`、`test_leaf_change_with_registered_reason_ok`、`test_leaf_change_after_freeze_rejected` | 能 |
| R1417-6 | 第 20–25 行「完整 epoch 是最终集成验收；drop_last=False 不保证尾批；不替代双运行」 | 写入计划判据；`tail_batch` 只按实际记录 | `SERVER_TEST_PLAN.md`、`compare_runs.py` | `test_coverage_tail_batch_observed_only` | 服务器 |
| R1417-7 | 第 27 行「其余路径由严格检查约束，遇到即停」 | 异常不捕获降级 | `train_entry.py` | `test_nondeterministic_op_stops_run` | 替身 |

## 6. 1859 与 A86

| ID | 原文引用 | 实现机制 | 代码位置 | 测试名 | 闭合 |
|---|---|---|---|---|---|
| R1859-1 | 1859 第 44 行「固定 100 epoch、最后 epoch 主检查点；最终解析须核实」 | 模板值 100（来源注明）；入口核合并后 `max_epochs == 100` | `entry_config.py`、`train_entry.py` `resolve_model_config` | `test_max_epochs_must_be_100`、`test_resolved_max_epochs_checked` | 替身；最终解析须服务器 |
| R1859-2 | 1859 第 45 行 | 同 P-3a | 同 P-3a | 同 P-3a | 能 |
| R1859-3 | 1859 第 48 行「RNG 范围、绑定、恢复、预算、外壳仍是待实现，不能签成已通过」 | 实现候选 + 待验证标注 | 全部 | 不适用（措辞） | 服务器 |
| R1859-4 | 1859 第 49 行「optimizer 入口最终解析未核」 | 运行记录写实际 `optimizer.defaults` | `train_entry.py` `build_recorder` | `test_run_record_contents` | 替身；服务器 |
| R1859-5 | 1859 第 70 行「starting_frame 必须核配置」 | 必填字段，按根列表，无缺省 | `entry_config.py` | `test_no_silent_default_for_pending` | 能 |
| RA86-1 | A86 第 21、23 行「固定 epoch；最后 epoch 主检查点；dev 最优只作密封补充；A1 只是方向」 | 同 R1357-1 / R1357-2；报告不写「可训练」 | 同左 | 同左 | 能 |

## 7. 提示第 4 节机制覆盖核对

| 提示节 | 机制 | 对应 ID |
|---|---|---|
| §4.1 | 四模式、SHA 核对、待裁定拒绝、运行记录、只建训练集、无 dev 常量 | R1357-1、R1403-2、P-2、P-6、R1403-5；模式测试 `test_cli_modes_exist`、`test_config_sha_mismatch_refused`、`test_pending_marker_refused_formal`、`test_test_mode_allows_pending_with_synthetic` |
| §4.2 | 严格确定性、随机源、shuffle 次序 | R1403-1、R1403-2、R1357-9 |
| §4.3 | 身份清单、max_data_num、曝光表 | R1403-7、R1403-8、R1357-8、R1403-9、P-4c |
| §4.4 | 保存内容、lineage、主链、检查器、恢复 | R1409-5、R1417-4、R1417-5、P-1a–d、R1357-4；保存内容测试 `test_checkpoint_contains_required_state` |
| §4.5 | 预算守卫 | P-5a、P-5b、R1403-11、R1409-7 |
| §4.6 | 账本核对（只报告） | P-5c；`LEDGER_FIT_REVIEW.md` |
| §4.7 | Landlock 候选 | R1409-1–4、R1417-1–3、P-3b |
| §4.8 | 运行比对工具 | R1403-3、R1403-4、P-4a、R1409-8 |
| §4.9 | 偏离登记 | `ENTRYPOINT_DEVIATION_REGISTER_v1_DRAFT.md` |
| §5 | 提示列举的反例 | 上表测试名；`tests/test_spec_refs.py` 机械核对本表每个测试名都存在 |
| §6 | 服务器侧准备 | `SERVER_ENV_READ_PLAN.md`、`server_env_read\`、`SERVER_TEST_PLAN.md`；测试 `test_remote_metadata_never_imports_torch`、`test_remote_import_variant_no_cuda_calls`、`test_remote_lists_names_sizes_only`、`test_remote_refuses_unlisted_root`、`test_runner_requires_approval_and_confirmation`、`test_runner_one_shot` |

## 7a. 实现中追加的项（不来自单条裁定，是实现候选自己的防线或核对）

| ID | 内容 | 依据 | 代码位置 | 测试名 | 闭合 |
|---|---|---|---|---|---|
| X-1 | 读取路径前置检查：`base_dataset` 拼出的路径须等于绑定目录且已有 `file_list.pkl`，不建缓存 | 提示第 12 行；`base_dataset.py` 第 47–48、62–64 行 | `train_entry.py` `check_read_layout` | `test_read_layout_mismatch_refused` | 替身；服务器 |
| X-2 | 调度器对齐：`last_epoch` 须等于已完成 epoch，否则停止 | §0 第 3 点；`RESUME_STATE_PLAN.md` §4 | `entry_checkpoint.py` `build_publisher` | `test_resume_scheduler_misalignment_stops` | 替身；服务器里程碑测试 |
| X-3 | 真实 `get_data_list` 截断被清单核对抓到 | 1357 第 23 行 | `entry_samples.py` | `test_max_data_num_cuts_real_get_data_list`、`test_membership_refusal_from_real_read` | 替身 |
| X-4 | 真实 `DistributedSampler` 顺序与重放函数一致（本机 torch 2.8.0） | 1403 第 25 行 | `entry_samples.py` `distributed_order` | `test_distributed_order_matches_real_sampler` | 本机旁证；服务器版本待核 |
| X-5 | 测试是否抓错：逐个注入故障，看对应测试是否失败 | 本任务的质量核对 | `tests/mutation_check.py` | 不适用（工具） | 能 |

**更正（实现阶段发现）：** 写本表时读的账本服务端是 `task_D_v0_9` 里的副本（e1c1b551…），不是生产配置绑定的版本。`LEDGER_FIT_REVIEW.md` 已改读绑定版本 81af7620…（`SERIAL_CONFIG_C2R_v4_1_B.json` 第 162 行），行号以它为准。本表的裁定对照不受影响。

## 8. 明确不实现（停止规则与附言范围内）

- 账本接入、新阶段、新计费规则：只报告选项（`LEDGER_FIT_REVIEW.md`）。
- 读 H5 所需的新缓存布局、软链接、复制：不实现；§0 第 1 点的路径映射只作选项报告。
- `MultiStepLR(verbose=True)` 的适配：只建字段；只接受 `none`，其它取值拒绝，因为适配方式待服务器版本确认后裁定（#23）。
- 非目标模型占位模块（偏离 #10）：不实现，真实导入失败即停，待服务器读取后裁定。
- `RUN_CONFIG_TEMPLATE.json` 的待裁定取值：一律不填。
