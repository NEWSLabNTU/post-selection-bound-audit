# driver v9 和 worker v8：复审 115 修复报告

状态：`LOCAL_ONLY / NOT_REVIEWED / NO_SERVER_ACTION / ALL_SWITCHES_FALSE`

作者 Claude Opus 5.5。复审 115（OpenAI gpt-6-astra xhigh，ARIS Phase 2.5）判 driver v8 和 worker v7 BLOCK。旧文件原样保留，不再使用。supervisor v6 和时钟工具 v2 没有改。本轮没有连接服务器，没有打开 DB、地图、数组或标签，没有改真实 policy。

## 1. 逐项处理

| 复审 115 | 处理 |
|---|---|
| B1 收到 GO 后不复查期限 | 发 READY 之前建立单调截止点，接受完整 GO 时再查一次；握手返回后再做一次服务器截止检查 |
| B2 时钟记录只信结果字段 | driver 用记录里的服务器原始输出、本机起点和往返时间重算中点和整数 offset，算法与测量工具相同，不一致就拒绝；每个父日志都查 |
| B3 `work_root` 由 request 定义 | worker 用固定常量 `WORK_ROOT`，request 的值必须相等。回执工具也限制在这个根内 |
| B3 cwd | worker 启动后立刻 `chdir` 到 `WORK_ROOT`，后代继承 |
| N1 | `worker_result.json` 写解析后的 canonical JSON；`worker.stdout.bin` 保留含 READY 行的原始流 |
| N2 | 收尾时关闭 stdout 和 stdin 管道；测试输出里不再有 ResourceWarning |

**没做：** N3（门禁失败前的样本和握手时序记录）；N4 建议的真实回执工具离线测试；完整 transport 和另一主线 launch 工具规则的离线核对。

**transport 没有放进复审包**，因为它含服务器地址。`ssh_argv` 和 `SSH_OPTIONS` 的内容如下（目标已隐去），driver 用 SHA 固定这个文件：

```python
SSH_OPTIONS = ["-F", "none", "-T", "-x", "-o", "BatchMode=yes", "-o", "IdentitiesOnly=yes",
    "-o", "StrictHostKeyChecking=yes", "-o", "UpdateHostKeys=no", "-o", "ConnectTimeout=15",
    "-o", "ServerAliveInterval=15", "-o", "ServerAliveCountMax=2", "-o", "ForwardAgent=no",
    "-o", "ClearAllForwardings=yes"]
def ssh_argv(remote_runner):
    return [SSH] + SSH_OPTIONS + [HOST, remote_runner]
```

## 2. 启动规则现在怎么成立

```text
本机截止点 C = min(真实开始截止, 真实主线动作 − 2880) − 300
```

- driver 只在本机墙钟和单调时钟都早于 C 时才发 GO。
- worker 发 READY 前记下单调时间，只接受 10 秒内收齐的 GO，接受时再查一次；然后查服务器墙钟截止；然后 `Popen`。
- 所以 `实际启动 < C + 10 秒`，只差接受 GO 到 `Popen` 之间的调度间隙（没有阻塞操作）。距真实主线动作至少 `2880 + 290` 秒。

**前提：** 本机时钟准确，批次开始时就错的话发现不了。basis 为 `server` 时，换算依赖记录的 offset，其误差和 10 秒共用 300 秒余量。B2 让 offset 与原始证据一致，但测量之后的时钟变化只由 30 秒漂移预算和 24 小时期限约束，这个预算没有实测依据。local basis 不依赖 offset。

**这条通路没有经过真实 SSH 验证。** 测试用本机真实管道和子进程。

## 3. 远端进程怎么结束

与上一版报告相同：内层 `timeout -k 5 900` 加 supervisor 收尾；外层超时时 worker 给 supervisor 发 SIGTERM，supervisor 停提取组后退出，worker 最多等 30 秒再 SIGKILL supervisor。真实链路测试覆盖。`D` 状态等杀不掉的进程没有上限。我没有读过另一主线的 launch 工具。

## 4. 测试

| 测试 | 环境 | 结果 |
|---|---|---|
| `test_formal_scaleout_driver_v9` | Windows Python 3.9 | 54 项通过，含真实管道和子进程 |
| `test_formal_scaleout_v9_real_reports` | Windows Python 3.9 | 3 项通过 |
| `test_server_clock_measure_v3` | Windows Python 3.9 | 6 项通过，针对时钟工具 v2 |
| `test_formal_scaleout_remote_worker_v8` | WSL，Python 3.9 | 48 项通过，含真实管道握手 |
| `test_formal_scaleout_worker_v8_real_chain` | WSL | 3 项通过：真实 supervisor v6 和包装链，含外层超时；提取器和回执工具是替身 |

**变异检查：** 57 个，整组重跑，全部有测试明确失败，见 `MUTATION_RESULTS.json`。`baseline_worker` 退出码 1，是警告白名单测试在临时副本里找不到证据文件；正常运行时通过。`worker_drop_margin` 的多项失败不算独立覆盖。

这一轮有 1 处是测试自己的问题：worker 解析测试在 Windows 上会 `chdir` 到服务器路径，已在该测试中替换为当前目录。

## 5. 未覆盖

- 没有在服务器上运行。真实 `ssh.exe`、sshd、远端 shell 和握手的组合未验证。
- 真实提取器和真实回执工具没有走过这条链。
- 生成真实 plan 和 worker request 的工具、时钟工具的 policy 条目都还没有。生成工具必须用批量规则的 `max_records`（首个 D0 的 248 不适用，批量规则是 261）。
- 设计文档尚未更新。
