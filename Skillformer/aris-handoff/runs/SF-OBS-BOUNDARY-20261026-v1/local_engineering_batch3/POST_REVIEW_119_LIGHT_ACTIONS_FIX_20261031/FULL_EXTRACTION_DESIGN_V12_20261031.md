# D0/V0 与 A 输入全量提取设计 v12（复审 121 后，不可执行）

状态：`DOCUMENT_ONLY / NOT_AN_EXECUTION_REQUEST / PENDING_CROSS_FAMILY_REVIEW`。

本稿只改设计 v11 中受复审 121 影响的部分，其余内容继续有效。

## 1. 工具版本

| 用途 | 版本 |
|---|---|
| 进程监督 | `proc_io_supervisor_v9.py`，回执 schema 仍是 v5 |
| 轻量动作 | `update_execution_policy_gate_v7.py`（未改）、`scaleout_light_runner_v4.py`、`scaleout_handshake_probe_v2.py`（未改） |

driver v11、worker v11、批次工具 v2、回执 v3 未改。

## 2. supervisor v9 的规则（替代 v11 第 2 节）

采样时 `/proc/PID/io` 被拒绝，按进程所处阶段处理：

| 阶段 | 判断 | 本次采样 | 算不算还在 |
|---|---|---|---|
| `live` | 还持有内存 | 监控失败，停止提取 | — |
| `releasing` | 不是僵尸，`vsize` 和 `rss` 都是 0 | 不计数 | **算。** 组不能判为清空，等它变成僵尸 |
| `zombie` | 状态 Z | 不计数 | 不算 |
| `gone` | `/proc` 里已没有 | 不计数 | 不算 |

v8 把 `releasing` 也当作已结束，是错的：收养的子进程还不能被 wait，组却判为清空，它的 I/O 就可能被漏掉而结果仍是 `completed`。

最终计量又加一道检查：所有收割结束后，如果 supervisor 还有直接子进程，记为 `final measurement incomplete`，结果是 `supervisor_error`。

这些改动只影响采样和完成判定。“最后一次组信号之后才收割组长”的规则不变。

没有采取的做法：等待更久、放宽上限、收割后补发信号。

## 3. 计量语义

- supervisor 的直接子进程（组长和收养的子进程）：最终计量来自预打开的 `/proc/PID/io`，加上 `waitid(WNOWAIT)` 和 `wait4`。没有预打开句柄就失败。
- 其他后代：被父进程收割时，内核把它的计数累加到父进程，最后进入直接子进程的计数。

## 4. 隔离

见 `ISOLATION_BASIS_V5.md`。批量提取开始前同样要取得占用确认，但释放条件见该文件第 7 节：必须确认所有已启动的提取都已退出；SSH 正常结束或没有额外 sshd 都不能替代这个证据。driver 记录到 SSH 异常结束，或 supervisor 未确认组清空时，停批，不释放，并立刻告诉用户。

## 5. 上传

沿用 v11 第 3 节。脚本是 `tool_upload_v4.sh`，清单是 `tool_upload_manifest_v4.json`。
