VERDICT: PASS（脱离式执行链与旧任务收养，0 blocking）。在发起诊断重跑之前，须先补上一处范围（R1）。

本 PASS 不授权任何服务器动作。

## 核对

1. **manifest**：从工作区根目录逐项核对 35 项，SHA 全部一致；其中真实 policy 为 `3906a2b9…`，测试前后不变。
2. **进程身份与 pidfd（`a4_detached_process_v1.py`，逐行读过）**
   - `send()` 先执行 `pidfd_open`，然后在 `signal_bound` 中依次复核 starttime、Uid、environ 中的 marker，最后才调用 `pidfd_send_signal`；进程已退出时返回 ESRCH，记为 EXITED。
   - `scan()` 只看本账号的进程。读取 environ 前后各取一次 stat，用来确认读到的是同一个进程实例；同一 session 下的僵尸进程、读不到的进程，都会计入 unknown 或 unreadable。只回传命中的行。
   - `times()` 断言 6×0.5 + 1 + 0.5 < 5（hard − kill）。
3. **监督进程与 watchdog（`a4_detached_supervisor_v1.py`）**
   - 监督进程会校验自己与 watchdog 处在同一个 session，且 marker 一致。stage 结束后，无论结局如何，都会先 sweep（排除监督进程自己和 watchdog），清不干净就写 `CLEANUP_UNVERIFIED`，并且不发通知。只有清干净之后，才写 result 和终态，再通知 watchdog。
   - watchdog 是会话首进程，并设置为 subreaper，孤儿进程会被重新挂到它下面，由它回收。它捕获 TERM，这样自己不会被 TERM 终止；同时没有用 SIG_IGN，因此 stage 继承的 TERM 仍按默认方式处理。收到通知后，它会再复扫一遍：三项都为 0 才写 NOT_NEEDED；否则一直守到 term，然后对除自己以外的进程逐个发 TERM，到 kill 时刻再 sweep 发 SIGKILL，最后用限时的子进程写入 receipt。
4. **门禁占用（common v8 和 gate v8）**
   - open 时就预先登记 `LAUNCH_UNKNOWN`，并用 `secrets` 生成 marker。
   - 存在 ACTIVE 占用时，conflict 一律拒绝开新的 task 或 launch。**旧 raw 只要还是 `FAILED_NO_RETRY` 且未释放，同样会阻止新的 launch**，这样处理是正确的。
   - readback 的目标必须是原来那次已锁定的 attempt；旧任务额外要求 `ssh_exit=255` 或传输失败。
   - reconcile 必须在 readback 已 close 并 record 之后进行。
5. **复跑**
   - Windows 上运行 `test_a4_detached_chain_v1.py`，exit 0（新证据 `f341917c…`）。三条预期的拒绝都出现了：存在占用时 launch 被拒、readback 非终态时被拒、未 record 时 reconcile 被拒。
   - WSL 上运行 `test_detached_process_wsl_v1.py`，结果 PASS：
     - 旧任务：worker 存活时为 UNRESOLVED，不存在时为 FAILED_CONFIRMED；
     - watchdog：正常结束为 NOT_NEEDED，误报完成为 CLEARED，身份不明为 UNVERIFIED，child_hard 路径为 NOT_NEEDED。

## R1（诊断重跑之前必须完成；本次收养旧 raw 不受影响）

诊断重跑的目的，就是取回 `progress/progress.jsonl` 和 `progress/nonfinite.json`。但现在 readback 的白名单里没有这两个文件，跑完也拿不回来，诊断就白跑了。因此需要做如下补充：只对 `diagnostic_observation=true` 的任务，把这两个文件加进 readback 白名单，上限分别为 2 MiB 和 1 MiB，原字节回传并计算 SHA，且不参与成功或失败的判定。`last_validation_state.pt`（约 92 MB）不回传。补完后附上测试，交 Claude 做快速复审。

## Non-blocking

1. `scan()` 把“扫描过程中进程消失（ENOENT）”也算作 unreadable。这样做是保守的，但如果同账号的进程频繁起落，可能导致持续 UNRESOLVED。以后可以把 ENOENT/ESRCH 单独记为“已消失”。
2. `bounded_receipt` fork 出来的写入子进程会继承 marker，存在时间很短；readback 时它早已退出，不影响判断。
3. 服务器上 pidfd 是否可用、远端的实际时延，都还没有实测；launch 自带的前置检查会兜底。
4. 每次 readback 的批准文本都要写明：会读取本账号全部进程的 `/proc/<pid>/environ`，只保存命中项和计数。

## 审查者

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，cross-family，会话不是 fresh。只读了本地文件，并复跑了两套测试。
