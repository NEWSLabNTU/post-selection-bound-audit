# Rerun chain for the diagnostic screen (16 h attempts): design v4

> 中文摘要：针对设计复审第 3 轮（BLOCK，6 项，另有补充 v5.1 的两句措辞）的修订。第 3 轮已确认新 bundle 的执行路径和预算估算两项关闭。本版改动：
> 1. **子进程检查改用单调时钟。**
>    - 放行时刻和两个截止时间，都以服务器的单调时钟传给子进程。
>    - 子进程在读数据、用 GPU 之前，确认两个截止时间都还剩至少 T + 600 s。
>    - 复核时，按调度器实际使用的门槛 T + 660 s 检查记录。
> 2. **退出码 5（迟到拒绝）计入放行次数。** 第 5 次放行以退出码 5 结束时，状态为 NOT_STARTED_SPAWN_LATE，按现行条文归入 (四)。
> 3. **状态核对拆成两部分：**
>    - 调度器状态与 supervisor 的逐条分类分开核对；
>    - 没有任何放行的 NOT_STARTED_DEADLINE 单独规定；
>    - (二) 明确要求诊断文件完整，并允许一致的失败行。
> 4. **预留按整条 run 检查。**
>    - 在 init、open 和执行前都检查，旧序号作废。
>    - LAUNCH_TERMINAL 入账，占用保留到 readback 认证为止。
> 5. **readback 区分 init 和 open。** "传输失败"必须有正面证据，即记录失败阶段。
> 6. **等待者（waiter）不由显存判断。** 只要另一主线有进程，就按"作业或等待者在运行"处理。每个作业都要有针对它的回复，或者用户在批准消息中的逐项确认。
> 7. **补充 v5.1 改正两句：**
>    - 两种"未接触"证明分开写；
>    - 原批次的余量用 T_cap + 600 s 与区间比较。

Author: Claude Opus 5.5, 2026-11-10. It supersedes v3 (`RERUN_CHAIN_DESIGN_V3.md`, `23266175…1d2d`). Reviews: rounds 1–3 in `CODEX_REVIEW_RERUN_DESIGN_ATTEMPT1/` to `ATTEMPT3/`, all BLOCK.

**Authority**
- Time-limit amendment v5, approved by the user at about 10:15 local on 2026-11-10 (`aris-handoff/AMENDMENT_REQUEST.md`, last entry).
- The user's instruction, given in the same message, that operational decisions like these are Claude's to make.
- Addendum v5.1 (§9 of the entry), revised with this design (§9 below).

## 1. Changes

### 1.1 Round 3 (v4)

| Round-3 item | v4 |
|---|---|
| 1 Monotonic child guard | v17r passes the admission stamp, the supervised deadline and the authorization deadline to run-one in the server's monotonic clock. Run-one checks `0 ≤ elapsed ≤ 60` and that both remainders are ≥ T + 600 before any data or GPU access. Re-acceptance checks the recorded remainders against the scheduler's actual threshold, T + 660 (§6, §4.2). |
| 2 Exit 5 on the last admission | Exit 5 counts toward `max_admissions`. If the last allowed admission ends with exit 5, the status is `NOT_STARTED_SPAWN_LATE`, which is class (四) under the current text. Evidence rules and tests are specified (§6, §4.3). |
| 3 Linkage | Scheduler statuses are compared across `batch_state`, `batch_result` and the terminal's scheduler record. The supervisor class is checked against a separate mapping. Zero-admission `NOT_STARTED_DEADLINE` has its own path. Route (二) requires a complete `diagnostics.jsonl` and allows an agreeing `failure` row (§4.3). |
| 4 Reservations | Run-wide exclusivity at init, at open and immediately before SSH; superseded reservations are refused. `LAUNCH_TERMINAL` keeps the occupancy until a readback certifies it (§3.2). |
| 5 Readbacks | Separate init and open conditions. Runner v24 records the failure phase, and only a proven transport failure makes the next readback eligible (§5.2). |
| 6 Waiters | The job-or-waiter flag is true whenever any other-mainline process is present. Each observed job needs job-specific evidence (a reply) or the user's explicit confirmation in the approval message. The quiet question names waiters (§5.3). |
| §9 sentences | The two no-contact proofs are stated separately. The original margin compares T_cap + 600 s with the interval (§9). |

### 1.2 Round 2 (v3, kept)

| Round-2 item | v3 |
|---|---|
| 1 Supervisor v15 had no executable path | A new bundle upload `a4_dr_bundle`. The detached watchdog and its supervisor child execute `a4_dr_bundle/a4_detached_supervisor_v15.py`, and every import comes from that bundle, which is SHA-verified at launch (§2.2). |
| 2 Guard and classifier used different time samples | The admission stamp is taken before spawn and is the guard's sample. The child refuses to start if it begins more than 60 s after the stamp. For the original batch, straddling D bounds are reported as unproved (§6, §4.2). |
| 3 Cutoff evidence needs explicit validation | The classifier checks progress, agreement and the step-0 row itself. It checks that each earlier admission was a pre-training refusal. `overdue_terminated` moves onto the admission in v17r and is attributed by duration for the original batch (§4.3). |
| 4 Unresolved action versus certified terminal | Certified terminals without run evidence go to class (四), as v5 requires. A ledger state table accounts for every entry, and reservations with proof of no server contact are not attempts (§3.2). |
| 5 Readback sequence | Gate v24 enforces r1 → r2 → r3 for the same target and marker, with eligible predecessor outcomes. Each invocation needs its own probe, VPN record and clock measurement, all named in the user's approval (§5.2). |
| 6 Coexistence | Refusal P1 (unrecognised same-account process) is kept from v13. Refusal P2 (other-mainline GPU job without a job-specific coexistence record) is new. A later job is covered by a new reply from the other mainline (§5.3). |
| Estimator | `estimate_budget_v3` keeps v4's end-to-end time E, fixed part F = E − T, U bounds and shared-use terms; only the timing source changes (§8). |

