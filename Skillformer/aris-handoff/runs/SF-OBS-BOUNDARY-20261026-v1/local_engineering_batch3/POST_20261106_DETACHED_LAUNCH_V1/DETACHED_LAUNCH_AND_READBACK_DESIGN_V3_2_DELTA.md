# 设计 V3.2 增量：用 pidfd 消除发信号竞态；证据不足时 watchdog 不撤销

日期：2026-11-06（夜）
作者：Claude Opus 5.5（Anthropic），会话不是 fresh。
基于 V3（`db1dbc41…`）+ V3.1（`4551d642…`）。本文件只回应 `FRESH_CODEX_DETACHED_LAUNCH_DESIGN_REVIEW_V3_1.md`（`1f5a2f80…`）的两项 blocking 和一项非阻断要求，V3 和 V3.1 的其余内容不变。

## 1. 发信号改为 pidfd（回应 blocking 1）

- **所有**定向信号（监督进程清场、watchdog 的 TERM/KILL）一律按这个顺序：
  1. 先 `os.pidfd_open(pid)` 取得进程句柄；
  2. 在持有 pidfd 的前提下，再读 `/proc/<pid>/stat` 和 `environ`，确认 starttime 与 marker（或旧任务的 HOME/TMPDIR）都符合；
  3. 用 `signal.pidfd_send_signal(pidfd, sig)` 发送；
  4. 关闭 pidfd。

  pidfd 固定指向打开时的那个进程实例。如果目标在第 2 步之后退出，第 3 步返回 ESRCH，**信号不会落到复用了这个 PID 的其他进程上**。若在第 2 步之前 PID 就已被复用，身份核对通不过，于是不发信号，这个 pid 记为“已消失或无法认证”。
- 不再使用按 PID 直接 `kill` 的方式；也不用 `killpg`，因为 pgid 同样存在复用风险。V3.1 中“watchdog 在 TERM 阶段对进程组发信号”的写法作废，改为按 kill 集合逐个用 pidfd 发送。
- **launch 前置检查**：在远端确认 `os.pidfd_open` 和 `signal.pidfd_send_signal` 可用（要求 Linux ≥ 5.3，本线环境为 Python 3.9）。任一不可用，launch 就拒绝执行，退出码 2，不启动任务。

## 2. watchdog 只有在证据充分时才撤销（回应 blocking 2）

- 收到监督进程的通知后，watchdog 要复扫一遍。**只有同时满足**下面三条，才写 `NOT_NEEDED` 并退出：除监督进程外命中 0 个、不可读的 0 个、身份无法认证的 0 个。只要有一项不为 0，就**不撤销**，继续守到 TERM 时刻，然后执行 V3.1 第 1 节的终止流程。
- 守到时限后：如果终止流程结束时复扫仍不是“三项全为 0”，就把 `watchdog.json` 的结论写成 `UNVERIFIED`（意思就是“清场未获证明”），再退出。到了 remote_hard，watchdog 不再继续等待。之后 readback 会把它判为 `UNRESOLVED`，占用不释放，交给用户决定。

## 3. 时间预算（非阻断要求）

- watchdog 的复扫轮数和每轮耗时上限、写证据的时间、以及自己退出，都要算进同一个 `origin/remote_hard` 预算：
  - TERM：`origin + remote_hard − 10`
  - KILL：`origin + remote_hard − 5`
  - 复扫：最多 6 轮 × 0.5 s
  - 写证据：上限 1 s
  - 以上全部都要在 `origin + remote_hard` 之前完成。
- `timeouts()` 加一条断言，保证这几段时间之和装得下。
- 监督进程正常结束时的清场同样受 `child_hard` 约束；超过 `child_hard` 就转入 `CLEANUP_UNVERIFIED`。

## 4. 补充测试

- 在 WSL 上做真实 pidfd 测试：打开 pidfd，然后让目标进程退出，再用另一个进程复用这个 PID（尽量构造出来；如果构造不出，就模拟 ESRCH 路径）。要证明信号不会落到新进程上。
- watchdog 撤销条件：命中为 0 但存在不可读或无法认证的进程时，不得撤销，必须守到时限并写出 `UNVERIFIED`。
- 前置检查：pidfd 不可用时 launch 拒绝执行（用模拟方式测试）。
- 时间预算断言：故意把复扫轮数调大，`timeouts()` 应当拒绝。
