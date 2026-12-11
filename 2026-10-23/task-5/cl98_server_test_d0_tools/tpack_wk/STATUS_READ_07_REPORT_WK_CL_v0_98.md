# CL v0.98 WK（B）第七次状态读取：报告

**结果：作业 1950836 已经结束，终态是 `stopped_step`。原因是我的工具有缺陷，不是服务器或运行本身出了问题。**

- 卡在服务器 11-04 07:06:24 空了（路径 A），账本读取也没有问题。
- 作业接着读 `/proc/meminfo`，在这一步自己停了：`Refused('meminfo was not read whole')`。
- 入口一次都没有启动：
  - 没有写配置，没有预占，也没有运行根；
  - `started_runs` 为空，`meminfo` 为 null。

**批准与发送：**
- 批准与现场确认原文：`批准第7次状态读取，VPN已经连接，其他会话，闲置后台已处理。`
- 本机列示在前，结果干净。
- 只发了一次 SSH，只读，退出码 0；66 行全部可解析，末行是 `done`。
- 读到 4 个文件，包括 `terminal.json`，SHA 全部相符。

**证据：**
- stdout `2eac32c07c5ca009928a34b849e4162ec3eafbc1c38b1ad086d41ab414180c08`
- 目录 `evidence\wk_status\read_07\attempt_01\`

## 1. 终态

```
state stopped_step；reason "step wk-b1-w0-f did not give its expected result"；run wk-b1-w0-f
started_runs []；finished_runs []；gate_counts {occupied_wait: 27, idle: 1}；elapsed_s 48,604
```

**进程：**
- 作业 1950836：已不在。
- 账本 daemon：还在。

## 2. 缺陷：procfs 文件的大小是 0

`job_wk.py` 的 `meminfo()`（第 344 行起）通过 `bounded_read` 读取 `/proc/meminfo`。`bounded_read`（第 91 行起）先用 `lstat` 取文件大小，再要求读到的字节数恰好等于这个大小，否则判定“没有读完整”。

`/proc/meminfo` 是 procfs 文件，`lstat` 报告的大小是 **0**，内容却有几 KB。所以这一步在服务器上必然失败。

**测试为什么没发现：** WSL 夹具里的 meminfo 是 tmpfs 上的普通文件，大小与内容一致（`test_remote_wk.py` 第 241 行）。测试没有用真实的 `/proc/meminfo`，这个缺陷因此漏过。这是我的测试缺口。

**入口和账本没有受影响：** meminfo 的读取放在第一段启动之前，在写配置之前，也在入口预占之前，所以：
- 账本没有新增预占，已计费仍是 1,218,224,128 B；
- 写域 `P/runtime/task_CL98_wk` 是空的；
- `D/configs/`、`D/logs/` 也是空的。

这几处是按代码顺序推断的。状态读取没有发现任何运行根，与这个推断相符。

## 3. 等卡记录（服务器时钟，接 read_06）

| 时间 | 状态 | 已用 MiB | 卡上的计算进程（PID：MiB，uid） |
|---|---|---|---|
| 00:06–02:36 | `occupied_wait`（6 次） | 18,500–21,370 | uid 1000072 两个进程，加 uid 1000005 一个进程（每次 PID 不同，约 6.5 GB） |
| 03:06–06:06 | `occupied_wait`（7 次） | 12,476–23,073 | 只有 uid 1000072，约每 1.5 小时换一对 |
| 06:36:24 | `occupied_wait` | 13,359 | 2740728：13,194（1000072） |
| **07:06:24** | **`idle`，路径 A** | **157** | **无** |

共查卡 28 次：27 次 `occupied_wait`，1 次 `idle`。uid 1000005 在 02:36 之后就不在卡上了。

## 4. 现在的状态与修复

- **作业：** WK 作业已结束，不能再启动。
- **运行身份：** 13 个运行身份都没有用过；账本里没有它们的预占。
- **修复需要另做：**
  - **改法：** `meminfo()` 改成不依赖 `lstat` 大小，按上限读到 EOF。
  - **补测试：** 补一个读真实 `/proc/meminfo` 的测试，并检查作业里其他读 procfs 的地方。`proc_kib`、`proc_stat_ppid` 用的是直接 `open`，不受这个问题影响，但要逐一核过。
  - **重部署：** 部署目录 `P/code/task_CL98_wk` 和写域已经存在，新的启动 SSH 会拒绝。所以新版本要换新的部署目录和写域，配一份新的 stdin 和执行申请。
- **授权：** 本次批准只授权读取，以上修复都没有做，等你批准本地修改。
- **没有做的：** 没有第二次 SSH，没有重试，没有发信号，没有清理，没有处置他人进程。