## 2. The `diag_rerun` profile

### 2.1 Profile rules (fixed in code; unchanged from v2 unless stated)

**Separation from the original chain.**
- The v24 chain serves only `diag_rerun`.
- The original batch's readback keeps using the v23 chain and executor v13, unchanged.
- Batch E and the formal batches have their own profiles. They may share only the SSH transport, wire and process helpers, and the scheduler's admission check, process-group ending and bounded logs.

**Code constants**
- Original batch: task entry `a4_diagb_task_1109`. Its launch plan is pinned by SHA `3e379c2d164f4646c7f43d7ae50fe1cfb7ffcf9f5eabce7c20595c7811ad0ff4`, and its upload plan by `5b05f76e14bc5985617f9fb9ab985083413717806847f919b05f64c12379509c`.
- Eligible runs: the 12 L/Q IDs, in the fixed order of amendment §3.4. The six B runs are refused.
- Cap: `limits.seconds = 57600`, required in the request, the policy and the manifest. Every other limit equals the original `RUN_LIMITS`.
- Scheduler: `max_parallel = 1`, `max_admissions = 5`, `poll_seconds = 60`. Exactly one run per spec.
- Closure: the v23 `REVIEWED` map, unchanged. Purpose: `A4_stabilization_diagnostic_batch`.
- Entry names (§3.2):
  - bundle `a4_dr_bundle`;
  - task `a4_dr_<run_id>`, or for a later reservation `a4_dr_<run_id>_k2`, `_k3`;
  - readbacks `<task entry>_r1`, `_r2`, `_r3`.
  - Any other name is refused. The longest name, `a4_dr_lraw1001_k3_r3`, has 20 characters.

**Diff against the original (exact).** For run R, common v24 loads `request_R.json`, `policy_R.json` and `task_spec.json` from the original launch plan's payload, which is pinned by the constant above.

| File | Allowed differences | Everything else |
|---|---|---|
| `request_R.json` | `limits.seconds`: 21,600 → 57,600; `attempt_id`: `a4_dr_<entry suffix>`; `output_dir`: new task root `runs/R/training`; in `model_sources`, each `path` changes its prefix from the original bundle root to the new one, with the SHA unchanged | equal as parsed JSON |
| `policy_R.json` | `calibration_pilot.limits.seconds`, `calibration_pilot.request_sha256`, `calibration_pilot.expires_at` | equal as parsed JSON |
| `task_spec.json` | `schema` and `stage` (`diag_rerun`); `runs` = the one row of R; `run_heads`; `batch_output_dir`; `max_parallel` = 1; `module_root`, `plan.path` and each `shared[*].path` change their prefix from the original bundle root to the new one, with the SHAs unchanged | equal as parsed JSON, including `module_sha256`, `predecessor`, `reuse_conditions`, `a4_reuse_registration`, `max_admissions` and `poll_seconds` |

### 2.2 The new bundle and the detached execution path (round-2 item 1)

**Contents.** `a4_dr_bundle` holds exactly the 43 file names of the original upload plan, with the same bytes, with two replacements:

| Removed | Added | Why |
|---|---|---|
| `a4_detached_supervisor_v14.py` | `a4_detached_supervisor_v15.py` | dispatches `diag_rerun`; writes `training_dir_present` |
| `a4_remote_stage_v17.py` | `a4_remote_stage_v17r.py` | single-run scheduler with the guard and records of §6 |

- Common v24 pins the two new files' SHAs as reviewed constants.
- It refuses an upload plan whose file set is not exactly this set.
- The bundle is about 0.6 MB; the original upload took under two minutes.

**Which file runs.**
1. **Launch.** Remote v16's launch runs in the SSH payload; the runner ships the v16 and v15 sources in memory, as v23 does. Before it writes `launch.json`, it calls `verify_files(bundle, bundle_files)`, which checks every one of the 43 bundle files against the plan's SHAs. It then starts the watchdog with exactly:

   `REMOTE_PYTHON -I -B <a4_dr_bundle>/a4_detached_supervisor_v15.py watchdog <task root> <launch sha>`

   That is the same argument shape as v15; only the file name and bundle root differ.
2. **Watchdog and supervisor.** The watchdog starts its supervisor child from `Path(__file__)`, the same file. Supervisor v15 inserts its own directory, the bundle root, at the front of `sys.path`, as v14 does. All its imports therefore resolve to bundle files whose bytes were just verified:
   - `a4_detached_process_v3`;
   - `a4_detached_supervisor_scan_v1`;
   - `a4_action_remote_v7`;
   - `stabilization_artifacts_v6`;
   - `a4_action_wire_v3`.

   `-I` keeps out the user site and `PYTHONPATH`.
