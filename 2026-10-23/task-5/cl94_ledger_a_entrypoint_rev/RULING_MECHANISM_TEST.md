# 裁定 → 机制 → 测试（CL v0.94 P2）

闭合状态一律限于本地：「夹具」= 合成值 + 纯逻辑；「替身」= 替身 Lightning / OmegaConf / h5py + 真实 `base_dataset.py` 源码 + CPU torch；「绑定账本」= 只读载入绑定副本 81af7620… 在临时目录运行。真实 Lightning、真实 H5、GPU 都没有碰。CL89 `ENTRYPOINT_SPEC.md` 的 1357、1403、1409、1417 各行机制未改的部分仍然有效，原件保留；本表只列 CL94 修订项。

## 4.1 写入路径全部纳入预算守卫（23:14 第 2 点）

| 规则 | 机制 | 测试 | 闭合 |
|---|---|---|---|
| 运行记录、样本清单在守卫建立后才写 | `train_entry.py` `run_inner`：事件暂存 `EventBuffer`，先 `entry_budget.py` `BudgetGuard` 的 `open`，再写 | `test_run_record_and_manifest_after_the_reservation`、`test_refused_run_writes_nothing`、`test_no_byte_before_the_first_authorization` | 替身 |
| 日志、曝光表、谱系、核验记录走受控路径 | `entry_budget.py` `ControlledFiles`：先按块授权，再写；根外拒绝 | `test_all_small_files_measured_inside_log_reserve`、`test_log_reserve_exhausted_stops_before_writing_past_it`、`test_write_outside_root_refused`、`test_every_run_file_goes_through_the_controlled_path` | 替身 + 静态 |
| 谱系与预算日志自身计入预算 | `_log` 写入同样计费；已授权未写的空间不算作 checkpoint 可用 | `test_budget_rows_are_charged_too`、`test_granted_space_stays_held_back_from_checkpoints` | 夹具 |
| `initial_model_state.pt` 保存前后检查与写入中复查 | `train_entry.py` `_reserved_run` + `entry_budget.py` `save_state_bounded` | `test_initial_model_state_gates`、`test_initial_model_state_over_limit_stops`、`test_initial_model_state_mid_write_recheck_stops` | 替身 |
| `checkpoint_complete` 只在发布、SHA 回读、预算后检之后 | `entry_checkpoint.py` `build_publisher`：改名 → 回读 → `after_save` → 完成行 → `post_complete` | `test_after_save_failure_leaves_no_completion_line`、`test_sha_readback_failure_leaves_no_completion_line` | 替身 |
| 未过检查的 checkpoint 即使有完成行也不进候选 | `lineage_check.py` `publication_problems`：预算日志须有该 SHA 唯一且通过的 `after_save`、`post_complete`；`candidate_problems`、`qualify_row` 都查 | `test_post_complete_failure_leaves_line_that_is_not_a_candidate`、`test_forged_completion_line_is_not_a_candidate`、`test_final_report_refuses_chain_without_evidence`、`test_resume_from_ineligible_checkpoint_refused` | 替身 + 夹具 |
| 保存峰值如何有界 | 见 `entry_budget.py` 文件头：两份副本峰值 = 2 × 配置硬限；写入硬限；写入中复查；后检。硬限只来自配置，不取实测值 | `test_budget_two_copy_peak_exceeds`、`test_guard_has_no_measured_size_input`、`test_bounded_writer_stops_mid_write` | 夹具；**其他写入者不受本机制约束，只能靠全局复查发现** |
| 不重开已有根 | `train_entry.py` `check_fresh_root`、`entry_ledger.py` `TrainingLedgerBackend` | `test_existing_output_root_refused`、`test_existing_root_refused_before_reserving`、`test_same_root_resume_refused` | 替身 + 绑定账本 |
| 成功与失败都结算 | `settle_success` 最后执行、`settle_failure` 在异常路径 | `test_settled_on_success_and_on_failure`、`test_failed_run_is_held_and_billing_stays`、`test_full_flow_on_real_ledger_semantics` | 替身 + 绑定账本 |

## 4.2 跨根恢复（23:20）

