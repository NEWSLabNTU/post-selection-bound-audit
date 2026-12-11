# 本地测试 ↔ 服务器测试计划（CL v0.94）

服务器步骤指 `SERVER_TEST_PLAN_CL94_v2.md`。本地通过只说明入口逻辑在替身与夹具上自洽，**不替代任何服务器步骤**，服务器步骤也都未批准、未运行。

| 服务器步 | 服务器要回答的问题 | 本地对应测试 | 本地不能回答的 |
|---|---|---|---|
| D0 账本部署 | 新阶段进入运行中的账本，既有阶段不变 | `test_load_refuses_the_new_stage`、`test_existing_database_refuses_a_changed_config`、`test_undeployed_ledger_refuses_the_run`、`test_wrong_cap_refused` | 服务器实际加载文件；真实数据库迁移；停服影响 |
| T0 只读证据 | 12 份源码、解析链、配置、`.pth` 的 SHA | 无本地对应（读取工具沿用 CL92 边界，本任务未改、未运行） | 全部 |
| T1 启动器与导入登记 | 正常 site 下实际导入了什么 | `test_t1_stop_after_imports_writes_and_reserves_nothing`、`test_end_to_end_through_launcher_in_a_real_process`、`test_launcher_absent_refused`、`test_variable_changed_after_launcher_refused`、`test_import_report_sha_problem_stops`、`test_conflicting_version_reported` | 四个 `.pth` 的真实副作用；真实模块路径；cuDNN 读数 |
| T2 冒烟 + Trainer 回调 | 绑定版本接受全部参数；无绕过的保存路径；`precision` 解析 | `test_t2_stop_after_trainer_reads_no_data_and_never_fits`、`test_extra_checkpoint_callback_stops`、`test_precision_differing_from_application_stops`、`test_trainer_kwargs_sanity_zero` | 真实 Lightning 2.6.6 全部行为；`enable_checkpointing=True` 的实际效果 |
| T3 读取核对 | 实际 `h5_path` 与冻结记录一致 | `test_t3_stop_after_data_checks_reads_and_never_fits`、`test_read_binding_refusals`、`test_well_formed_sha_string_is_not_enough`、`test_new_layout_refused`、`test_membership_missing`、`test_shuffle_trace_real_base_dataset_line_528` | 真实 `file_list.pkl` 内容；真实 h5py |
| T4 短段双跑 | 同一绑定环境下逐位复现 | `test_two_independent_standin_runs_match`、`test_segment_spec_refusals`、`test_devices_integer_refused`、`test_compare_identical_runs_pass`、`test_compare_last_ulp_loss_differs` | GPU 确定性；真实模型；实测 checkpoint 大小 |
| T5 续跑 | 恢复后逐步相同；错误输入被拒 | `test_full_flow_on_real_ledger_semantics`、`test_resume_new_root_cross_root_chain`、`test_resume_matches_uninterrupted_on_standin`、`test_resume_sha_mismatch_refused`、`test_resume_refused_on_different_config`、`test_chain_of_three_roots`、`test_revoked_parent_refuses_resume` | 真实 Lightning 恢复；CUDA RNG；多 worker |
| T6 里程碑 | 每步学习率与调度器状态相同 | `test_one_step_lr_differs_though_epoch_summary_same`、`test_scheduler_state_differs_with_same_lr`、`test_resume_scheduler_misalignment_stops`、`test_step_log_holds_whole_scheduler_state` | **全部实质问题。** 替身恢复时补调度器步是替身自己的选择，不是证据 |
| §4 预算组织 | 各运行预占合计受共同上限约束 | `test_application_shared_cap`、`test_application_exactly_at_cap_passes`、`test_earlier_billing_counts`、`test_config_differing_from_application_row_refused`、`test_failed_run_is_held_and_billing_stays` | 真实目录占用；真实 `close_held` 退出证明 |

## 测试文件

| 文件 | 范围 | 新增或修改 |
|---|---|---|
| `test_budget_writes.py` | 4.1 写入路径与完成行 | 新增 |
| `test_cross_root.py` | 4.2、4.3 | 新增 |
| `test_launcher_spec.py` | 4.4–4.10、§2、本地走一遍 T1–T5 的形状 | 新增 |
| `test_ledger_contract.py` | P1，绑定账本语义；无 numpy，可在 WSL 跑 | 新增 |
| `wsl_launcher_check.py` | POSIX 替换进程、`orig_argv` | 新增，只在 WSL |
| `test_flow_standin.py`、`test_lineage.py`、`test_samples_config_budget.py`、`test_static_checks.py`、`test_spec_refs.py` | CL89 回归，按新布局改 | 修改 |
| `test_compare.py` | 未改 | 复制 |
| `test_landlock_candidate.py`、`test_server_env_read.py`、`wsl_landlock_sentinel.py` | 只改路径；被测对象未修订 | 修改路径 |

## rev1 增补

| 服务器步 | 本地对应测试 | 本地不能回答的 |
|---|---|---|
| D0 迁移（L2） | `test_held_migrates_field_by_field_and_diff_has_two_changes`、`test_reopen_new_config_held_billed_under_original_stage`、`test_failure_inside_the_transaction_leaves_no_half_state` | 真实数据库、真实旧 HELD、停服确认 |
| T1 停止 | `test_each_kind_stops_with_nonzero_exit`、`test_all_empty_exit_zero` | 真实环境下这三项是否为空 |
| 失败结算 | `test_real_process_real_scan_over_unix_socket`、`test_live_process_refused_and_state_kept` | 服务器账号下的 `/proc` 可见性 |

| 环境停止（T1–T6 全部真实运行） | `test_env_stop_in_every_real_runtime_flow`、`test_train_flow_stops_too_when_a_real_phase_reaches_it` | 真实环境下有没有环境问题；T1 结果不预定，见 `REPORT_rev2.md` §1 |
| 身份绑定（T2 起） | `test_identity_read_before_reserve`、`test_binding_record_failure_leaves_reservation_open`、`test_other_namespace_is_unknown` | 服务器 `/proc` 可见性 |

新增文件：`test_ledger_migration.py`、`test_settle_held.py`（都不依赖 numpy，可在 WSL 跑）。

## rev2 增补

| 服务器步 | 本地对应测试 | 本地不能回答的 |
|---|---|---|
| T1 空表 | `test_empty_table_stops_every_issue`、`test_real_process_stops_then_passes_only_on_exact_entries` | 真实读数；任何条目是否该批 |

新增文件：`test_env_approvals.py`、`wsl_env_issue_check.py`（后者只在 WSL）。
