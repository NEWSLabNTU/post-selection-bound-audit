# driver v8、worker v7、supervisor v6：复审 114 修复报告

状态：`LOCAL_ONLY / NOT_REVIEWED / NO_SERVER_ACTION / ALL_SWITCHES_FALSE`

作者 Claude Opus 5.5。复审 114（OpenAI gpt-6-astra xhigh，ARIS Phase 2.5）判 driver v7 和 worker v6 BLOCK。旧文件原样保留，不再使用。本轮没有连接服务器，没有打开 DB、地图、数组或标签，没有改真实 policy。

## 1. 逐项处理

| 复审 114 | 处理 |
|---|---|
| B1 倒计时预算在远端重新开始 | 去掉倒计时和 live 检查，改成启动握手，见第 2 节 |
| B1 本机冷却和截止用墙钟 | driver 在批次开始时固定一个单调截止点，墙钟和单调都要未过期；冷却用单调时钟 |
| B2 SSH 命令未固定 | plan 不再提供 argv。driver 用冻结的 transport（校验 SHA）和经检查的字段构造唯一命令，见第 3 节 |
| B3 DB 只比总字节 | worker 把提取 request 的 DB 清单（路径、大小、mtime、父日志）和地图（路径、大小、mtime、版本）与 stat 报告、地图报告逐项比较 |
| B3 回执不核对冻结身份 | driver 核对回执的 freeze、parents、stat、地图和 limits |
| B3 `max_records` 假设 | 用真实首个 D0 request 核对了，见第 5 节，有一处差异 |
| B4 外层超时到不了提取组 | supervisor v6：SIGTERM 进入已有的有界路径，先停提取组，再写回执。worker 超时后等 30 秒再 SIGKILL。真实链路测试覆盖 |
| N2 档案 | 批次目录保存 plan、policy、时钟记录原文；时钟记录含服务器原始输出和本机起点 |
| N3 账本写失败 | summary 增加 `unclosed_running_parent`；原注释已改，不再声称任何失败都有终态 |

**没做：** 门禁失败前的样本回传（只有成功时返回）。worker 启动时的墙钟和单调时间不再记录，因为握手后不再使用。

## 2. 启动握手

1. worker 走完门禁、磁盘、attempt 目录和输出文件，下一步就是 `Popen`。此时向 stdout 写 `SKILLFORMER_READY <worker SHA>`。
2. driver 收到后检查：READY 行里的 SHA 是否等于 plan 固定的 worker SHA；本机墙钟和单调时钟是否都未到截止点。都通过就发 `SKILLFORMER_GO`，否则发 `SKILLFORMER_NO`，走失败记录。
3. worker 用单调时钟等 10 秒。收到 GO 才启动；收到其他内容、EOF 或超时都拒绝。

**现在的保证：**

```text
真实启动时刻 ≤ driver 发 GO 的时刻 + 单程延迟 + Popen 前的极短间隙
              < 本机截止点 + 10 秒 = 主线动作 − 2880 − 300 + 10
```

单程延迟不超过 10 秒，因为 worker 从发 READY 起只等 10 秒。这个上界由代码强制，不依赖服务器时钟，也不依赖 SSH 启动耗时。

**前提：** 本机时钟准确。批次开始之后的本机时钟后退由单调截止点挡住，但批次开始时本机时钟就不准，这里发现不了。basis 为 `server` 时，换算依赖记录的 offset，其误差与 10 秒共用 300 秒余量。

服务器墙钟的截止检查保留为第二道停止条件。门禁等待期间用单调时钟。

**这个通路还没有经过真实 SSH 验证。** 测试用的是本机真实管道和真实子进程，`ssh.exe` 和 sshd 对 stdin 与 stdout 的处理只有真实连接才能验证。首次真实运行前应先做一次不碰数据的握手测试。

## 3. SSH 命令

`build_worker_argv` 用 `transport.ssh_argv()`：`[ssh.exe] + SSH_OPTIONS + [固定目标, 远端命令]`。transport 文件含服务器地址，所以没有放进复审包，相关内容如下（目标已隐去）：

```python
SSH_OPTIONS = ["-F", "none", "-T", "-x", "-o", "BatchMode=yes", "-o", "IdentitiesOnly=yes",
    "-o", "StrictHostKeyChecking=yes", "-o", "UpdateHostKeys=no", "-o", "ConnectTimeout=15",
    "-o", "ServerAliveInterval=15", "-o", "ServerAliveCountMax=2", "-o", "ForwardAgent=no",
    "-o", "ClearAllForwardings=yes"]
def ssh_argv(remote_runner):
    return [SSH] + SSH_OPTIONS + [HOST, remote_runner]
```

