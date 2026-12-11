VERDICT: PASS（pidfd 兼容与未启动回执，0 blocking）。旧诊断条目的占用需要用户作出一次处置决定，见第 3 节。

## 1. 核对

- manifest 共 67 项，全部一致。真实 policy 为 `56b90308…`，测试前后没有变化。
- 对比 process v2 → v3 的 diff：两项原生 API 齐全时走原生路径；否则先断言 `sys.platform=="linux"` 且 `platform.machine()=="x86_64"`，再通过 `libc.syscall` 调用 434 号（pidfd_open）和 424 号（pidfd_send_signal）。ESRCH 映射为 ProcessLookupError，其他错误一律为 OSError。所有原先调用 `os.pidfd_open` 和 `signal.pidfd_send_signal` 的地方都改走这个统一入口。`supported()` 直接做真实系统调用探测。
- 复跑：
  - **WSL，使用服务器同款 conda Python 3.9.25**（该环境下这两项原生 API 确实缺失）：`test_detached_process_wsl_v3.py` PASS，ESRCH 测试通过，各条路径与 v2 一致；`test_a4_detached_pidfd_preflight_wsl_v1.py` exit 0。
  - **Windows**：`test_a4_detached_pidfd_chain_v1.py` exit 0，证据 SHA `528b3df6…` 与交付一致；真实的旧占用仍会阻止新的 launch。

## 2. 新草案

| 草案 | 新条目 | SHA |
|---|---|---|
| 上传 | `a4_raw_diag_bundle_20261106_v2` | `29f42bc5…` |
| launch | `a4_raw_diag_task_20261106_v2` | `7f915958…` |

两份草案只替换了 process 和 supervisor 两个模块，科学参数、数据和 codec-1 引用都没有改动。

## 3. 旧诊断条目 `a4_raw_diag_task_20261106_v1`：代码路径证明

这个条目当前的占用状态是 `LAUNCH_UNKNOWN`。它的回执是旧版工具产生的，没有新增的“任务根不存在”证明，所以 gate v11 不会自动释放占用。但根据下面四点，可以确定它**从未写过任务根，也从未 spawn 过进程**：

1. 它执行的 plan（`PLAN_FINAL_V1.json`）在 chain 中固定了 `a4_detached_remote_v3.py`，SHA 为 `40432a98…`，与本地文件一致。runner 会把这份已固定的源码作为 payload 发到远端执行。
2. `a4_detached_remote_v3.run()` 处理 `task-launch` 时，第一步就是 `proc.supported()`；它一旦抛错，代码就进入 `outcome="LAUNCH_REFUSED"` 分支，**根本不会调用** `launch()`。写任务根目录、设置 marker 环境变量、setsid 启动 watchdog，这些操作全都在 `launch()` 里面。
3. 已认证的回执显示 `LAUNCH_REFUSED`，错误信息为 `pidfd API unavailable`，正好对应 `supported()` 在第一行抛出的那个错误；SSH 退出码为 2。
4. 远端在 00:23:40 完成，前后只用了几毫秒（服务器端的开始和结束时刻相同）。

**建议：** 用户批准后，在真实 policy 中把这个条目的 `remote_occupancy` 改为 `RELEASED_NEVER_STARTED_BY_CODE_PATH`，并附上本节内容作为依据。操作要求：修改前先存快照；修改后做机械 diff，确认只有这一个字段变化；同时登记到 tracker 和 AMENDMENT。这是一次本地的 policy 记录，不涉及服务器。

## 审查者

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，cross-family；会话不是 fresh；本次只读本地文件并复跑了测试。