3. **Stage.** For `diag_rerun`, the supervisor runs `<a4_dr_bundle>/a4_remote_stage_v17r.py batch --spec <task root>/task_spec.json …`. The stage puts the same bundle on `sys.path` for the training closure (`load_closure`).
4. **Launch receipt.** The receipt records `verified_files` for all 43 files, so accept v15 can prove which supervisor and stage bytes ran.

**Write scope.**
- The upload writes only the new bundle root.
- The launch writes only the task root `a4_dr_<run_id>[_k<j>]`.
- Both are named in the user's approval (§5.1).

**Tests** (server, CPU, our own test directory, no GPU). Remote v16 verifies the bundle before it creates the task root.
- **(a) Positive.** A test copy of `a4_dr_bundle`, then remote v16's real launch function with a synthetic one-run spec whose run-one stub ends at once.
  - While it runs, the test finds the real watchdog, supervisor and stage processes through the marker and reads their `/proc/<pid>/cmdline`.
  - The watchdog and the supervisor must both name `a4_detached_supervisor_v15.py` in the test bundle, and the stage must name `a4_remote_stage_v17r.py` in the same bundle.
  - A terminal envelope must be produced. A fast stub may yield `LAUNCH_TERMINAL` at the handshake; the test then completes through a readback (§3.2).
- **(b) Negative: old supervisor.** The same with a test copy of the old bundle, which holds supervisor v14. The launch must refuse `diag_rerun` before any task-root write and before any spawn: the task root must not exist, and no process may carry the marker.
- **(c) Negative: one changed byte.** One changed byte in a bundle file must refuse the launch, with the same two checks.

## 3. Ordered single-run actions and the ledger

### 3.1 `amended_state_v1`

The tool runs before every action.
- **Inputs:**
  - the original accepted readback;
  - every rerun entry in the policy, with its records.
- **Method:** it classifies the attempts (§4), applies amendment §4 (run states, candidate states, selection table), and accounts for every ledger entry (§3.2).

**Outputs (exactly one):**

| Output | When |
|---|---|
| `NEXT_ATTEMPT(R, k)` | R is the first run, in the fixed order, of the candidate being decided that is pending with no server attempt. The candidate being decided is L while L is pending, and Q only after L is out. k is the next free reservation index (1–3). |
| `AWAIT_READBACK(entry, i)` | R has an active launch, and readback i is eligible (§5.2). |
| `SELECT_L` / `SELECT_Q` | with the handoff of amendment §5.2 |
| `STOP_3_4_3` | both candidates out |
| `STOPPED_EXHAUSTED` | L stopped, or L out and Q stopped; reported to the user |
| `REPORT_USER(entry, reason)` | an active launch with no eligible readback left; a fourth reservation would be needed; any entry in a state outside the table in §3.2; or an original-batch run in the admission gap or with an unproved margin (§4.4) |

**Launch preconditions** (gate v24 and executor v14; a failed check refuses before init):
1. The manifest names R and k, and the pinned `amended_state` output says `NEXT_ATTEMPT(R, k)`.
2. That output's recorded policy SHA equals the policy SHA the executor reads at precheck.
3. The original readback `a4_diagb_readback_1109` has completed with outcome `COMPLETE` (BATCH_TERMINAL), and the original task's occupancy is released.
4. No occupancy is active. This is the existing conflict rule.
5. The bundle upload `a4_dr_bundle` has status PASS.

### 3.2 Ledger state table and reservations (round-2 item 4, round-3 item 4)

Every policy entry whose name matches the profile's task pattern is in exactly one state. Otherwise the output is `REPORT_USER`.

| State | Policy evidence | Effect on R |
|---|---|---|
| `RESERVED_NO_SSH` | **Proof A: no SSH contact.** Either `LOCKED_NOT_STARTED` with `attempts_started = 0` and no runner record; or `NOT_RUN_NO_RETRY` whose audited close proved the runner record was never created (the runner creates it before any SSH). Gate v24 then sets the occupancy to `RELEASED_NOT_RUN`. | not an attempt; the next reservation is allowed |
| `REFUSED_BEFORE_SPAWN` | **Proof B: verified pre-spawn refusal from the server.** Launch result `LAUNCH_REFUSED` with the remote never-started proof (task root absent, no marker child spawned) and occupancy `RELEASED_NEVER_STARTED` (existing v23 path). | not an attempt; the next reservation is allowed |
| `IN_PROGRESS` | `OPEN_ONCE` or `CLOSED_PENDING_RESULT` | no new action until recorded |
| `LAUNCH_ACTIVE` | recorded launch with result `LAUNCHED`, `LAUNCH_TERMINAL`, `LAUNCH_UNKNOWN` or `UNKNOWN_NO_RETRY`, and occupancy in {LAUNCHED, LAUNCH_UNKNOWN, RUNNING_BY_READBACK} | the attempt is in progress and R is pending; `AWAIT_READBACK` or `REPORT_USER` |
| `TERMINAL_BATCH` | occupancy RELEASED by an accepted readback with outcome `COMPLETE` | classify R (§4) |
| `TERMINAL_CERTIFIED_NO_RUN_EVIDENCE` | occupancy RELEASED with `WATCHDOG_KILLED`, `FAILED` or `CHILD_HARD_KILLED` (authenticated terminal, zero census) | class (四) |

