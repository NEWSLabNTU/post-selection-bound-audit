# 诊断批次 readback 清单（v2）

- **用途：** 批次 `a4_diagb_task_1109` 结束后，按顺序执行。
- **v2 的修订：** 对应 Codex 复审第 7 项（gpt-6.1-sol，BLOCK）。v1（`READBACK_CHECKLIST_V1.md`）保留不改，作为历史。

**适用于每个独立远端动作的前提**（第一次 SSH 之前也一样）：
1. **授权。** 2026-11-09 夜间委托：复审 PASS 后，upload、launch、readback 直接执行。用户上午的决定："同意readback 前必须先停掉两个预热进程并重测时钟"。
2. **VPN。**
   - 用 `POST_20261108_STABILIZED_DEPLOY_V1/vpn_record_v2.py begin <label>`，接着提权执行一次不带参数的 `rasdial`，再 `finish`。输出中要有一行 NEWSLAB442。
   - 如果隧道已经失效，只在两个动作之间用 `rasdial NEWSLAB442` 重连（已保存凭据），重连后再做一次上述检查。
3. **新鲜的只读探测。** `readonly_server_probe_v2.py <label>`，并写下 INSPECTION（CLEAR）。看到不认识的同账号进程就停下，交给用户判断。
4. **执行中：** 动作中途不重试、不清理、不重连。

路径缩写：`DIAG` = `aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261108_DIAG_BATCH_V1`。

## 0. 确认批次已经结束（只读）

- `a4_diagb_task_1109/batch/batch_state.json`：没有 PENDING，也没有 RUNNING；或者窗口已经结束，`batch_result.json` 已经写出。
- 探测中已经看不到我们的 watchdog、supervisor、调度器和 run-one（`a4_diagb_bundle_1109`）。
- 只要还有一条在运行，就继续等待。

## 1. 停止两个预热进程（每个都是独立的服务器动作，先做前提 1–3）

**不要再用** `d0_cache_warm_v1.py stop` 或 `v0_cache_warm_v1.py stop`。v1 的匹配在服务器上实测不起作用，而且只会结束 timeout 进程本身。

```
python -I -B DIAG/warm_stop_v2.py stop w0658 <probe>
python -I -B DIAG/warm_stop_v2.py stop w0728 <probe>
```

- 发信号之前，逐项核对 2026-11-09 固定下来的身份：
  - warm.pid 与 PID 一致；
  - /proc 起始时钟：w0658 为 30712058，w0728 为 30900220；
  - 进程组 = 会话 = PID；
  - uid 为 1000090；
  - 命令行完全等于 `timeout 259200 /bin/sh <dir>/warm.sh`。

  任何一项不符，都不发信号（IDENTITY_DIFFERS），停下交给用户判断。
- 核对通过后，用 procps 的 `/bin/kill -s TERM -- -PGID` 结束整个进程组；10 秒后组内仍有进程，就对同一个组再发一次 KILL。只有组内进程全部消失，结果才是 RESULT=STOPPED。
- 2026-11-09 已有的服务器证据：
  - 自测：在我们自己的 dummy 进程组上测试，起始时间不符、PID 不符、只核对、停止、再停都符合预期（`DIAG/SERVER_SANITY/warmstop_selftest_t2048`）；
  - 两个真实预热进程的只读核对：IDENTITY_VERIFIED（`warmstop_check_w0658`、`warmstop_check_w0728`）。
- 两个都停完之后，再做一次**独立的只读探测**，确认我们的预热进程及其子进程（timeout、warm.sh、find、xargs、cat、sleep）都已退出。

## 2. 重测时钟（新的条目，例如 `scaleout_clock_remeasure_rb1110a`）

- 先满足前提 1–3。
- 步骤与 `CLOCK_GENERIC_V1/scaleout_clock_remeasure_rb1108a/CLOCK_EXECUTION_METHOD_V1.json` 相同：
  1. preparer v5（`tools/prepare_reusable_clock_instance_v5.py`）；
  2. gate v7 init、open；
  3. runner v8：一次 SSH，远端只执行 `date -u +%s.%N`；
  4. gate v7 close；
  5. 验收：偏移 − ⌈往返⌉ − 30 ≥ −300；
  6. gate v7 record-result。
- 审批中需要用户在当时确认的字段：
  - local_awake、vpn_connected；
  - 另一主线是否在运行；
  - 另一主线下一次动作至少在多少分钟之后（rb1108a 为 60）；
  - occupancy_hold（`read2-final-20261105-hold`）；
  - 共存决定（`02971533…`）及另一主线的回复（`ba390d26…`）。
- 时钟条目必须登记为 PASS，而且有效期覆盖 readback，才能进行下一步。

## 3. readback 专用的前提

在时钟登记之后另做一次，不复用第 1、2 步的证据：
- 新的 VPN 证据；
- 新的只读探测与 INSPECTION（CLEAR）：只应看到另一主线和本次探测链；
- 确认执行驱动 v13 的 readback 前提都已满足：委托、复审 `API_REVIEW_ATTEMPT4`、时钟。

## 4. readback

```
python -I -B DIAG/execute_delegated_action_v13.py readback DIAG/API_REVIEW_ATTEMPT4/RESPONSE_TEXT.md <probe> <vpn> <clock label>
```

**判断结果时不只看 READBACK_PASS。** runner v23 会把 `RUNNING_BY_READBACK` 或 `UNRESOLVED` 也包装成 READBACK_PASS。判断依据是：
- `SUMMARY.json` 的 `verified.outcome`：只有 `COMPLETE` 才进入选择和 U；
- 执行驱动的 `reconcile_state`：必须是 `COMMITTED_RELEASED`；
- final check：`target_released` 为 true，`terminal_by_readback` 指向本次 readback，outcome 属于 RELEASE_OUTCOMES。

其他任何情况都不重试，保留现场，向用户报告。

## 5. readback 之后（本地）

1. `verified.selection`：按第 3.4 节机械选择的结果（L、Q、或都不通过）。都不通过时，按登记停止并报告。
2. 有候选时运行 `compute_u_v1.py`（v1 修复后的版本），输入只能是本次 readback 的 ATTEMPT 目录。它输出各个合格的 t_k；final U 等用户的预算决定。
3. 用估算工具 v2 对每个合格的 t_k 给出规模情景，交用户按 stage-2 规则确认一次。
4. 按 `DELEGATED_DECISIONS_V1.md` 中 D1 的要求，用 readback 的实际结果，逐点列出被删学习率的证据。
5. 记入 `WORK_LOG_V1.md`、`EXPERIMENT_TRACKER.md`，并更新记忆。
