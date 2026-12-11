# driver v7 和 worker v6：复审 113 修复报告

状态：`LOCAL_ONLY / NOT_REVIEWED / NO_SERVER_ACTION / ALL_SWITCHES_FALSE`

作者 Claude Opus 5.5。复审 113（OpenAI gpt-6-astra xhigh，ARIS Phase 2.5）判 driver v6 和 worker v5 BLOCK。旧文件原样保留，不再使用。本轮没有连接服务器，没有打开 DB、地图、数组或标签，没有改真实 policy。

## 1. 逐项处理

| 复审 113 | 处理 |
|---|---|
| B1 `..` 路径逃出工作目录 | `under()` 要求路径已规范化，并用 realpath 确认不经符号链接跳出。driver 的输出目录同样要求规范化 |
| B2 包装检查只看 token | worker 从 request 字段构造唯一固定命令，要求 `argv` 完全相等，顺序与首个 D0 的实际命令一致。新增 `extraction_tool` 和 `extraction_controls` pin；核对提取 request 的 role、`parent_logs`、`max_records` 和 DB 字节数 |
| B3 时钟 | 见第 2 节。不再主张“29.8 分钟余量”可以替代设计要求，那个论证撤回 |
| B3 进程寿命 | 见第 3 节，已读 supervisor v5 代码。worker 超时后无条件发 SIGTERM 和 SIGKILL |
| B4 门禁上限被绕过 | 门禁用单调时钟计时，接受通过结果之前再查一次上限 |
| B5 RUNNING 后读取失败 | 结果文件的检查和读取都放进父日志失败路径，失败时写 `FAILED_PRESERVED` |
| N1 恒真比较 | 末尾读回 request 副本并比较字节；证据路径不得与 worker 内部文件重名或相互重复 |
| N2 测试范围 | 增加 worker 侧“文件打开后才检查”的测试，以及真实 supervisor 链路测试 |
| N3 运行档案 | driver 保存展开后的 argv，worker 保存门禁样本 |

**没做：** N3 里的 plan、policy 副本和失败前样本回传；N2 里完整的真实回执链路。

## 2. 时钟现在怎么保证

driver 用本机时钟算出截止点，启动 SSH 前传入 `--remaining-start-seconds`（距本机截止点的剩余秒数）。worker 启动后第一件事记录单调时钟，之后每次检查都要求没有用完这个预算。服务器墙钟的截止检查仍保留，作为第二道停止条件。

因此，服务器时钟变慢、被校时或回拨，都不能延长启动窗口：

```text
真实启动时刻 ≤ 本机截止点 + d = 主线动作 − 2880 − 300 + d
```

`d` 是 driver 生成时间戳到 worker 记录单调时钟的间隔。只要 `d ≤ 300` 秒，启动就在主线动作 48 分钟之前。复审 113 的反例（真实 offset −330，d=90）在这里仍有 210 秒余量。

**仍然是假设的：**

- `d ≤ 300` 秒没有被测量或强制。SSH 连接超时是 15 秒，`d` 只包含 SSH 建立和 Python 启动，因为 worker 在读 request 之前就采样。live 检查 `|live − 记录的 offset| ≤ 60` 是筛查：时钟稳定时它把 `d` 限制在约 60 秒内；要让更大的 `d` 通过，时钟必须同时朝相反方向移动。
- 本机 Windows 时钟被当作基准。没有独立来源校验它。
- basis 为 `server` 时，主线时间的换算依赖记录的 offset，其误差和 `d` 共用 300 秒。测量误差上界是一个往返加 30 秒漂移预算，30 秒漂移没有实测依据。

**时钟测量工具已写：** `server_clock_measure_v1.py`，一次 SSH 只运行 `date`，单调时钟夹住调用，取中点，offset 向慢的方向取整，往返超过 10 秒就拒绝。它需要 policy 条目授权，真实 policy 里还没有，所以现在跑不了。

## 3. 远端进程实际怎么结束（读 supervisor v5 代码所得）

- worker 以新会话启动 supervisor；supervisor 再以另一个新会话启动提取链，组长是 `nice → timeout -k 5 900`。
- 所以提取链的硬上限来自内层 `timeout`：900 秒后 TERM，再 5 秒后 KILL。它不依赖 worker，也不依赖 SSH。SSH 断开或本机杀掉 ssh.exe，都不改变这个上限。
- supervisor 是 subreaper。组长退出后等待 2 秒；还有后代就 SIGTERM，再不清就 SIGKILL。`group_clear` 不为 true 时状态是 `supervisor_error`，worker 拒绝。
- **worker 超时只杀 supervisor 的进程组，杀不到提取链所在的会话。** 这时提取链仍由内层 `timeout` 限制。worker 的 1,080 秒长于内层的 905 秒，所以正常情况下提取链已经结束。
- **没有上限的情况：** `D` 状态等 SIGKILL 杀不掉的进程；supervisor 本身卡住时的提取链（仍受内层 `timeout` 限制）；提取结束后 worker 的读取和回执生成没有独立超时，但这些进程的命令行里没有另一主线的路径，也不打开它的目录。
- 失败后批次停止，不重连、不清理、不按账户杀进程。后续只能另批只读核查。
- 我没有读过另一主线的 launch 工具，“引用”的判定规则来自之前的记录。

## 4. 测试

| 测试 | 环境 | 结果 |
|---|---|---|
| `test_formal_scaleout_driver_v7` | Windows Python 3.9 | 35 项通过 |
| `test_formal_scaleout_v7_real_reports` | Windows Python 3.9 | 2 项通过 |
| `test_server_clock_measure_v1` | Windows Python 3.9 | 6 项通过 |
| `test_formal_scaleout_remote_worker_v6` | WSL，Python 3.9 | 42 项通过 |
| `test_formal_scaleout_worker_v6_real_chain` | WSL | 2 项通过：固定命令经真实 supervisor v5 和真实包装链运行，提取器和回执工具是替身 |

**变异检查：** 42 个，40 个被测试明确抓到。

- `driver_no_launch_check` 没抓到：runner 内的检查覆盖了同样的情况，这次检查是冗余的。
- `worker_gate_uses_wall_clock` 没有干净结果：门禁改用被冻结的墙钟后不再结束，测试进程跑了很久后以退出码 9 终止，没有输出失败项。这说明行为变了，但不是一次正常的测试失败。原因未查，可能是样本列表不断增长导致内存耗尽，只发生在本机 WSL。
- `baseline_worker` 退出码 1，是警告白名单测试在临时副本里找不到证据文件；正常运行时通过。
- 复审 113 指出 `worker_drop_margin` 的多项失败不算独立覆盖，这一点仍然成立。

写测试时有 3 处是测试自己的错误，已修：一个假 worker 删除不存在的文件，一个门禁测试没有真正跨过上限（是变异检查发现的），一个无效表达式。被测代码没动。

## 5. 未覆盖

- 没有在服务器上运行，Windows、OpenSSH 到远端 shell 的完整参数链未验证。
- 真实回执工具和真实提取器没有走过这条链；首个 D0 用的是 supervisor v4、回执 v2，不是这一组。
- 固定命令来自首个 D0 的实际脚本，但 supervisor 的 Python 参数按当前设计改成了 `-E -s -B`（首个 D0 用 `-I -B`）。
- 生成真实 plan 和 worker request 的工具、时钟工具的 policy 条目都还没有。
- `max_records` 相等的检查，我没有用真实提取 request 验证过。
- 设计文档尚未更新。