**`LAUNCH_TERMINAL`.** A fast child can reach a terminal state during the launch handshake (remote `launch_ack`).
- Gate v24 records that launch result but keeps the occupancy at `LAUNCH_UNKNOWN`. Only an accepted readback can release it.
- The launch acknowledgement is never used as terminal evidence.

**Reservation rules.** Gate v24 enforces them run-wide at init and at open, and runner v24 enforces them again immediately before SSH. Each check re-reads the policy.
1. R has no entry in `LAUNCH_ACTIVE`, `TERMINAL_BATCH` or `TERMINAL_CERTIFIED_NO_RUN_EVIDENCE`. Such an entry means R has had its extra attempt.
2. No other reservation of R is in `IN_PROGRESS`.
3. The reservation's index k is the highest index that exists for R, and every lower index is in `RESERVED_NO_SSH` or `REFUSED_BEFORE_SPAWN`.
   - A lower-index reservation is superseded once a higher one exists.
   - Its open is refused, and runner v24 refuses it before SSH. So a locked `_k1` can never run after `_k2` has been created.
4. k ≤ 3.

## 4. Evidence contract for `classify_attempt_v1`

### 4.1 Re-verification (unchanged from v2)

1. **Record and policy.**
   - The local record has `SUMMARY.json` status `READBACK_PASS`, the SHA of `stdout.bin` equals the summary's, and `stderr.bin` is empty.
   - The policy readback entry is closed with a matching `readback_result`.
   - The target is reconciled with the same outcome.
2. **Re-acceptance.** The chain's reviewed acceptor (accept v14 for the original batch, accept v15 for the reruns) re-runs `verify_wire` over the saved `stdout.bin`, with the pinned task plan, readback plan and launch SHA.
   - Its outcome must equal the recorded one.
   - Every artifact must equal the bytes under `RETURNED/`.
3. **Outcome.** `COMPLETE` (BATCH_TERMINAL) goes to §4.2–4.4. A certified terminal without run evidence goes to class (四) (§3.2). Non-terminal outcomes never reach the classifier.

### 4.2 Operands

All instants are server UTC.

| Operand | Source | Binding and rule |
|---|---|---|
| Final admission n | `batch/batch_state.json` → `runs[R].admissions` | file SHA = terminal `batch_state_sha256`; linkage in §4.3 |
| Admission start (for T_cap) | Original: `admissions[n].started_at_utc` (v17 stamps it after `Popen`). Rerun: `admissions[n].started_at_utc`, which v17r stamps before spawn as the guard's own sample (§6) | T_cap = start + T |
| Admission end | `admissions[n].finished_at_utc` | §2.C window [T_cap, T_cap + 600 s] |
| Stderr | `child_a<n>_stderr.bin` | terminal `child_logs` pin |
| Training files | `training/…` | terminal `files` pins |
| T | `request_R.json` `limits.seconds` | plan payload pin |
| Authorization expiry | `policy_R.json` `calibration_pilot.expires_at` | plan payload pin |
| Supervised deadline D | Original: launch receipt `server_started_at` S and `timeouts.inner` I, so D ∈ [S + I − 300, S + I]. Rerun: `batch_state.json` `supervised_deadline_utc`, which must lie in that interval | see the margin rule below |
| Guard record (rerun) | `admissions[m].guard`: `sampled_at_utc` (= `started_at_utc`), `sampled_monotonic`, `supervised_deadline_monotonic`, `supervised_deadline_utc`, `auth_expires_at`, `auth_deadline_monotonic` (the expiry converted at the stamp), `remaining_supervised_s`, `remaining_auth_s`, `required_s` | `required_s` must equal T + 660. The classifier recomputes both remainders from the recorded instants, in UTC and in monotonic time; they must agree within 1 s, and each must be ≥ T + 660, the scheduler's actual threshold. A record below T + 660 could not have passed the guard, so it is class (四) even if it meets the 600 s of §2.C. |
| Overdue | Rerun: `admissions[m].overdue_terminated`. Original: run-level flag, attributed by §4.3 | |
| `training/` absent | Rerun: terminal `training_dir_present`. Original: unavailable | |

**Margin rule for §2.C** (the T_cap + 600 s ≤ D part):
- **Original batch:** D lies in [S + I − 300, S + I]. Compare T_cap + 600 s with that interval:

  | Condition | Result |
  |---|---|
  | T_cap + 600 ≤ S + I − 300 (below the interval) | margin certified |
  | T_cap + 600 > S + I (above the interval) | margin proved too short: class (四) |
  | S + I − 300 < T_cap + 600 ≤ S + I (inside the interval) | margin unproved: class (四), with the reason `MARGIN_UNPROVED` and `REPORT_USER` before the classification is used |

- **Rerun:** the recorded `supervised_deadline_utc` is used directly. It is valid only within the receipt interval; outside it, class (四).
- **Authorization expiry:** compared directly in both chains, since it is a recorded instant.

### 4.3 Explicit checks before any exception class (round-2 item 3, round-3 items 2–3)

Accept v14 can pass a BATCH_TERMINAL envelope while a run's failure evidence is marked `FAILURE_PREFIX_EVIDENCE_INVALID`, or while an `UNKNOWN` run's files have only been matched against their pins. The classifier therefore re-parses the authenticated bytes itself. Any parse or check failure means the evidence is missing for that purpose.

