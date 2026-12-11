# 诊断批次 readback 清单（v1）

**用途：** 批次 `a4_diagb_task_1109` 结束后，按顺序执行。每个服务器动作之前，先做一次只读 `ps -u thsxw` 探测，并写下检查记录（INSPECTION CLEAR）。动作中途不重试、不清理、不重连；VPN 只在两个动作之间重连（`rasdial NEWSLAB442`，使用已保存凭据）。

- 已有授权：
  - 2026-11-09 夜间委托：复审 PASS 后，upload、launch、readback 直接执行；
  - 用户上午的决定（原话）："同意readback 前必须先停掉两个预热进程并重测时钟"。
- 路径缩写：`DIAG` = `aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261108_DIAG_BATCH_V1`。

## 0. 确认批次已经结束

- 只读查看 `a4_diagb_task_1109/batch/batch_state.json`：没有 PENDING 或 RUNNING；或者批次窗口已结束，`batch_result.json` 已写出。
- 探测中看不到我们的 watchdog、supervisor、调度器和 run-one 进程（`a4_diagb_bundle_1109`）。
- 有任何一条还在运行，就继续等待。readback 不中途打断批次。

## 1. 停止两个页缓存预热进程（服务器动作，先探测）

```
python -I -B DIAG/d0_cache_warm_v1.py stop w0658
python -I -B DIAG/v0_cache_warm_v1.py stop w0728
```

- 各自只向 `warm.pid` 中记录的我们自己的进程发信号；发信号之前，先核对命令行属于预热进程（d0warm/v0warm/timeout）。
- 停止后再探测一次，确认我们的进程已全部消失。执行驱动 v13 遇到我们未知的进程就会停下。

## 2. 重测时钟（新的条目，沿用 `CLOCK_GENERIC_V1/scaleout_clock_remeasure_rb1108a` 的路径）

- 原有条目 `rb1108a` 已于 2026-11-09 09:37Z 失效，需要一个新的条目，例如 `scaleout_clock_remeasure_rb1110a`。
- 步骤与 `rb1108a/CLOCK_EXECUTION_METHOD_V1.json` 相同：
  1. preparer v5（`tools/prepare_reusable_clock_instance_v5.py`，只在本地运行）；
  2. gate v7 init、open；
  3. runner v8 clock-measure：一次 SSH，远端只执行 `date -u +%s.%N`；
  4. gate v7 close；
  5. 验收：安全公式为偏移 − ⌈往返⌉ − 30 ≥ −300；
  6. gate v7 record-result。
- **审批中需要用户在当时确认的字段**（rb1108a 的值仅作参考）：
  - `local_awake_user_confirmed`：本机醒着、不会休眠；
  - `vpn_connected_user_confirmed`；
  - `other_mainline_server_action_running_user_confirmed`：CL107 是否仍在运行；
  - `other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed`：rb1108a 用的是 60；
  - `occupancy_hold_user_guaranteed`，窗口为 `read2-final-20261105-hold`；
  - 共存决定：沿用 `COEXISTENCE_DECISION_V1.json`（`02971533…`）和另一主线的回复（`ba390d26…`）。

## 3. 再次探测，并核对 VPN

- 只读探测，写下检查记录：只应看到另一主线的进程和本次探测链。
- 用 `vpn_record_v2.py begin/finish` 包住一次 `rasdial`，作为 VPN 证据。

## 4. readback

```
python -I -B DIAG/execute_delegated_action_v13.py readback DIAG/API_REVIEW_ATTEMPT4/RESPONSE_TEXT.md <probe> <vpn> <clock label>
```

- 读回上限 512 MiB；每条 run 的诊断文件上限 320 MiB。
- 成功时为 READBACK_PASS，之后 reconcile 释放占用，再做 final check。
- 失败时：不重试，保留现场，向用户报告。

## 5. readback 之后（本地）

1. 查看 `SUMMARY.json` 的 `verified.selection`：第 3.4 节机械选择的结果（L / Q / 都不通过）。
2. 有候选时运行：
   ```
   python -I -B DIAG/compute_u_v1.py <readback ATTEMPT dir> <新的 U 结果文件>
   ```
   它输出合格的 t_k，final U 等待用户的预算决定。
3. 运行：
   ```
   python -I -B POST_20261109_STEP2_PREP_V1/estimate_grid_budget_v1.py <readback ATTEMPT dir> <U> <codec-2 小时数> <新的估算文件>
   ```
   用于 stage-2 规则要求的规模确认。
4. 用 readback 的实际结果核对第 2 步草案（`STEP2_AMENDMENT_DRAFT_V1.md`）中的 D2 检查。
5. 向用户报告，请用户作出第 2 步的各项决定。
6. 把以上内容记入 `WORK_LOG_V1.md`、`EXPERIMENT_TRACKER.md`，并更新记忆。
