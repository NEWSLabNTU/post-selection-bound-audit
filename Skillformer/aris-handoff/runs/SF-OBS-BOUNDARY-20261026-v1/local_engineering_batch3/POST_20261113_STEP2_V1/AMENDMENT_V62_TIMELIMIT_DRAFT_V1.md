# Amendment v6.2 (draft V1, 2026-11-15): time-limit extension for the output_only rows of pre-U calibration batch 1

中文摘要：
- **问题：** 校准批次 1 中 ucal_out_1001 在第 30,321 步（共 38,400 步）撞上单条 5 小时上限，被判 STOP_REPORT（TIME_LIMIT），不是数值失稳。按 v6.1 第 7 条这就是"停下报告"，没有 U。ucal_out_1002、1003 因批次暂停而没有开始。用户 2026-11-15 选了方案 1："方案1"。
- **本修订只做三件事：**
  - 对 output_only 三条，单条上限从 5 小时改为 10 小时：按失败记录里的计时，跑满约需 6.1 小时，预留应对共享 GPU 速度波动的余量；
  - ucal_out_1001 因时限给一次额外尝试。这次尝试不算登记的重试，也不消耗重试次数；
  - 1002、1003 按 v6.1 原有的"未开始则重排"规则重排，只是改用新上限。
  三条都从初始化开始、串行运行。
- **不变：**
  - 门槛与 U 的公式；
  - raw 三条已被接受的结果；
  - 其他失败的处理；
  - 登记的重试规则。
  如果再次撞上时限，STOP_REPORT 即为最终结果，除非用户另作决定。
- **需要披露：** 用户作决定时已看过 raw 三条在 38,400 步一侧的 V0 中位数。
- **实现要改代码：** 6 小时的执行链上限、时限尝试的历史处理、U 工具读取额外尝试，都需要改。这些单独设计、单独复审。

## 1. Facts this amendment rests on
- **Batch:** a4_s2u_ce286e9e_b1, amendment v6.1 2H arm.
- **r1** (2026-11-14T21:36Z) READBACK_PASS, batch_status PAUSED_AFTER_FAILURE. **C7 e1** (2026-11-15T02:24Z) READBACK_PASS.
- **Classes** (eng_gates_v2.classify_calibration on the ledger histories):
  - ucal_raw_1001–1003: CAL_PASS;
  - ucal_out_1001: STOP_REPORT, cause TIME_LIMIT, instability false;
  - ucal_out_1002 and 1003: REQUEUE_UNDER_APPROVAL (NOT_STARTED_PAUSED).