**Status consistency: two separate fields.**
- **Scheduler status.** `runs[R].status` must be identical in `batch_state.json`, `batch_result.json` and the terminal's `details.scheduler.runs[R]`.
- **Supervisor class.** `details.runs[R].status` must be allowed for that scheduler status:

  | Scheduler status | Allowed supervisor class |
  |---|---|
  | `CHILD_EXIT0` | `COMPLETE` |
  | `CHILD_FAILED` | `FAILED` (failure record present) or `UNKNOWN` |
  | `TERMINATED_AT_BATCH_DEADLINE` | `FAILED` or `UNKNOWN` |
  | `NOT_STARTED_GPU` | `NOT_STARTED_GPU` |
  | `NOT_STARTED_DEADLINE` | `NOT_STARTED_DEADLINE` |
  | `NOT_STARTED_SPAWN_LATE` (rerun only) | `NOT_STARTED_SPAWN_LATE` |

  Any other pairing is class (四). That includes `CHILD_EXIT0` with `UNKNOWN`, and a not-started status with `UNKNOWN` (which means `training/` was present).

**Zero-admission path.** `NOT_STARTED_DEADLINE` with `admissions = []` is class (三) directly; there is no row n to link. It requires:
- the supervisor recorded no run directory (v14 asserts that a run without a directory has no files);
- there are no child logs and no `gpu_checks_a*`.

**Final-admission linkage (n ≥ 1).** All of the following must hold, or the result is class (四):
- the admissions are numbered 1…n with no gaps, and n ≤ `max_admissions`;
- row n has `finished_at_utc`, and its `exit_code` equals `runs[R].exit_code`;
- the pinned child logs are exactly `child_a1…an_std{out,err}.bin`, and `gpu_checks_a<m>` exists only for m ≤ n;
- `training/` belongs to admission n, since the scheduler readmits only when `training/` is absent;
- every earlier admission m < n ended as a verified pre-training refusal, of one of two kinds:
  - **GPU refusal:** `exit_code` 3; the last stdout line is the JSON `INSUFFICIENT_GPU_MEMORY_DO_NOT_START` refusal; `gpu_checks_a<m>` holds an observation with decision `INSUFFICIENT` or `UNKNOWN` (the v14 `admission_decision` rule).
  - **Late-spawn refusal (rerun only):** `exit_code` 5; the last stdout line is the JSON `SPAWN_LATE_REFUSED_BEFORE_TRAINING` record, whose measured values fail one of the §6 entry checks; no `gpu_checks_a<m>` directory exists.

**Not-started statuses.** In all three, `training/` must be absent.

| Status | Evidence | Class |
|---|---|---|
| `NOT_STARTED_GPU` | admission n is a verified GPU refusal, and n = `max_admissions` | (三) |
| `NOT_STARTED_DEADLINE` (n ≥ 1) | admission n is a verified pre-training refusal of either kind, followed by a guard refusal (rerun: the state records the failing guard sample) or, in the original batch, by v17's deadline rule | (三) |
| `NOT_STARTED_SPAWN_LATE` (rerun only) | admission n is a verified late-spawn refusal, and n = `max_admissions` | (四) |

`NOT_STARTED_SPAWN_LATE` is class (四) because the run was refused neither by a verified GPU check nor by the deadline, so the current amendment text puts it there. Treating it as (三) would need a separate user decision, which is not proposed; §6 explains why the case is remote.

**Progress.** `training/diagnostics/steps.jsonl` must satisfy all of the following:
- it is UTF-8, and every line is one JSON object of the recorder's step schema (`formal_s6_diag_record_v1`);
- the file ends with a newline (otherwise "无法确定");
- the updates are exactly 1, 2, …, N_s with no gap or repeat;
- `TRUNCATED.json` is absent.

Only then may route (ii) use N_s + 50 < 19,200.

**Agreement (G).** If the failure record exists, it must agree with every `failure` row in `diagnostics.jsonl` in `error`, `phase` and `last_completed_update`. No step, diagnostic, validation or curve update may exceed the failure record's `last_completed_update`.

**Route (二): training never started.** All of the following must hold:
- `diagnostics.jsonl` is present and parses completely: UTF-8, every line one JSON object, and a final newline;
- `TRUNCATED.json` is absent;
- there is no row with update 0 (no step-0 row), no step rows (`steps.jsonl` absent or empty), no periodic, anomaly or validation rows, and no prefix curve;
- the only rows allowed are `kind = failure` rows, and each must agree (G) with the failure record:
  - error exactly "training time budget exceeded";
  - phase `setup`, `flops_measurement` or `step0_evaluation`;
  - the same `last_completed_update`.

  The trainer writes this row even when step-0 evaluation never completes.
- Directory absence can also establish route (二), for reruns only: `training_dir_present = false` (§4.2). It is unavailable for the original batch.

**D1–D4.** These are checked on the same parsed bytes.
- When a definitive failure (D) and missing evidence ((四)) both apply, the report names both.
- Both mean "确定失败" for amendment §4.

**Overdue attribution.**
- **Rerun:** only `admissions[n].overdue_terminated` counts.
- **Original batch:** v17 writes the flag at run level. It counts for admission n only if every earlier admission ran for less than T + 120 s − 60 s, measured as `finished_at_utc − started_at_utc`. Otherwise the overdue route is not used; the stderr line and the failure record remain available as termination evidence.

### 4.4 Original-batch edge cases

