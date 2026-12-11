# Step-2 formal chain, package 1: implementation spec (v1)

> 中文摘要：正式执行链第一批代码的说明，供复审。
> - **包含**：
>   - 训练器 v7（C2），详见 `C2_TRAINER7_SPEC_V1.md`；
>   - 产物校验 v7（C3，含记录器缺档判定）；
>   - 批次 E 的判定工具：U 批准、门槛与分类、Q 网格锁定、E-det；
>   - 学习率选择（C8）；
>   - boundary v16、run v16 和 E 专用入口。
> - **不包含**：
>   - 调度器 v18 与暂停终态（C4/C4b）；
>   - 策略工具 v24（C5）；
>   - 正式 gate（boundary v17）与 codec v3；
>   - 证据 readback 动作（C7 的远端部分）；
>   - C9、C10。
>   这些在下一批完成。
> - 所有测试都在服务器上运行，并隐藏 GPU。

Contract `SF-OBS-BOUNDARY-20261026-v1`. Author: Claude Opus 5.5, 2026-11-10 overnight, under the user's overnight delegation. Design: `POST_20261109_STEP2_PREP_V1/FORMAL_GRID_CHAIN_DESIGN_V5.md` and `DELEGATED_DECISIONS_V5.md` (Codex rounds 1–8, the last a PASS). The original texts govern.

## 1. Files

| File | Design item | Role |
|---|---|---|
| `formal_s6_train_v7.py` | C2, C3 (trainer side), E-det timing | trainer v7; see `C2_TRAINER7_SPEC_V1.md` |
| `stabilization_artifacts_v7.py` | C3, C7 (recorder content) | product and failure-record checks for step-2 runs |
| `u_approval_check_v1.py` | section 2.1; D3 entry | U against its approval sources |
| `eng_gates_v1.py` | section 2.3; D3 rules 1–5 and 7 | E gates and result classes |
| `lock_q_grid_v1.py` | section 2.2; D3 rule 6 | Q-a / Q-b lock after the first Q segment |
| `edet_report_v1.py` | section 2.4; D3 E-det | release of two-way parallelism |
| `select_lr_v1.py` | C8; D4 | learning-rate selection per (q, head, codec) |
| `formal_training_boundary_v16.py` | C1 (closure part) | training closure names; formal gate closed |
| `formal_training_run_v16.py` | C2 (run part), C3 (run-written records) | trainer v7, recorder always on, OTHER fields on run-written records |
| `formal_eng_coverage_run_v1.py` | section 2.1 | batch-E entry and gate |
| `run_server_tests_v2.py` | tests | the reviewed uploader v1 imported unchanged, with this folder's suites added |

## 2. Artifacts v7

Artifacts v7 is v6 restricted to the step-2 chain. Every v6 check is kept; the v5/v6 switches are removed, because trainer v7 is the only producer. The changes:
1. **Joint head.** Stage `joint`, head `joint_original`. The identity holds the loaded codec's SHA.
2. **`validate_curve`.** The request must resolve as trainer v7 resolves it: attention named, registered learning rates listed, the learning rate among them. The result must show:
   - the request's attention;
   - no variant and no diagnostic observation;
   - both training timestamps in UTC, in order.
3. **Failure record.** The trainer's record has the v6 keys plus the three v7 keys. The run's own record has the v5 keys plus the three, with class OTHER. `diagnostic_variant` is null and attention is the request's. Every validation in the record must be finite: v7 stops on a non-finite V0 instead of recording it. Class, kind and evidence are checked against the record's own progress:
   - **In-loop NUMERIC kinds** (loss, gradient element, FP64 norm, post-update state):
     - the evidence names update `last_completed_update + 1`, the update in progress;
     - `failure_detail` must agree on update and step phase;
     - the gradient and post-update kinds must list the same tensor rows as `failure_detail`, each with a non-zero non-finite count.
   - **V0 kind**, one of two cases:
     - step 0: update 0, nothing trained, no step-0 ADE;
     - a scheduled validation at `last_completed_update`, whose point is absent from the record.
   - **OTHER kinds** carry no tensors.
4. **`recorder_evidence`.** Checks the recorder files' content against the result or the record. It returns ACCEPTED or EVIDENCE_INCOMPLETE with a reason and never raises on content. Pins and read scope belong to the evidence readback (C7), which is not in this package. The rules:
   - **Before training (setup, FLOPs, step 0).** No step rows. The diagnostics file holds at most the step-0 row (step 0 only) and the failure row, which must agree with the record.
   - **Training.** Required:
     - the step-0 row, matching the result;
     - consecutive step rows, each with 32 batch indices;
     - validations equal to the record's;
     - the failure row last, agreeing with the record.
     Rows may be fewer than `last_completed_update` only for an OTHER failure where the record shows lost rows: an `io_error` kind, or a reported flush error.
   - **COMPLETE, and run-written failures.** Exactly `actual_updates` step rows and no failure row. A run-written record holds no attention or step-0 value, so the finished worker's provenance result is also required.
   - **`TRUNCATED.json`** always means EVIDENCE_INCOMPLETE.
   - **Correction to the design text.** The design's C7 table allowed "one more failing-step row" in the training phase. Trainer v7 writes a step row only after the update has passed its checks, and the recorder buffers rows until a flush, so that row cannot exist. What can happen is fewer rows, after an I/O failure. The rule follows the code.

## 3. Batch-E rule tools

