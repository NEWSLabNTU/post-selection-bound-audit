# CL v0.92 fix3 夹具结果（均在本地；ssh 全部注入，未连接服务器）

| 运行 | 解释器 | 结果 | 原始输出（`fixture_evidence_fix3\`） |
|---|---|---|---|
| 全部 83 项 | WSL Ubuntu-22.04，Python 3.10.12，uid 1000（非 root），strace 5.16 | 83 通过，0 跳过 | `wsl_py310.txt` |
| 18 项 runner / 静态 | Windows，Python 3.9.13 | 18 通过，65 跳过（需要 POSIX） | `windows_py39.txt` |
| 变异检查（三片并行） | WSL | 83/83 被捕获，0 幸存，一轮通过 | `mutation_part0.txt`、`mutation_part1.txt`、`mutation_part2.txt` |

分类：RemoteTests 49，ReadCappedTests 9，CheckFileTests 7（新增类），RunnerTests 13，StaticTests 5。

fix2 的 76 项中：3 项内部链接相关断言改为拒绝（登记为行为收窄，见 `P1_FIX3_FINDINGS.md` §3）；若干项的 `refused` 值改为 `symlink_refused`；2 项只针对 `.egg-info` 的检查被下面覆盖全部路径的 2 项取代。

## 覆盖范围（一次覆盖完整调用范围）

`all_links` 这个 fixture 同时放了以下链接，由下面两项一起断言：

| 附言要求 | fixture 中的链接 |
|---|---|
| 原五类 | `*.dist-info` 目录、`*.dist-info/METADATA`、`*.pth`、`site_file`、`source_file` |
| `.egg-info/PKG-INFO` | `pkginfo-1.0.egg-info/PKG-INFO`；另有 `.egg-info` 本身指向目录和指向文件 |
| 最终组件与中间目录 | `final_link.py`；`dir_link/mod.py`、`source_dir/mod.py` |
| 内部链接 | `inner_link.py`、`inner_dir/real.py`、`rel_inner.py` |
| 相对目标 | `rel_link.py`（外部）、`rel_inner.py`（内部）、`chain1.py`、`loop1.py` |
| 链与循环 | `chain1.py → chain2.py → 外部`；`loop1.py ↔ loop2.py` |

| 测试 | 层面 | 判据 |
|---|---|---|
| test_no_system_call_queries_a_link_target | **系统调用（strace `trace=%file`）** | 见下 |
| test_every_link_route_is_refused_with_only_the_link_itself_touched | Python 调用记录 | 涉及上述路径的调用只有对链接自身的 `lstat` / `readlink`，外部目标、内部目标、`chain2.py`、`loop2.py` 零调用 |

strace 判据按附言修正：**取每个调用的第一个路径参数作为查询对象**，`readlink` 返回的目标文本不算。对象不得是外部目标、内部目标、`chain2.py`、`loop2.py` 或其下路径，也不得位于任何链接之下；对象是链接本身时只能是 `readlink` 或不跟随的 stat。另要求每个链接都确实被走到（否则该测试什么也没证明），且调用数超过 50。

**范围限定：** 脚本第一行先 `stat` 一个标记路径，只断言标记之后的调用。标记之前是解释器自身的启动，它确实会跟随 `.pth` 链接（`startup_pth_link_observation.txt`，复现脚本 `startup_pth_probe.py`），这部分**只有观测，没有断言，也未修**，见 `P1_FIX3_FINDINGS.md` §4。

## `check_file` 单元（CheckFileTests，每个文件系统调用都被记录）

| 测试 | 断言 |
|---|---|
| test_walk_goes_down_from_base_one_lstat_per_level | 调用序列恰为从 base 向下逐级 `lstat` |
| test_dotdot_is_refused_before_any_file_system_call | 含 `..` 的路径（包括规范化后仍在 base 内的）被拒，**零次文件系统调用** |
| test_base_is_matched_by_whole_components | `base-other/f.py`、base 本身、上级、`/etc/passwd` 被拒，零次调用 |
| test_intermediate_link_stops_the_walk | 调用序列止于该链接的 `lstat` 和 `readlink`，其下不再查询 |
| test_final_link_kinds_are_all_refused_alike | 内部、外部、相对、链式、悬空、自指一律拒绝，都只有两次调用 |
| test_absent_denied_and_kinds_keep_their_status | `absent`、`denied`、`component_not_directory`、`not_a_regular_file` 语义保留 |
| test_size_is_checked_only_after_the_walk | 超限标 `truncated` |

## 新增变异（全部被捕获）

realpath 放回 `check_file`；对 full 提前 `lstat`；对 full 提前 `islink`；跳过中间组件；遇链接不停；用 `os.stat` 代替 `os.lstat`；拒绝时探测目标；不记录目标文本；去掉 `..` 检查；base 判断改回字符串前缀；去掉 base 判断；中间非目录放行；最终非普通文件放行；去掉大小检查。

附言点名的三类（重新加入 realpath、提前对 full 检查、跳过中间组件检查）都被捕获，捕获它们的测试在 `mutation_part*.txt` 中逐条列出。

## 已知未覆盖

- 解释器启动阶段对 `.pth` 链接的跟随：只观测，未修。
- 检查与打开之间的竞争窗口：夹具没有构造，**本结果不保证已消除**。
- `read_capped` 检不出同尺寸的内容变化。
- 没有覆盖真实 `unitraj_cu128` 的元数据、真实 torch、Lightning 或服务器路径。

运行方式：

```bash
wsl.exe -d Ubuntu-22.04 -- bash /mnt/d/Codex/2026-10-23/task-5/cl92_server_env_read/tests_fix3/run_wsl_fixtures.sh test_server_env_read.py
```
