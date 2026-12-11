# CL v0.92 夹具结果（均在本地；ssh 全部注入，未连接服务器）

| 运行 | 解释器 | 结果 | 原始输出 |
|---|---|---|---|
| 全部 46 项 | WSL Ubuntu-22.04，Python 3.10.12，uid 1000（非 root） | 46 通过，0 跳过 | `fixture_evidence\wsl_py310.txt` |
| 16 项 runner / 静态 | Windows，Python 3.9.13 | 16 通过，30 跳过（RemoteTests 需要 POSIX） | `fixture_evidence\windows_py39.txt` |
| 变异检查 | WSL | 44/44 被捕获，0 幸存 | `tests\mutation_output.txt` |

分类：RemoteTests 30，RunnerTests 11，StaticTests 5。

**覆盖边界：** 远端脚本跑在 venv 式布局和替身包上，WSL 的 Python 是 3.10.12（服务器记录为 3.10.22）。没有覆盖真实 torch、真实 CUDA 版 `version.py`、真实 Lightning，也没有覆盖服务器路径。夹具通过不证明服务器上会读到什么。

## CL89 的 9 项

| CL89 测试 | 本次 | 变化 |
|---|---|---|
| test_remote_metadata_never_imports_torch | 通过 | 断言加 `status` |
| test_remote_import_variant_no_cuda_calls | 通过 | **用替身，不 import 真实 torch** |
| test_remote_lists_names_sizes_only | 通过 | — |
| test_remote_refuses_unlisted_root | 通过 | — |
| test_real_plan_has_no_dev_root | 通过 | 移到 RunnerTests |
| test_runner_requires_approval_and_confirmation | 通过 | 顺序开关另设专项 |
| test_runner_one_shot | 通过 | — |
| test_stdin_files_match_plan_and_are_lf | 通过 | — |
| test_runner_source_defaults_are_the_real_ssh_only_when_not_injected | 通过 | 去掉一条无意义断言；证据目录检查改指 `cl92_server_env_read\evidence` |

## 提示 §2.4 新增项的对应

| 要求 | 测试 |
|---|---|
| 根为符号链接拒绝 | test_root_symlink_is_not_entered、test_root_under_linked_parent_is_not_entered |
| `site_files` 含 `..` 拒绝 | test_bad_site_and_source_paths_read_nothing |
| 超 16 MiB 标 truncated | test_over_16_mib_is_truncated_and_not_hashed（含恰好 16 MiB 的边界） |
| ENOENT 与 EACCES 分别落入 absent / denied | test_enoent_and_eacces_are_different、test_root_absent_and_denied_are_different |
| 目录条目超限标 truncated 且不再哈希 | test_directory_over_entry_cap_is_truncated、test_directory_at_entry_cap_is_complete、test_purelib_over_entry_cap_stops_hashing_and_absence |
| 变体 A 误导入退出码 4 | test_heavy_module_exits_4（8 个名字逐一）、test_pth_import_line_is_caught_and_attributed_to_startup |
| 启动行不符退出码 2 | test_runner_requires_approval_and_confirmation、test_approval_lines_do_not_stand_in_for_each_other、test_old_flag_and_old_line_are_gone |
| 顺序开关缺省拒绝 | test_order_gate_refused_by_default |

## 附言与继承规则的对应

| 规则 | 测试 |
|---|---|
| purelib 不得自我授权 | test_linked_purelib_does_not_authorize_itself、test_purelib_with_link_component_is_refused_even_when_it_matches |
| 精确文件落在已验证目录内 | test_site_file_link_inside_base_ok_and_escape_refused、test_source_root_link_refused_and_source_escape_refused |
| 读取失败不折成不存在 | test_unreadable_purelib_is_not_package_absence、test_unreadable_metadata_is_denied_not_absent、test_undecodable_metadata_is_denied_not_absent |
| `absent` 的范围与 `.pth` 证据 | test_package_outside_purelib_is_not_reported_ok |
| 标准库不间接导入名单模块 | test_stdlib_calls_import_no_heavy_module |
| 每行 status 合法 | test_every_row_has_a_known_status、test_emit_refuses_a_status_outside_the_set |
| 新读取项；失败不致命；有界文本 | test_new_read_items_present、test_nvidia_smi_failure_is_recorded_not_fatal、test_torch_version_text_is_bounded |
| 不丢证据 | test_raw_byte_file_name_does_not_lose_the_run、test_timeout_keeps_evidence_and_stops、test_exit_0_without_done_row_is_a_failure |
| 不写文件 / 只读模式 / 固定命令 | test_read_writes_nothing_in_fixture、test_only_read_modes_and_fixed_commands、test_forbidden_words_absent_from_both_stdin_files |
| 重模块名单与绑定值 | test_heavy_list_is_not_narrowed、test_real_plan_values_are_the_bound_ones |
| stdin 与重建内容不符即拒 | test_stdin_file_differing_from_rebuilt_payload_is_refused |

## 变异检查的过程

第一轮 43 项中 3 项幸存，已补夹具后重跑，第二轮 44/44。第一轮输出未保留。

| 第一轮幸存项 | 原因 | 处理 |
|---|---|---|
| 不可读元数据记为 absent | 变异打在异常分支上，而不可读的 METADATA 实际走 `version` 为 `None` 的分支。**我原来的注释写错了** | 修注释（因此 stdin SHA 变更）；两条分支各设变异，补 test_undecodable_metadata_is_denied_not_absent |
| `emit` 不校验 status | 没有任何行触发它 | 补 test_emit_refuses_a_status_outside_the_set |
| stdin 文件不符仍放行 | 无夹具 | 补 test_stdin_file_differing_from_rebuilt_payload_is_refused |

已知未覆盖：`list_root` 的 `O_NOFOLLOW` 只在组件检查与打开之间发生竞争时才起作用，夹具没有构造这种竞争，也未设变异。

运行方式：

```bash
wsl.exe -d Ubuntu-22.04 -- bash /mnt/d/Codex/2026-10-23/task-5/cl92_server_env_read/tests/run_wsl_fixtures.sh test_server_env_read.py
```