远端命令是空格连接的固定序列。每个 token 必须匹配 `[A-Za-z0-9_./:=+@%,-]+`，路径必须在服务器工作目录内。所以 `;`、空格、引号和 `$` 都到不了远端 shell。时钟工具用同一个 transport。

## 4. 远端进程怎么结束（读 supervisor v6 代码所得）

- 进程结构：worker → supervisor（会话 S）→ `nice → timeout -k 5 900 → 提取链`（会话 T）。
- 正常超时：内层 `timeout` 900 秒后 TERM，再 5 秒后 KILL。组长退出后 supervisor 等 2 秒，后代还在就 TERM，再不清就 KILL，并确认 `group_clear`。
- 外层超时（1,080 秒）：worker 给 S 发 SIGTERM，supervisor 走 `monitor_error` 路径给 T 发 TERM 和 KILL，写回执后退出。worker 等最多 30 秒，然后才 SIGKILL S。真实链路测试确认：提取进程和它留下的子进程都消失，`group_clear` 为 true。
- **SSH 断开：** worker 和 supervisor 不会因此结束，提取链仍受内层 `timeout` 和 supervisor 管理。driver 记 `FAILED_PRESERVED` 并停批。
- **SIGKILL 直接打到 supervisor：** T 只剩内层 `timeout` 管。这只在 supervisor 30 秒内没走完清理时发生。
- **没有上限的情况：** `D` 状态等 SIGKILL 杀不掉的进程；supervisor 进入清理阶段后再收到的 SIGTERM 只设标记，不改变已有流程。
- 不主张这些能保证“主线动作时没有相关进程”。批次规则仍是设计的 48 分钟。
- 我没有读过另一主线的 launch 工具，“引用”的判定规则来自之前的记录。它的代码不在本项目内，也不应为此连接服务器。

## 5. 用真实文件核对的结果

- 真实 stat 报告和四份地图报告通过 plan 校验。
- 真实首个 D0 提取 request 与真实 stat 报告、拉斯维加斯地图报告逐项相符：DB 路径、大小、mtime 和地图身份都对得上。
- **差异：** 首个 D0 request 的 `max_records` 是 248，等于该父日志的 `grid_points`；批量规则算出 261（加 5% 余量）。worker 要求相等，所以用首个 D0 的写法生成批量 request 会被拒绝。生成工具必须用批量规则。这不影响已完成的首个 D0。
- 我没有用真实提取器运行过这条链，提取器源码已放进复审包。

## 6. 测试

| 测试 | 环境 | 结果 |
|---|---|---|
| `test_formal_scaleout_driver_v8` | Windows Python 3.9 | 51 项通过，含真实管道和子进程 |
| `test_formal_scaleout_v8_real_reports` | Windows Python 3.9 | 3 项通过 |
| `test_server_clock_measure_v2` | Windows Python 3.9 | 6 项通过 |
| `test_formal_scaleout_remote_worker_v7` | WSL，Python 3.9 | 42 项通过，含真实管道握手 |
| `test_formal_scaleout_worker_v7_real_chain` | WSL | 3 项通过：真实 supervisor v6 和包装链，含外层超时；提取器和回执工具是替身 |

**变异检查：** 47 个。第一轮 43 个被抓到，4 个没抓到（测试不够硬），补了 4 项测试后重跑这 4 个，全部抓到。见 `MUTATION_RESULTS.json` 和 `MUTATION_RERUN_AFTER_NEW_TESTS.json`。

- 第一轮之后的重跑只跑了那 4 个，没有整组重跑。
- `baseline_worker` 退出码 1，是警告白名单测试在临时副本里找不到证据文件；正常运行时通过。
- 第一轮脚本最后以退出码 1 结束：supervisor 变异留下的睡眠进程占着临时目录，清理失败。结果在此之前已逐条写盘。这些进程只在本机 WSL，到时自行结束。
- `worker_drop_margin` 的多项失败仍不算独立覆盖。

## 7. 未覆盖

- 没有在服务器上运行。真实 `ssh.exe`、sshd、远端 shell 和握手的组合未验证。
- 真实提取器和真实回执工具没有走过这条链。
- 生成真实 plan 和 worker request 的工具、时钟工具的 policy 条目都还没有。
- 设计文档尚未更新。