| 规则 | 机制 | 测试 | 闭合 |
|---|---|---|---|
| CLOSED_RESIDUAL 不作废也不授效 | 只要求父根已结算（`entry_ledger.py` `parent_state`），checkpoint 逐个判 | `test_settled_state_alone_is_no_pass`、`test_parent_state_settled_only` | 替身 + 绑定账本 |
| 逐个核文件 SHA、完成记录、身份与配置绑定、恢复状态、发布与预算 | `entry_checkpoint.py` `qualify_row`、`recovery_state_problems`、`verify_parent_chain` | `test_settled_state_alone_is_no_pass`、`test_missing_recovery_state_refused`、`test_resume_refused_on_different_config`、`test_resume_from_ineligible_checkpoint_refused` | 替身 |
| 临时、未登记、不匹配不纳入 | `entry_checkpoint.py` `resolve_resume` 只认登记行 | `test_part_or_unregistered_file_refused`、`test_mtime_newest_unregistered_refused` | 替身 |
| 合格旧分支 + 新分支成主链；放弃的留在链外并计费 | `lineage_check.py` `main_chain`、`abandoned` | `test_old_1_30_new_31_100_is_the_main_chain`、`test_resume_new_root_cross_root_chain` | 夹具 + 替身 |
| 只读显式绑定的根；父引用绑定运行、分支、epoch、SHA、根 | `lineage_check.py` `load_bound_roots`、`ORIGIN_KEYS`；`--bound-roots` 取代按文件的 CLI | `test_unbound_root_refused`、`test_lineage_sha_binding_refused`、`test_origin_without_root_identity_rejected`、`test_origin_naming_another_root_rejected`、`test_origin_naming_another_run_rejected`、`test_unbound_parent_of_parent_refused` | 夹具 + 替身 |
| 无环、连接一致、epoch 连续唯一，记录每个候选来自哪个根 | `check_structure` 沿用；`lineage_check.py` `candidate_list` 带 `root_id` | `test_cycle_rejected`、`test_junction_epoch_gap_rejected`、`test_chain_of_three_roots` | 夹具 + 替身 |
| 恢复用新身份、新根、新预占 | `check_fresh_root`；账本 `task_id` 唯一 | `test_output_overlapping_parent_refused`、`test_second_use_of_identity_refused`、`test_parent_still_active_refuses_resume` | 绑定账本 |

## 4.3 核验记录与唯一有效记录（23:24、23:36）

| 规则 | 机制 | 测试 | 闭合 |
|---|---|---|---|
| 只追加，存新写域，计入预占，不写回旧根 | `entry_verification.py` `VerificationStore`，走 `verification` 子预留 | `test_store_only_appends`、`test_store_refuses_old_root`、`test_verification_reserve_charged`、`test_verification_reserve_exhausted_stops` | 夹具 |
| 不得先写后计入 | 没有受控文件对象就拒绝 | `test_store_refuses_without_budget` | 夹具 |
| 绑定旧根、SHA、规则版本、结果、证据来源 | `entry_verification.py` `make_record`、`content_sha256` | `test_record_needs_evidence_source`、`test_edited_record_rejected` | 夹具 |
| 更正、撤销显式引用记录身份 + 内容 SHA，同对象 | `entry_verification.py` `reference_to`、`current_result` | `test_reference_with_wrong_content_sha_rejected`、`test_reference_by_id_only_rejected`、`test_cross_object_reference_rejected`、`test_cross_root_reference_rejected` | 夹具 |
| 不只凭一次历史通过 | 主链检查用引用图求当前结果 | `test_historic_pass_then_revocation_unusable`、`test_pass_corrected_to_fail_unusable`、`test_one_revoked_row_blocks_chain`、`test_revoked_parent_refuses_resume` | 夹具 + 替身 |
| 分叉、多末端、冲突即阻塞，不按时间或末行 | 同上 | `test_fork_blocks`、`test_fork_blocks_even_when_both_ends_pass`、`test_two_unreplaced_ends_block`、`test_conflicting_independent_results_block`、`test_order_and_time_never_pick`、`test_last_line_does_not_win_a_fork`、`test_conflicting_parent_records_refuse_resume` | 夹具 + 替身 |
| 跨对象、缺失、循环拒绝 | 同上 | `test_missing_reference_rejected`、`test_cycle_rejected` | 夹具 |
| 唯一末端为撤销 = 无可用通过 | 同上 | `test_historic_pass_then_revocation_unusable`、`test_revoked_then_corrected_uses_the_unique_end` | 夹具 |
| 规则版本精确一致，旧版本不带入 | 同上；`verify_parent_chain` 要求批准版本等于代码实现版本 | `test_old_rule_version_pass_not_carried`、`test_verification_rule_version_exact`、`test_old_version_pass_refuses_resume` | 夹具 + 替身 |
| 读取根显式绑定 | `entry_verification.py` `load_records` 按 {path, sha256} | `test_read_root_explicitly_bound` | 夹具 |
| 没有核验的跨根链不放行 | `lineage_check.py` `candidate_problems` | `test_no_verification_blocks_cross_root_chain` | 夹具 |

## 4.4–4.10

