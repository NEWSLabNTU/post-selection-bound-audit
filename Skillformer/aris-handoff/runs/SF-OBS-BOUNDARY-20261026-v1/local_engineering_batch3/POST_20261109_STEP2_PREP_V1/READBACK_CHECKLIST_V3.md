# 诊断批次 readback 清单（v3）

- **用途：** 批次 `a4_diagb_task_1109` 结束后，按顺序执行。
- **v3 的修订：** 对应 Codex 第 2 轮复审第 1、6 项。
  - 停止预热进程改用 `warm_stop_v3.py`；
  - U 改用 `compute_u_v2.py`，并写明遇到哪些状态时不冻结 U；
  - 规模估算改用估算工具 v3。
  - v1、v2 都保留不改，作为历史。

**每个独立远端动作（包括第一次 SSH）之前，都要满足：**
1. **授权：**
   - 2026-11-09 夜间委托：复审 PASS 后，upload、launch、readback 直接执行；
   - 用户上午的决定："同意readback 前必须先停掉两个预热进程并重测时钟"。
2. **VPN：**
   - 依次执行 `POST_20261108_STABILIZED_DEPLOY_V1/vpn_record_v2.py begin <label>`、一次提权的、不带参数的 `rasdial`、`finish`，输出中要有一行 NEWSLAB442；
   - 如果隧道失效，只在两个动作之间用 `rasdial NEWSLAB442` 重连（使用已保存的凭据），重连后再做一次这项检查。
3. **新鲜的只读探测：**
   - 用 `readonly_server_probe_v2.py <label>` 探测，并写下 INSPECTION（CLEAR）；
   - 看到不认识的同账号进程就停下，交给用户判断。
4. **动作执行中途：** 不重试、不清理、不重连。

路径缩写：`DIAG` = `aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261108_DIAG_BATCH_V1`。

## 0. 确认批次已经结束（只读）

- `a4_diagb_task_1109/batch/batch_state.json` 里没有 PENDING，也没有 RUNNING；或者窗口已经结束，`batch_result.json` 已经写出。
- 探测中看不到我们的 watchdog、supervisor、调度器和 run-one（`a4_diagb_bundle_1109`）。
- 还有任何一条在运行，就继续等。

## 1. 停止两个预热进程

每个都是独立的服务器动作，动作之前满足前提 1–3。探测必须在 15 分钟以内。

```
python -I -B DIAG/warm_stop_v3.py stop w0658 <probe>
python -I -B DIAG/warm_stop_v3.py stop w0728 <probe>
```

- **不要再用的工具：**
  - `d0_cache_warm_v1.py stop`、`v0_cache_warm_v1.py stop`：v1 的匹配在服务器上实测不起作用；
  - `warm_stop_v2.py`：没有做到先取证，扫描失败时不能停下，KILL 之前也不复核成员（第 2 轮复审第 6 项）。
- **v3 在动手前核对的身份**（都是 2026-11-09 固定下来的值）：
  - warm.pid 与固定的 PID 一致；
  - /proc 起始时钟：w0658 为 30712058，w0728 为 30900220；
  - 进程组 = 会话 = PID；
  - uid 为 1000090；
  - 命令行完全等于 `timeout 259200 /bin/sh <dir>/warm.sh`。

  任何一项不符，都不发信号。
- **v3 的取证与保护：**
  - 探测必须新鲜（不超过 15 分钟）、已完成、只读、CLEAR、SHA 一致，并且能看到该预热进程的 PID；
  - 记录目录在 SSH 之前独占创建，写下 ATTEMPT.json；同一个探测不能用于第二次尝试；
  - 进程扫描失败时（`ps` 失败，或扫描结果里没有扫描者自己），停下，不发信号；
  - 先对整个进程组发 TERM，等待 10 秒；之后只对逐一复核过的组内成员（进程组 = 会话 = PID，uid 是我们的）发 KILL；
  - 成功要同时满足三条：传输退出码为 0；RESULT=STOPPED；第二次 SSH 的独立复扫（按组号和按 warm.sh 路径）为空。