- **Admission gap.** A run admitted with T + 120 s to T + 600 s left fails §2.C even if its own cap ended it. The result is class (四) under the v5 rule, followed by `REPORT_USER` before the result is used.
- **Unproved margin** (§4.2). The result is class (四), labelled `MARGIN_UNPROVED`, followed by `REPORT_USER`.

## 5. Approval, readbacks and coexistence

### 5.1 One user approval per rerun (structure unchanged from v2)

`RERUN_APPROVAL.json` must exist before init. It holds:
- `request_verbatim`: the message Claude sent. It names:
  - the run and k;
  - the manifest SHA;
  - the upload plan SHA (first rerun only), the launch plan SHA and the three readback plan SHAs;
  - each preparatory read-only step per invocation: one probe, one VPN check and one clock measurement;
  - the write scopes (bundle root, task root);
  - the signal, unknown-process, storage and batch-evidence scopes, word for word;
  - the other-mainline jobs the preparation probe saw, and for each job not covered by a job-specific record, the confirmation question of §5.3.
- `user_reply_verbatim`: the user's explicit reply.
- the quiet question and answer, when refreshed.
- the pin of the per-action review PASS (Codex relay or API reviewer gpt-6-astra xhigh with the ARIS prompt; the reviewer's identity is recorded).

**Validity.** The approval is valid from the reply until that rerun's terminal acceptance, and for at most 7 days. Each executor invocation assembles its own approval document with an expiry inside that validity and inside the quiet window. The executor's factual sentences go in a separate field, not in the user's words. Earlier delegation texts are never used.

### 5.2 Readback sequence and per-invocation evidence (round-2 item 5, round-3 item 5)

Readback entries are `<task>_r1`, `_r2` and `_r3`. Gate v24 checks the following, re-reading the policy each time:

| Step | Conditions |
|---|---|
| init of `_r<i>` | The target is the launch entry with the same prefix: its plan equals the readback plan's `target_plan`, its marker is the one recorded at launch, and its occupancy is active. Entries `_r<i>` … `_r3` are all absent. For i ≥ 2, the predecessor rule holds. |
| open of `_r<i>` | Entry `_r<i>` exists and is `LOCKED_NOT_STARTED` with `attempts_started = 0` and no runner record. Entries `_r<i+1>` … `_r3` are absent. The target conditions and, for i ≥ 2, the predecessor rule still hold. |
| runner, before SSH | the same as open |

**Predecessor rule (i ≥ 2).** `_r<i−1>` exists, is closed (`execution_forbidden`, no active action, `completed_action = task-readback`), has the same target entry and marker, and has an eligible recorded result:
- `READBACK_PASS` with outcome `RUNNING_BY_READBACK` or `UNRESOLVED`; or
- `READBACK_FAILED` with `failure_phase = transport`.

**Failure phase (runner v24).** Every `READBACK_FAILED` summary records exactly one phase:
- `transport`: the SSH process failed (non-zero exit, timeout, or stderr output) before any returned bytes were parsed;
- `validation`: SSH returned, but the receipt, envelope or artifacts did not verify;
- `writeback`: the wire verified, but a local write or read-back of the evidence failed.

Only `transport` is eligible. `validation` and `writeback` lead to `REPORT_USER`: they indicate a contradiction or a local fault that another readback would not explain. A missing summary (`UNKNOWN_NO_RETRY`) also leads to `REPORT_USER`.

**After the sequence.**
- After a terminal outcome the target is released, so no further readback can be initialised.
- After `_r3` without a terminal acceptance, the output is `REPORT_USER`, and the active occupancy blocks every launch.

**Per invocation** (upload, launch, each readback):
- a fresh single-use probe;
- a VPN record;
- a clock measurement taken for this invocation, single-use and recorded with its label;
- the approval-window, quiet-window and freshness checks of v13 at init, at open and in the runner.

All three read-only steps are named in the user's approval (§5.1).

**Tests.**
- A real transport error (an injected SSH process that exits 255 before any output) must make `_r2` eligible.
- An invalid returned envelope (one receipt byte changed) must not.
- A local write failure must not.

**Timing (operational).** Claude runs `_r1` when the read-only monitor shows the batch terminal, or when the window's end has passed. It runs `_r2` and `_r3` only after a further monitor check.

### 5.3 Coexistence, waiters and preflight refusals (round-2 item 6, round-3 item 6)

GPU memory use cannot show whether a process is a waiter: an idle waiter can hold no GPU memory and still be poised to launch. So the design no longer derives any coexistence fact from `===APPS` alone.

**Preflight refusals.** These come before init, so the attempt is not used.
- **P1 (kept from v13).** The probe shows a same-account process that is none of:
  - this probe's own chain;
  - an allowed system or user-session process (v13 `ALLOWED`);
  - an other-mainline process, whose command line is under `/mnt/disk1/thsxw/unitraj_av2_v1`.

  The cleanup rule of keeping four fields never substitutes for this refusal.
- **P2 (revised).** The probe shows an other-mainline process whose job is not covered (below). This applies whether or not the process holds GPU memory.

**Job of a process.** The path segment `code/task_<JOB>/` or `configs/task_<JOB>/` in its command line. Processes without such a segment, such as a data rsync under `data/`, form the job `unidentified:<executable name>`.

**Coverage.** Each observed job needs one of the following:
1. **Job-specific evidence:** a coexistence record that names the job and binds the other mainline's reply about it, relayed by the user and saved verbatim.
   - Covered today: `task_CL107_formal_v3`, by `OTHER_MAINLINE_COEXISTENCE_DECISION_V3.json` and the CL107 reply.
   - A later job J needs `OTHER_MAINLINE_COEXISTENCE_<J>_V1.json` with its own reply.
2. **The user's explicit confirmation in this rerun's approval message.**
   - The request text lists every job the preparation probe saw, with its PIDs, its GPU MiB and whether option 1 covers it.
   - For each uncovered job, it asks the user to confirm one of two things: that the job is not a GPU job or waiter that will start GPU work within the action's window, or that it may share the GPU under the 11-09 bottom line.
   - The user's reply covers exactly the listed jobs.

At execution, the executor's own probe may show only jobs covered by option 1, or listed and confirmed under option 2. Any new job refuses the invocation, and a new approval is needed.

**Approval fields.**
- `other_mainline_server_action_running` is true when any other-mainline process is present.
- `other_mainline_gpu_job_or_waiter_running` is also true whenever any other-mainline process is present, since any of them may be a GPU job or a waiter. The coexistence fields then bind the coverage of every observed job: the job-specific records of option 1 and the confirmed list of option 2.
- Both are false only when the probe shows no other-mainline process at all.

**Quiet window.** When refreshed, the quiet question names waiters explicitly: "另一主线在接下来多长时间内不会启动新的 preflight 或 launch，也没有等待上卡的进程（已在运行、并已列出的作业继续运行不算）？"

**Free GPU memory.** The launch also requires at least 10,240 MiB free at the probe.

No other-mainline process is ever signalled.

## 6. Admission guard and window (round-2 item 2, round-3 items 1–2)

**Stamp-then-spawn (stage v17r).** At each admission, including readmissions:
1. **Stamp.** Take the stamp t_s: `time.monotonic()` and `datetime.now(timezone.utc)`, read back to back.
2. **Guard on that sample, with T = 57,600:**
   - `D_mono − t_s.mono ≥ T + 660`, where `D_mono` is the supervised deadline the supervisor passed, in monotonic time;
   - `D_utc − t_s.utc ≥ T + 660`, where `D_utc` is `supervised_deadline_utc`, written once at start;
   - `expiry − t_s.utc ≥ T + 660`, where `expiry` is the run's authorization expiry.

   If any of them fails, v17r admits nothing more. The run becomes `NOT_STARTED_DEADLINE`, and the state records the failing sample.
3. **Record.** Compute `A_mono = t_s.mono + (expiry − t_s.utc)`, the expiry in the monotonic domain at the stamp. Record the admission row: `started_at_utc = t_s.utc`, `started_monotonic = t_s.mono`, and the guard fields of §4.2.
4. **Spawn.** Start run-one with `--admitted-monotonic t_s.mono`, `--supervised-deadline-monotonic D_mono` and `--auth-deadline-monotonic A_mono`. Linux's `CLOCK_MONOTONIC`, which `time.monotonic()` reads, is system-wide, so parent and child share the clock domain.
5. **Run-one entry check.** These are run-one's first statements after `load_closure`, before any data, GPU or `training/` access. With `now = time.monotonic()`:
   - `0 ≤ now − admitted ≤ 60`;
   - `D_mono − now ≥ T + 600` and `A_mono − now ≥ T + 600`;
   - the existing wall-clock authorization check (`check_budget`) also runs.

   If any check fails, run-one prints one JSON line, `{"status": "SPAWN_LATE_REFUSED_BEFORE_TRAINING", "elapsed_s": …, "remaining_supervised_s": …, "remaining_auth_s": …}`, and exits with code 5, having written nothing else.
6. **Deadline.** Run-one's own deadline is `min(started + T, A_mono, D_mono)` in the monotonic domain. With the guard, `started + T` binds.

**Exit 5 within the action.**
- Exit 5 with `training/` absent is readmitted like exit 3, under a fresh guard. It **counts toward `max_admissions` = 5**, as every admission does in v17.
- If the last allowed admission ends with exit 5, the run's status is `NOT_STARTED_SPAWN_LATE` (evidence: §4.3). Under the current amendment text that is class (四), not (三).
- **Why this case is remote.** A spawn normally takes 1–3 s: interpreter start plus the closure pins. Reaching this status needs the fifth admission to start more than 60 s late, after four earlier admissions all ended as refusals. It is disclosed as a residual risk; changing its class would need a user decision.

**Why this closes round-3 items 1 and 2.**
- **One sample, the real threshold.** The guard and the classifier use the same instant, `started_at_utc`. The classifier checks the recorded remainders against T + 660, the threshold actually applied.
- **Monotonic checks.** The child's lateness check and its deadline checks are monotonic, so a wall-clock step cannot let a late child through. The wall-clock expiry check remains as an extra condition.
- **End window.** The child starts within 60 s of t_s, so its end lies in [T_cap, T_cap + 197 s], inside [T_cap, T_cap + 600 s], and before D − 463 s.

**Window (unchanged).**
- W = 24 h by default, never below 4 h; `action_seconds` = W + T + 660, plus transport margins.
- The authorization and the quiet window cover the whole action.
- The first rerun approval refreshes the quiet confirmation, since the current one ends at 2026-11-12T10:15Z.

**Tests.** Each case runs through terminal acceptance by accept v15 and classification.

| Admission sequence or injection | Expected |
|---|---|
| five exit-5 refusals | `NOT_STARTED_SPAWN_LATE`, class (四) |
| mixed 3, 5, 3, 5, 3 | `NOT_STARTED_GPU`, class (三) |
| 5, 5, then a guard refusal | `NOT_STARTED_DEADLINE`, class (三) |
| 3, 5, then a started run that ends at its cap | linkage valid; class (一) if the other conditions hold |
| child started 61 s late (injected delay) | exit 5 |
| child's wall clock stepped back 120 s (injected) | the monotonic check still refuses a late child |

## 7. Supervisor v15, remote v16 and accept v15 (summary)

**Supervisor v15**
- Supports only `diag_rerun`.
- Takes the run count from the spec, which must be 1.
- Runs `a4_remote_stage_v17r.py` from its own bundle.
- Adds `training_dir_present` (`lstat`) to each run's class.
- Treats `NOT_STARTED_SPAWN_LATE` like the other not-started statuses, with no `training/`.
- Otherwise it is v14.

**Remote v16**
- Launches only `diag_rerun`, and starts the watchdog from `a4_detached_supervisor_v15.py` in the bundle.
- Its readback collects the same files as v15.
- Otherwise it is v15.

**Accept v15**
- Keeps every v14 check:
  - exact run-set equality across manifest, spec, scheduler result, terminal and returned evidence;
  - the completion, provenance, checkpoint and recorder checks;
  - the watchdog and supervisor clearance;
  - the zero census before release.
- Validates the new state fields, the per-admission overdue flag and `training_dir_present`.
- Accepts the not-started statuses with the evidence of §4.3, including exit-5 admissions and `NOT_STARTED_SPAWN_LATE`. The v14 GPU-observation requirement applies to exit-3 admissions only.
- Never treats a `LAUNCH_TERMINAL` acknowledgement as terminal evidence.
- Computes no §3.4 selection.

## 8. Carried-forward checks and downstream handoff

**Gate and runner v24.**
- They keep every v23 check: exact upload receipt (now `a4_dr_bundle`'s), accepted D0/V0 stores, codec-1 predecessor, distinct owned roots, writer and return caps, single-use probe and VPN evidence, clock conversion, projected expiry, and locked target/marker binding.
- New in v24:
  - the profile rules (§2);
  - the reservation and readback sequence rules (§3.2, §5.2);
  - the `RELEASED_NOT_RUN` fix;
  - job-scoped coexistence fields (§5.3).
- The runner ships remote v16 and supervisor v15 in the SSH payload, and pins the bundle bytes the detached process runs.

**Downstream handoff.**
- **`compute_u_v3`:**
  - only from `SELECT_*`;
  - `U_RULE_VERBATIM` unchanged.
- **`estimate_budget_v3`** (amendment §5.4) is derived from `estimate_grid_budget_v4`. It keeps v4's terms:
  - the accepted end-to-end admission time E;
  - the fixed part F = E − T, which covers load, setup, GPU checks and post-load waits;
  - the U bounds [F + T·U/H, F + T];
  - median and slowest scenarios;
  - shared-use occupancy and the side actions.
- **What changes in v3:** the rows are the accepted attempts of the amended selection. Each comes from its own readback, original or rerun, with that readback's admission rows and provenance. Failure samples stay out of the rates.
- **Prerequisite:** `estimate_budget_v3` is required before the user's stage-2 budget confirmation.
- **Kept alongside:** the original 6 h result and the per-attempt disclosures (amendment §8).

## 9. Revised addendum v5.1

The §9 text in `AMENDMENT_REQUEST.md` is rewritten in place again; the first 148,253 bytes are unchanged. The round-3 version is archived as `ADDENDUM_V51_AS_REVIEWED_ROUND3.md`.

Changes from the round-3 version:
- **Reservations.** The rule states the two proofs separately:
  - verified no SSH contact;
  - a verified pre-spawn refusal from the server, proving that no task root and no marker child exist.
- **Original margin.** It compares T_cap + 600 s with the receipt interval.
- **Child check and exit 5.** The child's lateness and deadline checks use the monotonic clock, and an exit 5 on the last admission maps to (四).

## 10. Order of work

1. Code: common, gate and runner v24; stage v17r; supervisor v15; remote v16; accept v15; executor v14; preparer; bindings builder.
2. Tools: `classify_attempt_v1`, `amended_state_v1`, `compute_u_v3`, `estimate_budget_v3`.
3. Server CPU tests:
   - one case per self-check row;
   - the watchdog-startup tests of §2.2;
   - the exit-5, monotonic and reservation tests of §6 and §3.2;
   - the readback failure-phase tests of §5.2;
   - the real-entry walk on a policy copy up to the SSH boundary.
4. Codex review of the whole set.
5. After the original batch ends:
   - the delegated readback (checklist v7);
   - `classify_attempt_v1` on the 18 runs, then `amended_state_v1`;
   - for `NEXT_ATTEMPT`: prepare, review, and send the approval request (first time: with the upload and the quiet question);
   - upload, launch, readback, repeat.

## 11. Not changed

- **Diagnostic training definition:** trainer v6, run v15, boundary v15, the diagnostic entry, the recorder block and the cadences. They are the same bytes, now also in `a4_dr_bundle`.
- **Admission rule:** cap + 2,048 MiB.
- **Never signalling or interrupting the other mainline.**
- **Amendment v5 text above §9:** thresholds, selection rule, the preregistration's retry rule, and the contract.