- **`u_approval_check_v1`.**
  - Three paths by `compute_u_v2` status.
  - The status must follow from the output's own lists.
  - Every record names the SHA of the `compute_u` output.
  - On the pending path every listed t_k needs a ruling, and only those.
  - U_UNDETERMINED is always refused.
  - The confirmed U and the plan's U must equal the smallest qualifying t_k within `u_max`.
- **`eng_gates_v1`.**
  - Rules 1–3 for COMPLETE_ACCEPTED runs. The alarm counts pairs whose first point is the 4th evaluation (update U/5) or later; the D3 text reads "from the 4th scheduled evaluation (update U/5) on". Section 3.4's "after 3,840" is a separate rule and is not used here.
  - Rule 4: the reference must have the same q, head, seed and horizon, the grid's top learning rate, and must itself pass. Above 1.5x is CLEARLY_NOT_LEARNING.
  - Rule 5 classes: OOM is the only evidenced infrastructure failure a detached run can show. A disconnect shows up as a transport failure or UNKNOWN.
- **`lock_q_grid_v1`.**
  - Q-b on any accepted stability failure.
  - Q-a only when all six runs are ACCEPTED_PASS.
  - Otherwise UNRESOLVED, with the registered close-out step for each run. When those steps cannot close a run, STOP_REPORT.
  - One evidence reread is allowed per EVIDENCE_INCOMPLETE run.
- **`edet_report_v1`.**
  - Bitwise loss and actual-lr sequences over all 960 updates, and one checkpoint SHA.
  - The pair's throughput is computed on one shared wall-clock window and must be at least 1.2x the single run's.
  - Overlap must be at least 90% of each pair run's own duration.
  - Missing or non-UTC timestamps, or a run that is not doubly accepted, mean 1.
  - Both D3 examples are tests.
- **`select_lr_v1`.**
  - Lowest mean of the three seeds' best V0 ADE.
  - A failed seed excludes its learning rate.
  - A tie goes to the lower learning rate.
  - A missing seed makes the cell wait (PENDING_MISSING_JOBS).
  - `MISSING_REQUIRED_JOBS` is reported but never judges C1.

## 4. Boundary v16, run v16 and the E entry

- **Boundary v16.**
  - Training closure: run v16 and trainer v7 (with trainer v6, which v7 imports).
  - `common_gate` is unchanged.
  - `formal_gate` refuses everything. Formal S6 waits for the step-2 registration, and boundary v17 (C1) will be written against its format.
  - The diagnostic batch keeps boundary v15.
- **Run v16.**
  - Trainer v7.
  - A step-2 S6 request needs the `recorder` block (D5) and must not carry v15's diagnostic block, a variant or diagnostic observation.
  - Run-written failure records add `failure_class` OTHER, `failure_kind` (the same kind order as trainer v7) and `failure_evidence`.
  - The diff against v15 is small and is listed in the self-check.
- **E entry (`formal_eng_coverage_run_v1`).**
  - Builds on the boundary v16 `common_gate`, under `calibration_pilot` with purpose `engineering_coverage_E`, like the diagnostic entry.
  - K freeze check: copied verbatim from the diagnostic entry.
  - E plan pinned by path and SHA; the authorization repeats the SHA.
  - U approval via `u_approval_check_v1`, on pinned bytes.
  - Plan consistency:
    - schema, contract and purpose;
    - branch, segment and attention (L standard, Q qk_rms; E-det is allowed in both branches);
    - grids and run rows.
  - The run must equal its plan row: q, head, learning rate, seed and updates (U, or 960 for E-det), plus the plan's attention and the plan's grid as `registered_learning_rates`.
  - Q1 rows: q full, 1e-3, main arms.
  - Q2a/Q2b: the pinned `lock_q_grid_v1` output must name that segment and its grid, and the plan's main-arm grids must equal it.
  - Output-only and joint runs need the codec-1 completion reference.

## 5. Decisions taken under the delegation

The overnight record holds the user's words; each decision is the best fit for the research, and none drops an obligation.
1. An impossible norm value with finite elements is classed OTHER (`invalid_total_norm`). It is reported, not counted as instability.
2. Run v16 lands with boundary v16. The formal gate becomes boundary v17, after the registration exists.
3. The E alarm follows D3's wording, counting from the 4th evaluation inclusive.
4. E uses the `calibration_pilot` key with its own purpose, as the diagnostic batch did, so the policy tools need no new key.
5. The C7 recorder table follows what the trainer and recorder actually write (section 2, item 4).

## 6. Tests (server, CPU only)

| Suite | File | Content |
|---|---|---|
| trainer7b | `test_trainer7_bitwise_v1.py` | bitwise equality with v6 (formal standard, qk_rms against v6's Q variant, diagnostic L, FP64 fallback); evaluation and timestamps |
| trainer7f | `test_trainer7_fail_v1.py` | request resolution (23 cases); every NUMERIC and OTHER kind; classifier failure |
| artifacts7 | `test_artifacts7_v1.py` | real producer bytes (trainer v7, the real PrefixWriter, the real DiagnosticRecorder): complete raw and joint runs; real failures of each NUMERIC kind and two OTHER kinds; 19 record mutations; the recorder table, including a real I/O failure that loses rows |
| rules | `test_rules_v1.py` | U paths; gates table; low end; classes; Q lock; E-det, including both D3 examples |
| select | `test_select_v1.py` | selection table and refusals |
| engentry | `test_eng_entry_v1.py` | plan checks (4 accepted, 16 refused); Q lock; K evidence; boundary v16 closure and closed formal gate; run v16 failure fields |

The full E gate (controls, policy, request) is walked through the real entry on a policy copy in design test 7. That walk follows the scheduler (stage v18) in package 2.
