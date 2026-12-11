# 复审 120 之后的修复报告

状态：`LOCAL_ONLY / NOT_REVIEWED / NO_SERVER_ACTION / ALL_SWITCHES_FALSE`

作者 Claude Opus 5.5。复审 120 判 BLOCK，2 项阻塞，3 项非阻塞。没有连接服务器，没有打开 DB、地图、数组或标签，没有改真实 policy，也没有上传任何文件。

## 1. 阻塞项

**B1 上传时间上界：已改实现。** runner v3 去掉 scp 和累计预算，改成一条 SSH 送一个脚本。本机 120 秒硬上限，stdin 在独立线程写入，所以连接卡住也不会拖过上限；远端 `timeout -k 5 60`。从确认算起最坏 435 秒，已计入确认到启动的 240 秒和远端最晚启动。测试用真实子进程覆盖：连接卡住时写入被阻塞、脚本没送完连接就断、会话建立慢但在上限内；上传脚本在 WSL 里用真实 bash 覆盖：改动内容、中途截断、第二次运行。真实 GNU `timeout` 也测了。

**B2 隔离前提：已按用户提供的材料写出依据。** 见 `ISOLATION_BASIS_V2.md`、材料 A（另一主线会话的回复）和材料 B（账号启动文件的相关行）。材料 A 改变了规则：扫描时同账号进程读不到信息就会拒绝，所以对方工具运行全程不能有任何 SSH。未核实的部分在依据第 7 节。

## 2. 全盘检查新发现的缺陷：supervisor v7 的采样竞态

复审 120 没有发现这个问题。是真实回执链路的测试偶发失败（WSL 退出码 4）暴露的。

- **现象：** 90 次失败 1 次；6 路并行加压时 540 次失败 3 次。
- **原因：** 短命子进程在释放内存之后（`vsize=0`、状态 R）、变成僵尸之前被第一次扫到，`/proc/PID/io` 返回 EACCES。v7 只放过状态 Z，于是判为监控失败并杀掉提取。另一种是处理这个异常时进程已消失，`/proc/PID/stat` 抛 `FileNotFoundError`。
- **影响：** 真实提取里，可能让一个正常的父日志失败并停批。真实提取器的短命子进程有多少没有查过，所以真实发生率不知道。
- **修复：** supervisor v8，见设计 v11 第 2 节。还持有内存却被拒绝，仍然判失败。
- **验证：** 确定性测试用抓到的真实 `/proc` 行；相同负载下重跑 900 次，0 次失败（`SUPERVISOR_V8_STRESS.txt`）。这只说明没有再观察到，不是证明竞态不存在。

## 3. 非阻塞项

| 项 | 处理 |
|---|---|
| N1 预算测试的替身 | 预算逻辑已删除，这个测试不再存在 |
| N2 命令级记录 | 三个动作都保存 `command.json`、`outcome.json`、stdout、stderr；证据写完之后才写 SUMMARY，有测试 |
| N3 变异基线 | 变异镜像里 roles 改为真实副本，7 组基线全部退出码 0、无失败。生产代码的 `realpath` 检查未动 |

## 4. 版本

- 新：`scaleout_light_runner_v3.py`、`proc_io_supervisor_v8.py`、`tool_upload_v3.sh`、`tool_upload_manifest_v3.json`、设计 v11、执行请求 v3、`ISOLATION_BASIS_V1.md`。
- 未改：driver v11、worker v11、批次工具 v2、gate v7、回执 v3、探针 v2。
- 测试：`test_scaleout_light_actions_v3.py`、`test_proc_io_supervisor_v8*.py` 是新文件；其他测试只改了引用的版本名，另外 worker 真实回执测试有补充。

## 5. 验证

| 项 | 结果 |
|---|---|
| Windows Python 3.9 | 122 项，9 项跳过（只能在 Linux 运行），其余通过 |
| WSL Python 3.9 | 147 项通过 |
| 变异 | 73 个，72 个抓到，基线全部干净 |
| 本地演练（`LIGHT_REHEARSAL_V2.txt`） | 三个动作的 gate 流程全部走通，ssh 由本机子进程替代 |
| 真实目录 `-I -B` 启动 runner | 三个动作都因 policy 条目不存在而拒绝，没有连接 |

没抓到的 1 个变异是 `runner_clock_ignores_timeout`。这是冗余检查：杀进程后退出码非 0，后面的 `measure` 仍会拒绝；万一退出码是 0，往返时间也已超过 10 秒。保留这行是因为错误信息更清楚。

## 6. 未覆盖

- 没有在服务器上运行。真实 `ssh.exe`、sshd、远端 shell 和握手的组合未验证。
- 真实提取器和真实数据没有走过这条链。
- 批次控制文件上传和批次执行的 gate、请求都还没写。
- 用户运行材料 B 的那条命令是本线唯一新增的服务器连接，由用户本人运行，不是作者运行的。