| 条 | 规则 | 机制 | 测试 | 闭合 |
|---|---|---|---|---|
| 4.4 | 不符即停并查原因；不预批额外 step | 文案改写；入口不补 step；每步记 `scheduler_states` | `test_resume_scheduler_misalignment_stops`、`test_misalignment_message_does_not_conclude_a_cause` | 替身；**真实行为由 T6 判定** |
| 4.4 | 比较每个实际 optimizer step 的学习率与完整调度器状态 | `compare_runs.py` `compare_lr_scheduler_by_step` | `test_one_step_lr_differs_though_epoch_summary_same`、`test_scheduler_state_differs_with_same_lr`、`test_missing_state_is_not_skipped`、`test_step_log_holds_whole_scheduler_state` | 夹具 |
| 4.5 | 自定义发布器理由收窄；无意外 checkpoint 回调 | `train_entry.py` `check_built_trainer`；`entry_checkpoint.py` 文件头 | `test_extra_checkpoint_callback_stops`、`test_callback_monitor_none_saves_every_epoch` | 替身；**真实回调由 T2 判定** |
| 4.6 | 实际打开的 `h5_path` ↔ 产物身份、验收依据、SHA | `entry_samples.py` `check_read_binding`，实际哈希字节 | `test_read_binding_refusals`、`test_well_formed_sha_string_is_not_enough`、`test_opened_path_elsewhere_refused`、`test_new_layout_refused`、`test_entry_stops_on_read_binding` | 夹具 + 替身；**真实 `file_list.pkl` 由 T3 读** |
| 4.7 | 环境绑定的读取、登记与核对接口；缺口不补值 | `entry_env.py` `import_report`；模板 `runtime_unverified` | `test_records_path_version_sha_side_by_side`、`test_import_report_sha_problem_stops` | 夹具 |
| 4.8 | 启动器先约束，入口首行登记并比对 | `entry_launcher.py` `build`、`check_pth`、`apply_env`；`entry_env.py` `capture_startup`、`check_startup` | `test_launcher_absent_refused`、`test_variable_changed_after_launcher_refused`、`test_no_site_flag_refused`、`test_extra_interpreter_argument_refused`、`test_launcher_interpreter_refusals`、`test_launcher_pth_refusals`、`test_launcher_fifth_pth_refused`、`test_launcher_code_refused`、`test_launcher_refuses_conflicting_variable`、`test_launcher_sets_named_variable_and_leaves_the_rest`、`test_entry_alone_refuses_where_launcher_required`、`test_end_to_end_through_launcher_in_a_real_process`、`test_entry_first_statement_registers_before_any_import`、`test_environment_check_precedes_heavy_imports_in_main`、`test_launcher_and_env_import_standard_library_only` | 夹具 + 真实子进程；POSIX 替换进程与 `orig_argv` 另由 `wsl_launcher_check.py` 在 WSL 测；**`.pth` 真实执行由 T1 登记** |
| 4.9 | 路径、版本属性、SHA、运行时读数并列；缺失冲突如实报 | `entry_env.py` `import_report` | `test_missing_metadata_reported_not_filled`、`test_conflicting_version_reported`、`test_module_outside_purelib_reported`、`test_device_api_not_read_off_gpu` | 夹具 |
| 4.10 + 附言一 | `devices` 一元素列表；每设备 batch 1；累积 1；不缩放 | `entry_config.py` `check_flow` | `test_segment_spec_refusals`、`test_devices_integer_refused`、`test_devices_one_element_gpu_id_accepted_and_passed_as_list`、`test_missing_spec_values_refused`、`test_gpu_id_must_be_the_application_one` | 替身 + 绑定账本 |
| §2 | `precision` 只显式取值、登记、不符即停 | `train_entry.py` `check_built_trainer` | `test_precision_differing_from_application_stops`、`test_precision_resolution_recorded`、`test_precision_null_refused_no_inference` | 替身；**解析链由 T0、T2** |
| §2 | 三类字段；缺 S 拒绝；不替用户填值 | `entry_config.py` `stage_needed`、`resolve` | `test_every_s_field_missing_refused`、`test_every_field_classified`、`test_template_holds_no_filled_s_value`、`test_f_field_filled_in_test_phase_refused`、`test_formal_phase_refused`、`test_train_flow_refused_in_test_phase` | 夹具 |
| §2 | 阶段名与额度 | `entry_config.py` `FIELDS`、`entry_ledger.py` `check_stage` | `test_stage_fields_fixed`、`test_application_shared_cap`、`test_wrong_cap_refused`、`test_undeployed_ledger_refuses_the_run` | 绑定账本 |
| §5 | 不实现推断开门；运行记录提供登记字段 | `train_entry.py` `write_run_record` | `test_run_record_contents` | 替身 |
