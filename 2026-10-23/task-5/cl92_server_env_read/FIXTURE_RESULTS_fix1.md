# CL v0.92 fix1 夹具结果（均在本地；ssh 全部注入，未连接服务器）

| 运行 | 解释器 | 结果 | 原始输出（`fixture_evidence_fix1\`） |
|---|---|---|---|
| 全部 73 项 | WSL Ubuntu-22.04，Python 3.10.12，uid 1000（非 root） | 73 通过，0 跳过 | `wsl_py310.txt` |
| 18 项 runner / 静态 | Windows，Python 3.9.13 | 18 通过，55 跳过（需要 POSIX） | `windows_py39.txt` |
| 变异检查（两片并行） | WSL | 68/68 被捕获，0 幸存 | `mutation_part0.txt`、`mutation_part1.txt` |

分类：RemoteTests 46，ReadCappedTests 9，RunnerTests 13，StaticTests 5。原版 46 项全部保留，其中 `test_undecodable_metadata_is_denied_not_absent` 和 `test_stdin_file_differing_from_rebuilt_payload_is_refused` 按新实现调整了断言。

**覆盖边界：** 远端脚本跑在 venv 式布局和替身包上，WSL 的 Python 是 3.10.12（服务器记录为 3.10.22）。没有覆盖真实 `unitraj_cu128` 的元数据、真实 torch、Lightning 或服务器路径。

## 附言要求的夹具

| 要求 | 测试 |
|---|---|
| 查找器不被调用 | test_no_metadata_finder_is_called（脚本前注入）、test_finder_on_startup_path_cannot_supply_a_package（经 `.pth` 注入）；静态检查 stdin 不含 `importlib`、`distributions`、`meta_path` |
| 元数据不被执行 | test_metadata_content_is_not_run |
| 元数据链接 | test_metadata_link_inside_ok_and_escape_refused、test_metadata_directory_link_escape_refused |
| 元数据超限 | test_metadata_at_and_over_its_cap（恰 1 MiB 与多 1 字节） |
| 元数据无权限 | test_unreadable_metadata_is_denied_not_absent、test_metadata_denied_and_missing_are_not_absent |
| 不支持的布局记未知、不追 | test_unsupported_layouts_are_unknown_and_not_followed |
| 多个候选列出、不选第一份 | test_multiple_candidates_listed_none_chosen、test_candidates_over_their_cap_are_truncated |
| 读取恰到上限 | test_exactly_at_cap_is_complete（请求字节总数恰为上限） |
| 超限硬上限、无部分 SHA | test_one_past_cap_has_no_sha_and_no_extra_read、test_real_16_mib_cap_is_hard、test_unbuffered_so_the_system_call_stays_within_the_cap、test_incomplete_read_is_truncated_in_the_rows |
| 途中增长 | test_growth_during_read_is_incomplete、test_growth_past_cap_during_read_is_incomplete；另有 test_shrink_during_read_is_incomplete |

## 其他新增

| 项 | 测试 |
|---|---|
| 启动文件上限与限定 | test_startup_files_stop_at_64、test_startup_scan_takes_named_files_only_with_4_kib_head、test_startup_file_link_escape_refused |
| 元数据解析 | test_egg_info_layouts_are_read、test_name_matching_is_exact_and_normalized、test_duplicate_headers_are_not_resolved、test_empty_file_is_complete |
| runner 绑定 | test_stdin_sha_not_bound_in_runner_is_refused、test_runner_binds_both_stdin_shas |

增长、缩小和请求字节数这几项，是把 `read_capped` 从脚本 AST 取出后，配记录读取请求的替身运行的，不是经完整 stdin 跑的。其余 Remote 项都经完整 stdin 运行。

## 变异检查的过程

输出文件只保留最后一轮，前几轮被覆盖。

| 轮次 | 结果 | 处理 |
|---|---|---|
| 第一轮 | 中止：2 项变异的目标文本已随重写移动 | 修正变异表；另加 1 项“超 5,000 项仍读启动文件” |
| 第二轮（69 项） | 4 项幸存 | 见下表 |
| 第三轮（68 项） | 68/68 | — |

| 第二轮幸存项 | 原因 | 处理 |
|---|---|---|
| 重复头部被接受 | 无夹具 | 补 test_duplicate_headers_are_not_resolved |
| 部分读取在行上标 ok | 真实文件难以在流程中段变化 | 补 test_incomplete_read_is_truncated_in_the_rows |
| stdin 文件不符仍放行 | 新增的 SHA 绑定把原夹具遮住了 | 该夹具改为同时设好绑定值，只让文件比对起作用 |
| 循环条件改回 `total <= cap` | **等价变异**：到上限时请求 0 字节，不会多读，行为不变。旧 bug 的实质由“read past the remaining bytes”代表，该项被捕获 | 从变异表删除 |

已知未覆盖：`list_root` 的 `O_NOFOLLOW` 只在组件检查与打开之间发生竞争时才起作用，夹具没有构造；`read_capped` 看不出大小不变的内容改动。

运行方式：

```bash
wsl.exe -d Ubuntu-22.04 -- bash /mnt/d/Codex/2026-10-23/task-5/cl92_server_env_read/tests_fix1/run_wsl_fixtures.sh test_server_env_read.py
```
