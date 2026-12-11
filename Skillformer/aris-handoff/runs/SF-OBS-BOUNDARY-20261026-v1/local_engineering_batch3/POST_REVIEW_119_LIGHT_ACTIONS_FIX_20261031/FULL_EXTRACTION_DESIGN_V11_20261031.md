# D0/V0 与 A 输入全量提取设计 v11（复审 120 后，不可执行）

状态：`DOCUMENT_ONLY / NOT_AN_EXECUTION_REQUEST / PENDING_CROSS_FAMILY_REVIEW`。

本稿只改设计 v10 中受复审 120 影响的部分，其余内容继续有效。

## 1. 工具版本（替代 v10 第 1 节的对应行）

| 用途 | 版本 |
|---|---|
| 进程监督 | `proc_io_supervisor_v8.py`，回执 schema 仍是 v5 |
| 轻量动作 | `update_execution_policy_gate_v7.py`（未改）、`scaleout_light_runner_v3.py`、`scaleout_handshake_probe_v2.py`（未改） |

driver v11、worker v11、批次工具 v2、回执 v3 未改。批次的 supervisor 路径由批次来源文件给定，不写死在 worker 里。

## 2. supervisor v8 的修改

采样时，`/proc/PID/io` 被拒绝的原因之一是进程已释放内存：内核把没有内存的进程的 `/proc` 文件算作 root 所有。这个状态早于僵尸状态。v7 只放过状态 Z，所以短命子进程被扫到时恰好处于这个窗口，就会被判为监控失败并杀掉提取。

v8 的规则：

- 被拒绝且状态是 Z，或 `vsize` 和 `rss` 都是 0，或进程已消失：跳过这次采样。这个进程不会再有 I/O；它的计数在被回收时累加到父进程，最终计量不受影响。
- 被拒绝而进程还持有内存：仍是监控失败。
- 如果这个进程成了 supervisor 的直接子进程而从未打开过计量，最终计量仍然失败。

## 3. 上传（替代 v10 第 3 节）

`tool-upload` 只用**一条 SSH**，没有 scp。脚本内嵌 base64 的文件内容，一次完成预检、建目录、写 `.partial`、核对 SHA、mode 400、改名、回读。

- 本机：stdin 在独立线程写入，`process.wait` 的 120 秒上限不被写入阻塞；超时后杀 ssh.exe，再等最多 10 秒。ssh.exe 没有子进程。
- 远端：`timeout -k 5 60` 包住 `bash -s`。

时间上界见执行请求 v3 第 2 节。

## 4. 隔离

见 `ISOLATION_BASIS_V2.md`。提取的 `true_next_mainline_action_utc` 必须是下一次 preflight 或 launch 的开始时间；工具运行的约 33 分钟内不能有任何同账号 SSH。

## 5. 提取入口的 stderr

真实提取器在 V0、A 或其他城市可能产生白名单之外的 stderr。这会让该父日志失败并停批，这是预期的失败方式。白名单不放宽；是否修改由复审决定。
