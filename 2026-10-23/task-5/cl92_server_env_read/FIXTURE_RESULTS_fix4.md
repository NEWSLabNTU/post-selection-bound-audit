# CL v0.92 fix4 夹具结果（均在本地；ssh 全部注入，未连接服务器）

| 运行 | 解释器 | 结果 | 原始输出（`fixture_evidence_fix4\`） |
|---|---|---|---|
| 全部 87 项 | WSL Ubuntu-22.04，Python 3.10.12，uid 1000（非 root），strace 5.16 | 87 通过，0 跳过 | `wsl_py310.txt` |
| 19 项 runner / 静态 | Windows，Python 3.9.13 | 19 通过，68 跳过（需要 POSIX） | `windows_py39.txt` |
| 变异检查（三片并行） | WSL | 85/85 被捕获，0 幸存 | `mutation_part0.txt`、`mutation_part1.txt`、`mutation_part2.txt` |

分类：RemoteTests 52，ReadCappedTests 9，CheckFileTests 7，RunnerTests 13，StaticTests 6。

## 夹具改动

**布局：** 从 venv 式改为 conda 式（复制真实二进制，靠 `lib/pythonX.Y/os.py` 地标定位，无 `pyvenv.cfg`）。venv 式在 `-S` 下 prefix 会变成基础安装，不能代表目标环境。标准库镜像排除了 Ubuntu 自带的 `sitecustomize.py`，否则它会抢先于 fixture 的同名文件被导入。解释器参数一律取自 runner 的 `REMOTE`，所以删除 `-S` 会传导到每一项。

**这个布局仍是本地近似：** Ubuntu 的 Python 打过补丁，purelib 显示为 `local/lib/python3.10/dist-packages`，真实 conda 预期不同。不替代真实 conda 环境的观测。

**新增：**

| 测试 | 断言 |
|---|---|
| test_plain_startup_files_are_not_run_at_startup_and_read_as_text_in_the_script | 哨兵未运行；启动阶段无调用对象在 purelib 下；脚本阶段 `ok`、SHA 相符、恰一次 `O_NOFOLLOW` 打开 |
| test_linked_startup_files_are_never_opened_in_either_phase | 哨兵未运行；两阶段都以调用对象判定，链接只有 `readlink` 和不跟随的 stat，无打开；外部路径不作为任何调用的对象；每个链接都确实被走到 |
| test_sentinels_really_run_without_s | 控制组：不加 `-S` 时 `.pth` 和 `sitecustomize` 的哨兵确实运行 |
| test_only_the_runner_changed_from_fix3 | `remote_env_read.py`、`READ_PLAN.json`、两个 stdin 与 `tool_fix3` 字节相同，A stdin 是 b3c2912b… |

**因 `-S` 调整的既有项（行为收窄）：**

| 测试 | 变化 |
|---|---|
| test_pth_import_line_is_caught_and_attributed_to_startup → test_pth_import_line_is_read_as_text_and_not_run | 原来是 `.pth` 导入 torch 替身触发退出码 4；现在该行只作文本读取，退出码 0。退出码 4 仍由 test_heavy_module_exits_4 覆盖，它另外断言 `heavy_modules_at_script_start` |
| test_new_read_items_present | `no_site` 从 0 改为 1 |
| test_package_outside_purelib_is_not_reported_ok | `.pth` 不再把路径加入 `sys_path` |
| test_stdlib_calls_import_no_heavy_module | `-S` 下 purelib 不在 `sys.path` 上，改为手动加入替身路径，否则这项会变成空测试 |
| test_real_plan_values_are_the_bound_ones、test_runner_one_shot | 远端命令改为 `-B -I -S -` |

**因不处理变体 B 而撤下：** test_remote_import_variant_no_cuda_calls 只留静态检查；test_every_row_has_a_known_status 只跑 A。**变体 B 在 fix4 下没有任何动态测试。**

## 证据文件

| 文件 | 内容 |
|---|---|
| `raw_trace_with_S.txt` | 整进程原始 strace（未筛选），`-B -I -S -`，1,865 行，第 290 行起为脚本阶段 |
| `raw_trace_without_S_control.txt` | 同上，`-B -I -`，1,980 行，第 473 行起为脚本阶段 |
| `s_flag_comparison.txt` | 分阶段摘要、哨兵结果、加 `-S` 前后的 `sys.path` 与 purelib、venv 式对照 |
| `s_flag_probe.py` | 复现脚本 |

trace 中的路径属于已删除的 WSL 临时目录。

## 变异检查的过程

输出文件只保留最后一轮。

| 轮次 | 结果 | 处理 |
|---|---|---|
| 第一轮（85 项） | 1 项幸存：“启动时重模块字段被清空” | 这是把 `.pth` 导入项改成“不运行”后失去断言造成的；已在 test_heavy_module_exits_4 补上 |
| 第二轮（85 项） | 85/85 | — |

新增变异：从 `REMOTE` 删除 `-S`（附言要求，被捕获）；从 `REMOTE` 删除 `-I`。

## 已知未覆盖

- 启动阶段只断言了 purelib 与外部路径；标准库等其他启动调用在原始 trace 中，但没有逐条审查，不宣称已审完。
- 变体 B 在 `-S` 下是否可用。
- 检查与打开之间的竞争窗口。
- `read_capped` 检不出同尺寸的内容变化。
- 真实 `unitraj_cu128` 的元数据、真实 torch、Lightning 或服务器路径。

运行方式：

```bash
wsl.exe -d Ubuntu-22.04 -- bash /mnt/d/Codex/2026-10-23/task-5/cl92_server_env_read/tests_fix4/run_wsl_fixtures.sh test_server_env_read.py
```
