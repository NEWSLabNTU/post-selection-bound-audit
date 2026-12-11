# 复审 119 之后的修复报告

状态：`LOCAL_ONLY / NOT_REVIEWED / NO_SERVER_ACTION / ALL_SWITCHES_FALSE`

作者 Claude Opus 5.5。复审 119 判 BLOCK，4 项阻塞，3 项非阻塞。本轮修复。没有连接服务器，没有打开 DB、地图、数组或标签，没有改真实 policy，也没有上传任何文件。

## 1. 阻塞项

| 项 | 修复 | 验证 |
|---|---|---|
| B1 gate 与 runner 记录目录不一致 | gate v7 只有一个 `RECORD_ROOT` 常量，与 runner 的 `PREP` 相同；删除 `--record-root` | 测试比较两者的生产路径和 attempt 目录名；真实 runner 写出记录后，真实 gate 拒绝 `close no`，接受 `close yes` |
| B2 上传总耗时可超窗口 | runner v2 共用 780 秒单调预算；每步超时取上限与剩余中较小者；剩余不足 30 秒不再连接 | 测试：每步都未超时但累计用完时，finalize 不发起；另有一项测试核对最坏情况不超过窗口 |
| B3 新批次缺 attempt 父目录 | worker v11 在门禁和磁盘检查之后创建批次目录，第二个父日志复用；符号链接拒绝 | 新测试从不存在 `runs/<batch>` 开始，用 builder 生成的真实 request 进入真实 `worker.run()`，只替换提取进程 |
| B4 先开闸后写 audit | gate v7 先写 audit 并 fsync，再改 policy；开始前查 audit 目录 | 测试：目录不存在、写 audit 失败、替换 policy 失败，这三种情况 policy 都不变；失败提交留下的 audit 不能用于 close；替换 policy 时 audit 已完整 |

## 2. 非阻塞项

| 项 | 处理 |
|---|---|
| N1 失败证据 | 门禁读样本出 `OSError` 等错误时，已有样本也进入失败输出。clock-measure 无论成败都保存 `ssh.stdout.bin`、`ssh.stderr.bin`、`ssh_outcome.json` |
| N2 candidate 标签 | builder 文档和设计 v10 第 4 节写明：这个标签不是门禁 |
| N3 真实回执 | 加了错 parent 的真实回执案例，并覆盖 V0 和 A。资源越限和子进程失败直接测 `validate_supervisor`，不走完整链路，因为 supervisor 会提前停止越限的进程。driver 变异基线的 1 项失败未修 |
| 复审包缺的材料 | 补了 supervisor 测试源码、`formal_data_supervisor_v3.py`、`formal_frozen_parents_v1.py`、脱敏 transport（只替换地址） |

此外，runner 主入口现在也捕获 `subprocess.SubprocessError`。传输层杀进程后再等超时会抛这个异常，之前会打印 traceback；summary 不受影响，因为它在 `finally` 里写。

## 3. 版本和不变的部分

- 改动：worker v11、builder v2、gate v7、runner v2、探针 v2。逐行差异见 `*.diff`。
- policy 条目改名为 `scaleout_light_actions_v2_20261031`。真实 policy 里还没有这个条目。
- driver v11、supervisor v7、回执 v3、时钟工具没改。`test_formal_scaleout_driver_v11.py` 和 `test_formal_scaleout_v11_real_reports.py` 只把 worker 模块名改成 v11。

## 4. 测试

| 环境 | 结果 |
|---|---|
| Windows Python 3.9：driver、真实报告、时钟工具、gate、runner、批次工具 | 113 项，7 项跳过（只能在 Linux 运行），其余通过 |
| WSL Python 3.9：supervisor、worker、真实链路、真实回执、gate、runner、上传脚本、探针、批次工具 | 133 项通过 |

输出见 `TEST_OUTPUT.txt`。发送前的全盘检查见 `FULL_CHECK_REPORT.md`。

## 5. 变异检查

66 个，每个都在完整工具副本上运行，只统计比基线新增的失败。结果在 `MUTATION_RESULTS.json`。

- 最后一轮 65 个抓到，1 个没抓到：`receipt_no_parent_entry`，错 parent 的案例先被目录检查拦住了。补了一个目录正确、只有 `parent_log` 错的案例后，只重跑这 1 个，抓到了，见 `MUTATION_RERUN_AFTER_NEW_TEST.json`。
- 更早一轮有 2 个 worker 变异没抓到，因为 worker 组当时不跑批次工具的测试。现在这一组已加入 worker 组，这 2 个都抓到了。
- 基线：6 组退出码 0。driver 组有 1 项失败：`test_real_first_d0_request_matches_the_real_stat_and_map_reports`，它在临时目录里因目录联接（junction）通不过 realpath 检查；在正常目录下通过（见 `TEST_OUTPUT.txt`）。这一项相关的变异可能被掩盖。

## 6. 未覆盖

- 没有在服务器上运行。真实 `ssh.exe`、sshd、远端 shell 和握手的组合未验证，这正是握手探针要做的。
- scp 被杀后远端 scp 退出的时间未实测。
- 真实提取器和真实数据没有走过这条链。
- 批次控制文件上传和批次执行的 gate、请求都还没写。
- 另一主线 launch 工具的判定规则没有核对。SSH 登录 shell 的启动文件没有核对。
- 首个 D0 导入放到 finalizer 之前。

## 7. 此前动作的一手记录

复审 119 说这些 PASS 没有足够的一手材料支持。这次把本机保存的原始记录全部放入复审包：验收报告、批准记录、gate audit、每步命令（地址已替换）、步骤回执、原始 stdout 和 stderr、runner summary。回传 stdout 里有地图报告正文。

本机没有的两样：服务器上的原生 supervisor 回执（传输输出里有它的摘要值和概要），以及每次动作前后的完整 policy 文件（audit 里有 SHA 值）。没有为补审做新的服务器读取。