- **2026-11-09 已有的服务器证据：**
  - 单元测试 6 项：`DIAG/SERVER_TESTS/w2023`；
  - 自测 8 项全部符合预期，覆盖：起始时间不符、PID 不符、扫描失败、只核对、TERM 停止加复扫、再次停止、不理 TERM 的进程组经复核后用 KILL 结束加复扫（`DIAG/SERVER_SANITY/warmstop3_selftest_t2023_*`）；
  - 两个真实预热进程的只读核对：IDENTITY_VERIFIED（`warmstop3_check_w0658_*`、`warmstop3_check_w0728_*`）。
- 两个都停完之后，再做一次**独立的只读探测**，确认我们的预热进程及其子进程都已退出。

## 2. 重测时钟（新的条目，例如 `scaleout_clock_remeasure_rb1110a`）

- 先满足前提 1–3。
- 按 `CLOCK_GENERIC_V1/scaleout_clock_remeasure_rb1108a/CLOCK_EXECUTION_METHOD_V1.json` 的步骤：
  1. preparer v5（`tools/prepare_reusable_clock_instance_v5.py`）；
  2. gate v7 init、open；
  3. runner v8：一次 SSH，远端只执行 `date -u +%s.%N`；
  4. gate v7 close；
  5. 验收：偏移 − ⌈往返⌉ − 30 ≥ −300；
  6. gate v7 record-result。
- 审批里需要用户在当时确认的字段：
  - local_awake、vpn_connected；
  - 另一主线是否在运行；
  - 另一主线下一次动作至少在多少分钟之后（rb1108a 为 60）；
  - occupancy_hold（`read2-final-20261105-hold`）；
  - 共存决定（`02971533…`）和另一主线的回复（`ba390d26…`）。
- 时钟条目必须登记为 PASS，并且有效期覆盖 readback。

## 3. readback 专用的前提

在时钟登记之后另做一次，不复用第 1、2 步的证据：
- 新的 VPN 证据；
- 新的只读探测和 INSPECTION（CLEAR）；
- 执行驱动 v13 的 readback 前提：委托、复审 `API_REVIEW_ATTEMPT4`、时钟。

## 4. readback

```
python -I -B DIAG/execute_delegated_action_v13.py readback DIAG/API_REVIEW_ATTEMPT4/RESPONSE_TEXT.md <probe> <vpn> <clock label>
```

**不能只看 READBACK_PASS。** runner v23 会把 `RUNNING_BY_READBACK`、`UNRESOLVED` 也包装成 READBACK_PASS。判断依据是：
- `SUMMARY.json` 的 `verified.outcome`：只有 `COMPLETE` 才进入选择和 U；
- 执行驱动的 `reconcile_state`：必须是 `COMMITTED_RELEASED`；
- final check：`target_released` 为 true，`terminal_by_readback` 指向本次 readback，outcome 属于 RELEASE_OUTCOMES。

出现其他任何情况：不重试，保留现场，向用户报告。

## 5. readback 之后（本地）

1. 看 `verified.selection`，即按第 3.4 节机械选出的结果。L、Q 都不通过时，按登记停止并报告。
2. 有候选时运行：
   ```
   python -I -B DIAG/compute_u_v2.py <本次 readback 的 ATTEMPT 目录> <新的 U 结果文件>
   ```
   它只接受登记的那次 readback（entry `a4_diagb_readback_1109`，计划 SHA `be477b2a…`），而且 outcome 必须为 COMPLETE。
   - 状态为 `COMPUTED_PENDING_STAGE2_BUDGET`：报告各个合格的 t_k；final U 等用户的预算决定。
   - 状态为 `PENDING_RULING_ON_UNDEFINED_RATIO` 或 `U_UNDETERMINED`：**不冻结 U**，向用户报告，等用户裁定。规模情景仍可以照报。
3. 运行估算工具 v3：
   ```
   python -I -B POST_20261109_STEP2_PREP_V1/estimate_grid_budget_v3.py <ATTEMPT 目录> <所选分支 L|Q> <t_k 列表> <codec-2 小时数> <新的输出文件>
   ```
   它按所选分支给出批次 E 和正式网格的情景，交用户按 stage-2 规则确认一次。
4. 按 `DELEGATED_DECISIONS_V2.md` 的 D1，用 readback 的实际结果逐点填写被删学习率的证据。
5. 记入 `WORK_LOG_V1.md` 和 `EXPERIMENT_TRACKER.md`，并更新记忆。