- **ucal_out_1001's accepted failure record:** "training time budget exceeded"; failure_class OTHER; failure_kind time_or_authorization_limit; phase pre_step_check; update 30,321 of 38,400; no numerical failure. The per-run cap was T = 18,000 s.
- **Speed** (the failure record's own timing fields: training_seconds 17,018, job_seconds 17,375, last_completed_update 30,320):
  - 0.561 s per update, so the full 38,400 updates need about 21,550 s of training, plus about 6 min of setup (≈ 6.1 h);
  - the raw rows took about 2.7 h and 1.9 h (the third is similar);
  - output_only also runs the frozen codec decode in every step.
  The user's general per-run cap (2026-11-09) is 6 h.
- **Under v6.1:**
  - item 7 lists the time limit under "stop and report", and compute_u_v4 returns STOPPED_REPORT;
  - the registered retry ("1, infrastructure failures only (OOM, disconnect), never because of results") does not cover time limits.

## 2. Rules (in force only after review and the user's decision; written before any extended run)
1. **Scope.** Only the three output_only rows of calibration batch 1 (ucal_out_1001, 1002, 1003), with the identities registered in v6.1 item 3. The accepted raw rows and their evidence are unchanged and not rerun.
2. **Per-run cap for these rows.** T_out = 36,000 s (10 h); the user's 6 h general cap is relaxed for these three runs only.
   - Basis: the 6.1 h estimate. 10 h leaves a 1.64× margin for the observed spread of shared-GPU speed (raw rows 1.9–2.7 h).
   - The batch window follows the chain's formula with T_out: 3 × (36,000 + 660) + W, W ≥ 14,400 s. The run authorization expiry covers it.
3. **ucal_out_1001: one time-limit extension attempt.**
   - The extension is allowed only because its accepted evidence is a time_or_authorization_limit failure with the message "training time budget exceeded", raised by the pre-step budget check, without any numerical failure.
   - It is a new attempt of the same row and identity, from initialization (no resume), under T_out.
   - It is not the registered infrastructure retry and does not consume it: the row keeps its one registered retry for OOM or disconnect.
   - The time-limited attempt stays in the history and is disclosed. None of its values enter m, g, G or any gate.
4. **ucal_out_1002 and 1003.** These rows are NOT_STARTED and are requeued under approval as v6.1 item 7 already provides. The only change is T_out.
5. **Order and parallelism.** Serial (max_parallel 1), in the order ucal_out_1001, 1002, 1003. Each server action is approved separately. The GPU admission rules are those of the chain.
6. **Outcomes.** The gates (item 6), the metric (item 4) and the decision (item 5) are unchanged.
   - A completed attempt that passes the gates enters the rule.
   - A numerical failure, or a failure of the item-6 gates, is a stability stop under item 7.
   - An OOM or disconnect uses the registered retry under item 7 and the two-tier OOM definition.
   - **A second time limit on any of the three rows is STOP_REPORT, final.** No further extension follows without a new user decision.
7. **Not result-driven.**
   - The extension depends only on the time-limit evidence. It does not depend on any V0 value of ucal_out_1001; its prefix curve was returned but not inspected for this decision.
   - T_out is not tied to any result, and nothing in v6.1 item 9 is relaxed.

## 3. Disclosures
- **What was seen at decision time:**
  - the six stage-1 statuses;
  - ucal_out_1001's failure record;
  - the raw rows' gate results, including the 38,400-side medians of their last five V0 points (0.337 / 0.352 / 0.378).
  These raw values will enter g_raw. The decision concerns only the output_only rows' time cap, and the rule's formula and threshold are unchanged. B and the test split have not been read.
- **Consequences:**
  - U can be computed only after all three output_only rows have accepted results;
  - the calibration batch's total GPU time grows by up to about 30 h;
  - the U decision moves later by about one day.
- **Forward consequence (not decided here):** if the rule gives U = 38,400, output_only rows in batch E and the formal grid would face the same speed. Their per-run cap would then need a decision of its own before E.
- **Precedent:** the 2026-11-10 one-time time-limit exception for the diagnostic batch (v5; reviewed in five rounds, then approved by the user).

## 4. Implementation (separate design and review; listed so the reviewer can judge feasibility)
- **Chain s2 (common v25)** caps a run at RUN_SECONDS_MAX = 6 h. A calibration continuation needs a variant that allows T_out for exactly these three rows and nothing else.
- **The ledger and eng_gates_v2** treat the time-limited attempt as CLOSED, so the row is not requeue-eligible. A pinned extension record, schema skillformer_timelimit_extension_v1, needs to be added. It would bind:
  - the attempt id, the failure record SHA, the failure kind and message;
  - the amendment v6.2 excerpt SHA;
  - the user's decision.
  This mirrors how a tier-B ruling turns a closed attempt into a requeue-eligible one, without changing the registered retry count.
- **compute_u_v4** must read the extension attempt's evidence, and verify that the time-limited attempt carries a valid extension record and contributes no value.
- **build_u_inputs and u_approval_check:** follow the U tool's version.

## 5. Unchanged
- the contract (r2);
- the confirmatory hypotheses, data roles, test split and the access rules for B;
- the U rule (items 1–10) except items 2–6 of section 2 above;
- the registered retry rule and the two-tier OOM definition;
- batch E and the formal grid.
This amendment authorizes no training and no server action.
