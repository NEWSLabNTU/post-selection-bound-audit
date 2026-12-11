# CL v0.92 fix2 夹具结果（均在本地；ssh 全部注入，未连接服务器）

| 运行 | 解释器 | 结果 | 原始输出（`fixture_evidence_fix2\`） |
|---|---|---|---|
| 全部 76 项 | WSL Ubuntu-22.04，Python 3.10.12，uid 1000（非 root），strace 5.16 | 76 通过，0 跳过 | `wsl_py310.txt` |
| 18 项 runner / 静态 | Windows，Python 3.9.13 | 18 通过，58 跳过（需要 POSIX） | `windows_py39.txt` |
| 变异检查（两片并行） | WSL | 72/72 被捕获，0 幸存，一轮通过 | `mutation_part0.txt`、`mutation_part1.txt` |

分类：RemoteTests 49，ReadCappedTests 9，RunnerTests 13，StaticTests 5。fix1 的 73 项全部保留，断言未改，全部重跑通过；新增 3 项。

## 新增夹具（「外部目标 stat / open 均未发生」）

fixture：两个 `.egg-info` 链接指向 purelib 外部，一个指向目录，一个指向文件。

| 测试 | 层面 | 断言 |
|---|---|---|
| test_egg_info_link_external_target_sees_no_stat_or_open_in_system_calls | **系统调用（strace `trace=%file`）** | 整个 trace 没有任何一行含外部路径；每个链接路径恰好出现一次，且是 `AT_SYMLINK_NOFOLLOW`。trace 须超过 50 行，防止空 trace 蒙混 |
| test_egg_info_link_is_unchecked_without_a_python_level_look_at_the_target | Python 调用记录 | 包住 `os.stat`、`os.lstat`、`os.open`、`os.readlink`、`os.scandir`、`os.listdir`、`builtins.open`，涉及链接或外部路径的调用只有对链接本身的 `lstat`；包行 `unchecked`、`egg_info_is_symlink` |
| test_egg_info_link_inside_purelib_is_also_unchecked | 完整 stdin | 指向 purelib 内部的链接同样 `unchecked`，内容不读 |

普通文件 / 目录形式的 `.egg-info` 由既有的 test_egg_info_layouts_are_read 回归。

strace 的拦截范围是 `%file` 类系统调用（带路径参数）。Windows 上这几项随 RemoteTests 跳过；若 strace 不存在，strace 那一项也会跳过（本次存在并已运行）。

## 新增变异（全部被捕获）

| 变异 | 捕获它的测试 |
|---|---|
| 判断前又调用 `os.path.isdir(full)`（即 fix1 的问题） | strace 与 Python 记录两项 |
| 用 `os.stat` 代替 `os.lstat` | strace 项、内部链接项等 |
| 链接不直接拒绝，继续走路径检查 | strace 项、内部链接项等 |
| 拒绝时顺手探测目标（`os.path.exists`） | strace 与 Python 记录两项 |
| 目录形式不读 `PKG-INFO` | test_egg_info_layouts_are_read |

## 已知未覆盖

- `check_file` 对其他链接路径的外部 `lstat` 是实测确认的残留，**未修、无断言**，只留观测：`residual_link_probe_observation.txt`（复现脚本 `residual_probe.py`）。详见 `P1_FIX2_FINDINGS.md` §3。
- `list_root` 的 `O_NOFOLLOW` 只在组件检查与打开之间发生竞争时才起作用，夹具没有构造。
- `read_capped` 检不出同尺寸的内容变化。
- 没有覆盖真实 `unitraj_cu128` 的元数据、真实 torch、Lightning 或服务器路径。

运行方式：

```bash
wsl.exe -d Ubuntu-22.04 -- bash /mnt/d/Codex/2026-10-23/task-5/cl92_server_env_read/tests_fix2/run_wsl_fixtures.sh test_server_env_read.py
```
