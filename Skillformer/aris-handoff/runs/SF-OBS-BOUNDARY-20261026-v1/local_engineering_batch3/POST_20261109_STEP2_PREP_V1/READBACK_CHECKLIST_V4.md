# 诊断批次 readback 清单（v4）

- **用途：** 批次 `a4_diagb_task_1109` 结束后，按顺序执行。
- **v4 的修订：** 依据 Codex 第 3 轮复审第 5、6 项：
  - 停止工具改用 `warm_stop_v4.py`；
  - 估算工具改用 v4；
  - V0 预热进程已于 2026-11-09 20:40 停掉，readback 前只需再停 D0 预热进程。
  v3 保留作为历史。
- **v3 的修订：** 对应 Codex 第 2 轮复审第 1、6 项。
  - 停止预热进程改用 `warm_stop_v3.py`；
  - U 改用 `compute_u_v2.py`，并写明遇到哪些状态时不冻结 U；
  - 规模估算改用估算工具 v4。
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

## 1. 停止 D0 预热进程（独立的服务器动作；先完成前提 1–3，并且探测不超过 15 分钟）

- **V0 预热进程（w0728）：** 已于 2026-11-09 20:40（本地）停掉，用户原话："v0停不停由你决定"。
  - 用的是 warm_stop_v3：TERM 当场生效，没有走到 KILL；独立复扫为空；
  - 前后两次探测中，另一主线的 PID 集合没有变化；
  - 记录：`DIAG/SERVER_SANITY/warmstop3_stop_w0728_v0stop_20261109T204052/`。
  - 不需要再停一次。

```
python -I -B DIAG/warm_stop_v4.py stop w0658 <probe>
```

- **不要再用的工具：**
  - `d0_cache_warm_v1.py stop`：匹配不起作用；
  - `warm_stop_v2.py`、`warm_stop_v3.py`：复审第 2、3 轮指出了取证和 KILL 绑定的问题。
- **v4 在动手前核对：**
  - **探测**必须同时满足：
    - 是已审过的探测记录：标签、目录与 INSPECTION 的 `probe_label` 三者一致；
    - 状态为 COMPLETED、退出码 0、只读；
    - 实际执行的命令是已审的探测命令；
    - SHA 三处一致，并且为 CLEAR；
    - 不超过 15 分钟；
    - 能看到 PID 4096789 运行 `.../d0warm_w0658/warm.sh` 的那一行。
  - **一份探测只能用于一个动作：** 在第一次 SSH 之前，独占占用 `SERVER_SANITY/probe_claims/<probe>`。
  - **进程身份**须与 2026-11-09 固定的一致：PID、/proc 起始时钟 30712058、进程组 = 会话 = PID、uid、完整命令行。不符就不发信号。
- **信号与成员：**
  - TERM 之前，组内每个成员的会话、uid 和起始时间都必须合规，并记入快照；
  - TERM 之后，只有两类进程可以 KILL，而且发信号前要再读一次起始时间：
    - 快照里的成员，起始时间仍与快照一致；
    - 快照之后新出现的进程，其父进程是仍然核对得上的快照成员，并且会话、uid、起始时间都合规；
  - 其他进程一律不发信号，结果为 `STILL_PRESENT_UNVERIFIED`，停下报告。
  - 扫描失败或成员过滤失败时，同样停下，不发信号。
- **成功的条件：** 停止那一次 SSH 退出码为 0 且 RESULT=STOPPED；快照成员全部消失；独立复扫的 SSH 退出码为 0 且结果为 EMPTY。只有这时，标签才是 `STOPPED_AND_RESCAN_EMPTY`。
- **服务器证据（2026-11-09）：**
  - 单元测试 6 项：`DIAG/SERVER_TESTS/y2051`；
  - dummy 自测 10 项全部符合预期：起始时间不符、PID 不符、扫描失败、成员过滤失败、只核对、TERM 停止加复扫、再次停止、无法核实时不 KILL 且 dummy 仍在、经核实的 KILL 加复扫、确认走了 KILL 路径（`DIAG/SERVER_SANITY/warmstop4_selftest_t2052_*`）。
- **停止之后：** 另做一次独立的只读探测，确认我们的预热进程和它的子进程都已退出。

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
3. 运行估算工具 v4：
   ```
   python -I -B POST_20261109_STEP2_PREP_V1/estimate_grid_budget_v4.py <ATTEMPT 目录> <所选分支 L|Q> <t_k 列表> <codec-2 小时数> <新的输出文件>
   ```
   它按所选分支给出批次 E 和正式网格的情景，交用户按 stage-2 规则确认一次。
4. 按 `DELEGATED_DECISIONS_V3.md` 的 D1，用 readback 的实际结果逐点填写被删学习率的证据。
5. 记入 `WORK_LOG_V1.md` 和 `EXPERIMENT_TRACKER.md`，并更新记忆。
