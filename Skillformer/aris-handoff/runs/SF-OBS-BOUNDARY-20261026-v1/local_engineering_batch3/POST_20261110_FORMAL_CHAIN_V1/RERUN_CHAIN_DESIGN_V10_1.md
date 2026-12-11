# Rerun chain for the diagnostic screen (16 h attempts): design v10.1

> v10.1 = design v10 (`5a1d1de3…9436`, Codex design review round 10: **PASS**, `CODEX_REVIEW_RERUN_DESIGN_ATTEMPT10/`) plus the one non-blocking wording alignment that review asked for: in §4.2 the rerun margin bullet now uses the exact deadline from §4.0. Nothing else changed. This is the reference for implementation.

> 中文摘要：针对设计复审第 9 轮（BLOCK）的修订。第 9 轮按要求一次列出了全部剩余阻断项，共 5 项，本版全部修改：
> 1. **supervised deadline 的 UTC 值改由 launch 收据确定。** 收据中有一对同时读取的 UTC 和单调时间，由它推出这个值，再交给调度器，调度器不再自己计算。launch 之后的任何墙钟跳变，都能被放行前的时钟核对发现。
> 2. **T 绑定到已认证的请求。** 原尝试必须是 21,600 s，额外尝试必须是 57,600 s。
> 3. **launch 回执丢失时，从 readback 返回的收据重新认证。** 认证依据是锁定的目标、标记、计划和文件 pin；认证后把收据的 SHA 绑定进已验收的 readback。
> 4. **统一的 attempt_id 推导：`a4_dr_k<k>_<run_id>`。** 结尾是 run_id，符合沿用的调度器检查。preparer、gate、调度器和验收共用这一条规则。
> 5. **readback 之前的只读监控写进用户批准。** 批准中写明固定命令、读取范围和调用上限。测试会清点每一次远程调用。

Author: Claude Opus 5.5, 2026-11-10. It supersedes v9 (`RERUN_CHAIN_DESIGN_V9.md`, `4013dfc7…0ba6`). Reviews: rounds 1–9 in `CODEX_REVIEW_RERUN_DESIGN_ATTEMPT1/` to `ATTEMPT9/`, all BLOCK. Round 9 was asked to list every remaining blocking issue in one pass, and it listed five.

**Authority**
- Time-limit amendment v5, approved by the user at about 10:15 local on 2026-11-10 (`aris-handoff/AMENDMENT_REQUEST.md`, last entry).
- The user's instruction, given in the same message, that operational decisions like these are Claude's to make.
- Addendum v5.1 (§9 of the entry), unchanged since round 8.

## 1. Changes

### 1.000000 Round 9 (v10)

| Round-9 item | v10 |
|---|---|
| 1 `D_utc` anchored after a step | Remote v16 takes one paired sample (UTC, monotonic) at launch and writes it into `launch.json`, under the launch SHA. `D_utc = paired.utc + (origin + timeouts.inner − paired.mono)`. The supervisor passes this exact value to v17r as `--supervised-deadline-utc`; v17r never derives its own. Any step after the launch sample is then caught by the pre-spawn clock check (§4.0, §6). |
| 2 Universal `T` | `T` equals the authenticated request's `limits.seconds`, and must be 21,600 for original attempts and 57,600 for extra attempts (§4.0). |
| 3 Lost launch acknowledgement | With a policy `launch_sha256`, exact matching as before. Without one, the returned receipt is authenticated against the locked target, marker, plan SHA, file pins, limits, timeouts and bundle pins, and its SHA is bound into the accepted readback (§4.1). |
| 4 Attempt ID for backup reservations | One derivation `rerun_identity(run_id, k)`, used by the preparer, gate v24, v17r and accept v15: `attempt_id = a4_dr_k<k>_<run_id>`, with the spec row, request, policy and output paths derived from it (§2.1). |
| 5 Monitor authorization | The approval names the exact read-only monitor command, its read scope and its invocation limit. Every remote call in the sequence is enumerated and counted in the tests (§5.1, §5.2). |

### 1.00000 Round 8 (v9, kept)

| Round-8 item | v9 |
|---|---|
| 1 Terminal finalization unbounded | Supervisor v15 writes `server_started_monotonic` and `terminal_finished_monotonic` into the result body. Accept v15 requires `origin ≤ server_started_monotonic ≤ child_started_monotonic ≤ child_finished_monotonic ≤ terminal_finished_monotonic ≤ origin + remote_hard`, plus the child duration limit (§7). |
| 2 Clock-stop operands not bound | A general operand-binding rule (§4.0) binds every time operand used by every verifier to its authenticated source. The common scheduler-status agreement check runs before the clock-stop branch (§4.3). |

### 1.0000 Round 7 (v8, kept)

| Round-7 item | v8 |
|---|---|
| 1 The UTC interval check can reject the clock-stop receipt | For `diag_rerun`, runner v24 and accept v15 replace v7's UTC `validate_interval` with the same bounds on monotonic timestamps. The timestamps are the launch receipt's `origin`, plus `child_started_monotonic` and `child_finished_monotonic`, which supervisor v15 writes into the task envelope. UTC is kept for reporting and for the authorization-expiry check. Case 140 runs through wire acceptance, the zero-census release and `REPORT_USER` (§7). |
| 2 Precedence of the clock stop | All admission conditions are evaluated on one sample. A clock mismatch takes precedence over every deadline condition. The authenticated stop is routed before the status mapping and the four-way classifier: it is unclassified, gives `REPORT_USER` and counts R's extra attempt as used. A test covers both guards failing (§6, §4.3, §3.2). |

### 1.000 Round 6 (v7, kept)

| Round-6 item | v7 |
|---|---|
| 1 Persistent wall-clock step | **Pre-spawn check.** v17r checks clock consistency before spawning: the UTC and monotonic remainders to D must agree within 1 s. On a mismatch it does not spawn and stops admitting (`CLOCK_INCONSISTENT_NOT_SPAWNED`). **Clock-evidence stop.** That status is not a class of amendment §2; it gives `REPORT_USER`, and the entry still counts as R's extra attempt in the ledger. **Monotonic durations.** For reruns the §2.C end window is evaluated on monotonic durations, so a wall step during training cannot move a cap-ended run into (四). Transient and persistent steps are tested separately (§6, §4.2). |
| 2 Narrow waiter check | Two separate checks over every other-mainline process, whether listed, unlisted or keyless: waiter evidence always refuses, and GPU-work evidence must belong to a listed, reply-backed job (§5.3). |

### 1.00 Round 5 (v6, kept)

| Round-5 item | v6 |
|---|---|
| 1 Exit-5 acceptance with a backward clock step | No cross-sample UTC ordering. Every check value is recomputed from recorded quantities before comparing with `failed_checks`. Supervisor v15 attests per admission whether `gpu_checks_a<m>` exists (§6, §4.3, §7). |
| 2 Ambiguous transport failures | `transport_connect` needs at least one positive client diagnostic naming the pinned host and port, or the exact banner-timeout line. Corroborating lines alone never suffice. `transport_timeout` needs the helper's timeout event with empty stderr and no other capture error. The predecessor's raw record is re-checked before `_r2` and `_r3` (§5.2). |
| 3 GPU work before allocation; full replacement of the legacy branch | The window confirmation states that only the listed, reply-backed jobs may perform GPU work, including jobs that started but have not yet allocated memory. Contradicting evidence refuses. v24 replaces v23's whole coexistence branch for `diag_rerun` (§5.3). |

### 1.0 Round 4 (v5, kept)

| Round-4 item | v5 |
|---|---|
| 1 Launch prerequisites change the policy SHA | The manifest binds the SHA of a ledger view (§3.1), not the whole policy. The upload entry and clock entries lie outside the view and are validated directly. The executor recomputes `amended_state` at precheck and requires the same output and the same view SHA. Test: upload → clock → launch on a policy copy. |
| 2 Exit-5 receipt and the wall clock | The entry check enforces T + 600 against the wall-clock expiry too. The exit-5 record lists the failed checks and all four measured values; acceptance requires the list to equal the checks whose recorded values fail (§6). |
| 3 Original-v14 mapping | `COMPLETE` is allowed with `CHILD_FAILED` and `TERMINATED_AT_BATCH_DEADLINE`, and is then evaluated in v5's order. The zero-admission path uses the certified class, empty admissions and empty evidence maps. Route (二) accepts a zero-byte `diagnostics.jsonl` (§4.3). |
| 4 Reservation init | Init requires the exact next index, absent from the policy. Open and runner require the highest existing index in the phase's state (§3.2). |
| 5 Readback runner | The runner checks the post-open state (`OPEN_ONCE`, the exact approval) and claims its record once. Walk tests for `_r1` and `_r2` (§5.2). |
| 6 Transport proof | Eligible only with no stdout bytes and either a fixed OpenSSH connection-failure message with exit 255, or the helper's own timeout. Everything else is `REPORT_USER`. A test covers remote nonzero exit with stderr (§5.2). |
| 7 Coexistence validation | v24's `coexistence_evidence_v2` replaces v23's single-decision validator. A GPU-holding job needs its own reply record. Non-GPU processes are covered only by the user's window-level no-waiter confirmation, never by label. R1 records the user's window confirmation (§5.3). |

### 1.1 Round 3 (v4, kept)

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

**`rerun_identity(run_id, k)` (one derivation, round-9 item 4).** The preparer, gate v24, accept v15 and v17r all use this one function. v17r carries a byte-identical copy, and a test asserts that both copies give the same results.

For run R and reservation k ∈ {1, 2, 3}, with task root P = `path_for(WORK, task_entry)`:

| Field | Value |
|---|---|
| task entry | `a4_dr_<R>` for k = 1, `a4_dr_<R>_k<k>` for k = 2, 3 |
| `attempt_id` | `a4_dr_k<k>_<R>`. It ends in `<R>`, as v17's `run_scope` requires (`attempt_id.endswith(run_id)`). |
| spec row `run_id` | `<R>` |
| spec row `request` | path `P/request_<R>.json` |
| spec row `policy` | path `P/policy_<R>.json` |
| spec row `output_dir` | `P/runs/<R>/training` |
| readback entries | `<task entry>_r1`, `_r2`, `_r3` |

Tests: `_k2` and `_k3` specs pass v17r's own `run_scope`, and an attempt ID not produced by `rerun_identity` is refused by every user of the function.

**Diff against the original (exact).** For run R, common v24 loads `request_R.json`, `policy_R.json` and `task_spec.json` from the original launch plan's payload, which is pinned by the constant above.

| File | Allowed differences | Everything else |
|---|---|---|
| `request_R.json` | `limits.seconds`: 21,600 → 57,600; `attempt_id`: `a4_dr_k<k>_<R>` (for example `a4_dr_k1_lraw1001`, `a4_dr_k2_lraw1001`; see `rerun_identity` below); `output_dir`: new task root `runs/R/training`; in `model_sources`, each `path` changes its prefix from the original bundle root to the new one, with the SHA unchanged | equal as parsed JSON |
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

**Ledger view.** `ledger_view(policy)` is the canonical JSON of exactly the policy entries that `amended_state_v1` reads:
- `a4_diagb_task_1109` and `a4_diagb_readback_1109`;
- every entry whose name matches `^a4_dr_(lraw|lout|qraw|qout)100[1-3](_k[23])?(_r[1-3])?$`.

Its SHA-256 is the view SHA. The bundle upload entry `a4_dr_bundle`, the clock-measurement entries and every other entry lie outside the view.

**Launch preconditions** (gate v24 and executor v14; a failed check refuses before init):
1. The manifest names R and k, and pins an `amended_state` output that says `NEXT_ATTEMPT(R, k)` together with its view SHA.
2. At precheck the executor recomputes `amended_state_v1` on the current policy. It requires the same output, `NEXT_ATTEMPT(R, k)`, and the same view SHA.
   - Registering the upload or a clock measurement changes the policy SHA but not the view, so an approved launch plan stays valid.
   - Any change inside the view (a new rerun entry, a changed readback result) refuses, and a new manifest and approval are needed.
   - After init, this action's own entry is the only expected change inside the view. At open and in the runner, gate v24 and runner v24 recompute the view with that one entry removed, and it must still equal the pinned view SHA.
3. The original readback `a4_diagb_readback_1109` has completed with outcome `COMPLETE` (BATCH_TERMINAL), and the original task's occupancy is released.
4. No occupancy is active. This is the existing conflict rule.
5. The bundle upload `a4_dr_bundle` has status PASS. This is checked directly against its policy entry and its upload receipt, as in v23.
6. The clock measurement for this invocation is a registered PASS of the clock tool (`check_clock`, as in v13), taken for this invocation.

**First-rerun sequence under one approval.** Run in order, each step with its own probe, VPN record and clock measurement:
1. upload `a4_dr_bundle`;
2. the launch of `a4_dr_<R>`;
3. the readbacks.

The launch plan is frozen before the upload, and it stays valid because precondition 2 compares the view, not the policy. Test: the full upload → clock → launch sequence on a policy copy.

### 3.2 Ledger state table and reservations (round-2 item 4, round-3 item 4)

Every policy entry whose name matches the profile's task pattern is in exactly one state. Otherwise the output is `REPORT_USER`.

| State | Policy evidence | Effect on R |
|---|---|---|
| `RESERVED_NO_SSH` | **Proof A: no SSH contact.** Either `LOCKED_NOT_STARTED` with `attempts_started = 0` and no runner record; or `NOT_RUN_NO_RETRY` whose audited close proved the runner record was never created (the runner creates it before any SSH). Gate v24 then sets the occupancy to `RELEASED_NOT_RUN`. | not an attempt; the next reservation is allowed |
| `REFUSED_BEFORE_SPAWN` | **Proof B: verified pre-spawn refusal from the server.** Launch result `LAUNCH_REFUSED` with the remote never-started proof (task root absent, no marker child spawned) and occupancy `RELEASED_NEVER_STARTED` (existing v23 path). | not an attempt; the next reservation is allowed |
| `IN_PROGRESS` | `OPEN_ONCE` or `CLOSED_PENDING_RESULT` | no new action until recorded |
| `LAUNCH_ACTIVE` | recorded launch with result `LAUNCHED`, `LAUNCH_TERMINAL`, `LAUNCH_UNKNOWN` or `UNKNOWN_NO_RETRY`, and occupancy in {LAUNCHED, LAUNCH_UNKNOWN, RUNNING_BY_READBACK} | the attempt is in progress and R is pending; `AWAIT_READBACK` or `REPORT_USER` |
| `TERMINAL_BATCH` | occupancy RELEASED by an accepted readback with outcome `COMPLETE` | classify R (§4). A clock-evidence stop (`CLOCK_INCONSISTENT_NOT_SPAWNED`) is unclassified and gives `REPORT_USER`. It still counts as R's extra attempt, so any further attempt for R needs a separate user decision. |
| `TERMINAL_CERTIFIED_NO_RUN_EVIDENCE` | occupancy RELEASED with `WATCHDOG_KILLED`, `FAILED` or `CHILD_HARD_KILLED` (authenticated terminal, zero census) | class (四) |

**`LAUNCH_TERMINAL`.** A fast child can reach a terminal state during the launch handshake (remote `launch_ack`).
- Gate v24 records that launch result but keeps the occupancy at `LAUNCH_UNKNOWN`. Only an accepted readback can release it.
- The launch acknowledgement is never used as terminal evidence.

**Reservation rules.** Gate v24 and runner v24 enforce them run-wide, re-reading the policy each time. Rules 1, 2 and 4 apply in every phase; rule 3 differs by phase.
1. R has no entry in `LAUNCH_ACTIVE`, `TERMINAL_BATCH` or `TERMINAL_CERTIFIED_NO_RUN_EVIDENCE`. Such an entry means R has had its extra attempt.
2. No other reservation of R is in `IN_PROGRESS`.
3. **Index and state, by phase:**

   | Phase | Required |
   |---|---|
   | init | k is exactly the next index: 1 if R has no reservation, otherwise 1 + the highest existing index. Entry k is absent from the policy, and every lower index is in `RESERVED_NO_SSH` or `REFUSED_BEFORE_SPAWN`. |
   | open | Entry k is the highest existing index for R, and it is `LOCKED_NOT_STARTED` with `attempts_started = 0` and no runner record. |
   | runner, before SSH | Entry k is the highest existing index for R, and it is `OPEN_ONCE` with `attempts_started = 1`, its `active_approval` equal to this invocation's approval pin and `active_action = task-launch`. The runner then claims its record folder once (exclusive `mkdir`) before SSH. |

   A lower-index reservation is superseded once a higher one exists. Its open is refused, and so is its runner.
4. k ≤ 3.

## 4. Evidence contract for `classify_attempt_v1`

### 4.0 Operand binding (applies to every verifier; round-8 item 2)

Arithmetic over a record proves nothing unless its operands are the right ones. Every time operand that any verifier in this chain uses must equal its authenticated source exactly. That covers the admission guard record, the exit-5 receipt, the clock-stop record, the §2.C margin and end window, and the interval check. A mismatch makes that record invalid, which means class (四), or for terminal checks a rejected readback.

| Operand | Authenticated source | Required |
|---|---|---|
| `D_mono` (supervised deadline, monotonic), wherever recorded: `batch_state.supervised_deadline_monotonic`, each guard record, each exit-5 receipt, each clock-stop record | launch receipt, authenticated as in §4.1 (policy `launch_sha256`, or the lost-acknowledgement path) | equals `origin + timeouts.inner` exactly; `timeouts` must equal `timeouts(plan.limits)` |
| `D_utc` (supervised deadline, UTC), wherever recorded | Rerun: the launch receipt's paired sample `launch_clock_pair = {utc, monotonic}`, read back to back by remote v16 at launch and covered by the launch SHA | Rerun: `D_utc = pair.utc + (origin + timeouts.inner − pair.monotonic)` exactly. v17r receives it as `--supervised-deadline-utc` and records it unchanged as `supervised_deadline_utc`; every recorded copy equals it. Original batch: no pair exists, so the receipt interval [S + I − 300, S + I] of §4.2 applies. |
| `expiry` and `A_mono` | `policy_R.json` `calibration_pilot.expires_at`; `A_mono` is derived at the stamp | `auth_expires_at` equals the policy value; `A_mono = started_monotonic + (expiry − started_at_utc)` within 1 s |
| `started_monotonic`, `started_at_utc` | the admission row in `batch_state.json` (SHA pinned by the terminal) | every receipt referring to admission m carries exactly these values |
| `T` | the authenticated `request_R.json` `limits.seconds` of that attempt's own plan | 21,600 for an original attempt (`a4_diagb_task_1109`), 57,600 for an extra attempt; any other value is invalid. Both are tested through the same classifier entry point. |
| `origin`, `remote_hard`, `child_hard` | launch receipt and `timeouts(plan.limits)` | exact |

Self-check cases: the reviewer's substituted deadline (the child hard deadline used in place of `D_mono`, with correct arithmetic) is rejected by the first row. The same holds for a substituted `D_utc`, a substituted expiry, or an exit-5 receipt that cites a different admission's stamp.

### 4.1 Re-verification (unchanged from v2)

1. **Record and policy.**
   - The local record has `SUMMARY.json` status `READBACK_PASS`, the SHA of `stdout.bin` equals the summary's, and `stderr.bin` is empty.
   - The policy readback entry is closed with a matching `readback_result`.
   - The target is reconciled with the same outcome.
2. **Re-acceptance.** The chain's reviewed acceptor (accept v14 for the original batch, accept v15 for the reruns) re-runs `verify_wire` over the saved `stdout.bin`, with the pinned task plan, readback plan and launch SHA.
   - **Lost launch acknowledgement** (rerun; round-9 item 3). The launch may have ended `LAUNCH_UNKNOWN` or `UNKNOWN_NO_RETRY`, so the policy has no `launch_sha256`. Accept v15 then authenticates the returned `launch.json` against all of the following:
     - the locked target entry and remote root;
     - the marker recorded at open;
     - the plan SHA;
     - `files` (equal to the task-control pins);
     - `limits` and `timeouts(plan.limits)`;
     - `verified_files` (equal to the bundle pins);
     - the GPU cap.

     These are the checks remote v15 already applies when `launch_sha256` is `None`. The accepted readback then records that receipt's SHA as `launch_sha256` in its `readback_result`, and gate v24 writes it to the target entry at reconciliation. Every later re-verification uses that bound SHA exactly.
   - **With a policy `launch_sha256`:** exact matching, as before.
   - **Test:** a lost acknowledgement followed by a valid terminal readback is accepted, and the bound SHA re-verifies. A returned receipt with a different marker or plan SHA is rejected.
   - Its outcome must equal the recorded one.
   - Every artifact must equal the bytes under `RETURNED/`.
3. **Outcome.** `COMPLETE` (BATCH_TERMINAL) goes to §4.2–4.4. A certified terminal without run evidence goes to class (四) (§3.2). Non-terminal outcomes never reach the classifier.

### 4.2 Operands

All instants are server UTC.

| Operand | Source | Binding and rule |
|---|---|---|
| Final admission n | `batch/batch_state.json` → `runs[R].admissions` | file SHA = terminal `batch_state_sha256`; linkage in §4.3 |
| Admission start (for T_cap) | Original: `admissions[n].started_at_utc` (v17 stamps it after `Popen`). Rerun: `admissions[n].started_at_utc`, which v17r stamps before spawn as the guard's own sample (§6) | T_cap = start + T |
| Admission end | Original: `admissions[n].finished_at_utc`. Rerun: `finished_monotonic` and `started_monotonic` | §2.C end window. Original: `finished_at_utc` ∈ [T_cap, T_cap + 600 s]. Rerun: `finished_monotonic − started_monotonic` ∈ [T, T + 600 s]; this equals the UTC form whenever the clocks are consistent and is immune to a wall step during training. The UTC form is reported alongside. |
| Stderr | `child_a<n>_stderr.bin` | terminal `child_logs` pin |
| Training files | `training/…` | terminal `files` pins |
| T | `request_R.json` `limits.seconds` | plan payload pin |
| Authorization expiry | `policy_R.json` `calibration_pilot.expires_at` | plan payload pin |
| Supervised deadline D | Original: launch receipt `server_started_at` S and `timeouts.inner` I, so D ∈ [S + I − 300, S + I]. Rerun: `batch_state.json` `supervised_deadline_utc`, which must equal the value derived from the receipt's paired sample (§4.0) | see the margin rule below |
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

- **Rerun:** the recorded `supervised_deadline_utc` is used directly. It must equal exactly the deadline derived from the launch receipt's paired sample (§4.0); otherwise class (四). The receipt interval applies only to the original batch.
- **Authorization expiry:** compared directly in both chains, since it is a recorded instant.

### 4.3 Explicit checks before any exception class (round-2 item 3, round-3 items 2–3)

Accept v14 can pass a BATCH_TERMINAL envelope while a run's failure evidence is marked `FAILURE_PREFIX_EVIDENCE_INVALID`, or while an `UNKNOWN` run's files have only been matched against their pins. The classifier therefore re-parses the authenticated bytes itself. Any parse or check failure means the evidence is missing for that purpose.

**Clock-evidence stop first (rerun only).** The common scheduler-status agreement check (`batch_state`, `batch_result` and the terminal's `details.scheduler` identical; see below) runs first. Then, if the agreed scheduler status is `CLOCK_INCONSISTENT_NOT_SPAWNED`, the classifier does not enter the mapping or the four-way order. It verifies the following:
- the supervisor class is the same status;
- the stop record's operands satisfy §4.0: `D_mono = origin + timeouts.inner`, `D_utc` equals the single `supervised_deadline_utc`, and `expiry` equals the policy value;
- the recorded sample shows `clock` failing when recomputed from those bound operands;
- every earlier admission was a verified pre-training refusal (linkage rules below);
- `training/` is absent.

It then returns `UNCLASSIFIED_CLOCK_STOP`. `amended_state_v1` outputs `REPORT_USER` and counts R's extra attempt as used (§3.2). A record that fails this verification is class (四).

**Status consistency: two separate fields.**
- **Scheduler status.** `runs[R].status` must be identical in `batch_state.json`, `batch_result.json` and the terminal's `details.scheduler.runs[R]`.
- **Supervisor class.** `details.runs[R].status` must be allowed for that scheduler status. v14 checks for a valid completion receipt before it looks at the scheduler status. A child can therefore commit `completion.json` and then be killed before it exits.

  | Scheduler status | Allowed supervisor class |
  |---|---|
  | `CHILD_EXIT0` | `COMPLETE` |
  | `CHILD_FAILED` | `COMPLETE`, `FAILED` or `UNKNOWN` |
  | `TERMINATED_AT_BATCH_DEADLINE` | `COMPLETE`, `FAILED` or `UNKNOWN` |
  | `NOT_STARTED_GPU` | `NOT_STARTED_GPU` |
  | `NOT_STARTED_DEADLINE` | `NOT_STARTED_DEADLINE` |
  | `NOT_STARTED_SPAWN_LATE` (rerun only) | `NOT_STARTED_SPAWN_LATE` |

  Any other pairing is class (四). An allowed pair is then evaluated in v5's fixed order:
  - D first.
  - Then "H reached". A `COMPLETE` class carries an authenticated completion receipt, so the run takes branch 2: pass if accept's completion checks and the §3.4 gates pass, otherwise a definitive failure. This applies even with `CHILD_FAILED` or `TERMINATED_AT_BATCH_DEADLINE`.
  - Then (一)–(三).
  - Then (四).

**Zero-admission path.** `NOT_STARTED_DEADLINE` with `admissions = []` is class (三). It uses only what is certified:
- the supervisor's class `NOT_STARTED_DEADLINE`;
- empty admissions in `batch_state.json`;
- empty `files`, `gpu_evidence` and `child_logs` maps in the terminal.

No claim about the run directory is needed or made (v14 does not attest it).

**Final-admission linkage (n ≥ 1).** All of the following must hold, or the result is class (四):
- the admissions are numbered 1…n with no gaps, and n ≤ `max_admissions`;
- row n has `finished_at_utc`, and its `exit_code` equals `runs[R].exit_code`;
- the pinned child logs are exactly `child_a1…an_std{out,err}.bin`, and `gpu_checks_a<m>` exists only for m ≤ n;
- `training/` belongs to admission n, since the scheduler readmits only when `training/` is absent;
- every earlier admission m < n ended as a verified pre-training refusal, of one of two kinds:
  - **GPU refusal:** `exit_code` 3; the last stdout line is the JSON `INSUFFICIENT_GPU_MEMORY_DO_NOT_START` refusal; `gpu_checks_a<m>` holds an observation with decision `INSUFFICIENT` or `UNKNOWN` (the v14 `admission_decision` rule).
  - **Late-spawn refusal (rerun only):** `exit_code` 5; the last stdout line is the JSON `SPAWN_LATE_REFUSED_BEFORE_TRAINING` record, valid under the exit-5 verification rule of §6 (recorded inputs agree with the admission row; a non-empty `failed_checks` equal to the set of checks whose recomputed values fail); and supervisor v15's per-admission attestation `gpu_checks_dir_present[m] = false` (§7). An empty GPU evidence map alone is not enough.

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
- `diagnostics.jsonl` is present and parses completely. Either it is zero bytes (a complete file with zero rows), or it is UTF-8 with every line one JSON object and a final newline.
- `TRUNCATED.json` is absent.
- There is no row with update 0 (no step-0 row), no step rows (`steps.jsonl` absent or empty), no periodic, anomaly or validation rows, and no prefix curve.
- The only rows allowed are `kind = failure` rows, and each must agree (G) with the failure record:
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
  - **the read-only monitor** used to time the readbacks:
    - the command is fixed: one SSH call running `cat` on exactly `<task root>/state.json` and `<task root>/batch/batch_state.json`, under the reviewed transport with a 60 s timeout and at most 1 MiB of output;
    - no writes, no signals, no other paths;
    - at most one call every 30 minutes, from launch until the last readback of this rerun;
  - the write scopes (bundle root, task root);
  - the signal, unknown-process, storage and batch-evidence scopes, word for word;
  - the other-mainline processes the preparation probe saw, the GPU jobs allowed to run in the window with their reply records, and, when refreshed, the quiet question naming waiters (§5.3).
- `user_reply_verbatim`: the user's explicit reply.
- the quiet question and answer, when refreshed.
- the pin of the per-action review PASS (Codex relay or API reviewer gpt-6-astra xhigh with the ARIS prompt; the reviewer's identity is recorded).

**Validity.** The approval is valid from the reply until that rerun's terminal acceptance, and for at most 7 days. Each executor invocation assembles its own approval document with an expiry inside that validity and inside the quiet window. The executor's factual sentences go in a separate field, not in the user's words. Earlier delegation texts are never used.

### 5.2 Readback sequence and per-invocation evidence (round-2 item 5, round-3 item 5, round-4 items 5–6)

Readback entries are `<task>_r1`, `_r2` and `_r3`. Gate v24 and runner v24 check the following, re-reading the policy each time.

**Common conditions (every phase).** The target is the launch entry with the same prefix:
- its plan equals the readback plan's `target_plan`;
- its marker is the one recorded at launch;
- its occupancy is active;
- for i ≥ 2, the predecessor rule below holds.

| Phase | Additional conditions |
|---|---|
| init of `_r<i>` | Entries `_r<i>` … `_r3` are all absent. |
| open of `_r<i>` | Entry `_r<i>` exists and is `LOCKED_NOT_STARTED` with `attempts_started = 0` and no runner record. Entries `_r<i+1>` … `_r3` are absent. |
| runner, before SSH | Entry `_r<i>` is `OPEN_ONCE` with `attempts_started = 1`, `execution_forbidden = false`, `active_action = task-readback`, its plan pin equal to this plan, and its `active_approval` equal to this invocation's approval pin. The approval re-validates (`validate_approval`, `at_open = false`). Entries `_r<i+1>` … `_r3` are absent. The runner then claims its record folder once (exclusive `mkdir`) before SSH. |

**Predecessor rule (i ≥ 2).** It is re-checked at init, at open and in the runner. The phase is never taken from the summary's label alone: it is re-derived from `_r<i−1>`'s raw record (`stdout.bin`, `stderr.bin`, the summary's exit code and helper errors, with the files' SHAs as recorded). `_r<i−1>` exists, is closed (`execution_forbidden`, no active action, `completed_action = task-readback`), has the same target entry and marker, and has an eligible recorded result:
- `READBACK_PASS` with outcome `RUNNING_BY_READBACK` or `UNRESOLVED`; or
- `READBACK_FAILED` with `failure_phase = transport_connect` or `transport_timeout`.

**Failure phase (runner v24).** Every `READBACK_FAILED` summary records the raw facts:
- SSH exit code;
- stdout byte count;
- stderr lines;
- the transport helper's error list.

It derives exactly one phase from those facts:

| Phase | Conditions (all must hold) |
|---|---|
| `transport_connect` | SSH exit code 255; stdout empty (0 bytes); the helper's error list empty; **at least one positive diagnostic** (below); every other non-empty stderr line is a corroborating line (below) |
| `transport_timeout` | the helper's error list is exactly `["process timeout; no retry"]` (its own wall-clock kill, with no capture or stdin error); stdout empty (0 bytes); stderr empty (0 bytes) |
| `other` | everything else, including a remote nonzero exit or remote stderr after connecting, a cap violation, a local stream or write error, a validation failure of returned bytes, and any ambiguous mixture |

**Messages for `transport_connect`.** The pinned destination is the transport tool's `HOST`, `10.4.42.243`, on port 22.
- **Positive diagnostics** (at least one is required):
  - exactly `ssh: connect to host 10.4.42.243 port 22: ` followed by `Connection timed out`, `Connection refused`, `No route to host` or `Network is unreachable`;
  - exactly `Connection timed out during banner exchange`.
- **Corroborating lines** (allowed only alongside a positive diagnostic, never alone):
  - `kex_exchange_identification: <text>`;
  - `Connection closed by 10.4.42.243 port 22`;
  - `Connection reset by 10.4.42.243 port 22`.

Exit 255 with empty stderr, or with only corroborating lines, is `other`.

**Which phases allow a further readback.**
- Only `transport_connect` and `transport_timeout` are eligible.
- `other` leads to `REPORT_USER`.
- A missing summary (`UNKNOWN_NO_RETRY`) also leads to `REPORT_USER`.

**After the sequence.**
- After a terminal outcome the target is released, so no further readback can be initialised.
- After `_r3` without a terminal acceptance, the output is `REPORT_USER`, and the active occupancy blocks every launch.

**Per invocation** (upload, launch, each readback):
- a fresh single-use probe;
- a VPN record;
- a clock measurement taken for this invocation, single-use and registered by the clock tool;
- the approval-window, quiet-window and freshness checks of v13 at init, at open and in the runner.

All three read-only steps are named in the user's approval (§5.1).

**Tests.**

| Test | Expected |
|---|---|
| positive init → open → injected runner walk for `_r1`, returning `RUNNING_BY_READBACK` | `_r2` eligible |
| the same walk for `_r2` | completes |
| injected SSH exit 255 with `ssh: connect to host … Connection timed out` and no stdout | `transport_connect`, eligible |
| injected helper timeout with no stdout | `transport_timeout`, eligible |
| remote program exits 2 with stderr after connecting | `other`, not eligible |
| exit 255 with partial stdout | `other`, not eligible |
| exit 255, stdout empty, stderr empty, no helper errors | `other`, not eligible |
| exit 255 with only `kex_exchange_identification: …` | `other`, not eligible |
| remote traceback on stderr, then the helper's timeout, no stdout | `other`, not eligible |
| `_r1` summary labelled `transport_connect` but whose raw `stderr.bin` lacks a positive diagnostic | re-derived as `other`; `_r2` refused |
| return-cap violation | `other`, not eligible |
| local write failure | `other`, not eligible |
| one receipt byte changed | `other`, not eligible |

**Timing (operational).** Claude runs `_r1` when the approved read-only monitor (§5.1) shows the state terminal, or when the window's end has passed. It runs `_r2` and `_r3` only after a further monitor call that shows the state terminal or still running. The monitor is the only remote read outside the actions, and its command, scope and rate are fixed in the approval.

**Remote-call accounting.**
- **Remote calls per action invocation:** the probe, the clock measurement and the action's own SSH call. The VPN check is local.
- **Monitor calls:** as approved, at most one every 30 minutes.
- **Test.** A full launch → monitor → `_r1` (`RUNNING_BY_READBACK`) → monitor → `_r2` sequence on a policy copy counts every remote call. It requires the count to equal exactly the enumerated calls.

### 5.3 Coexistence, waiters and preflight refusals (round-2 item 6, round-3 item 6, round-4 item 7)

**Two separate facts.**
- **R1, window-level.** The field `other_mainline_gpu_job_or_waiter_running_user_confirmed` records what the user confirms for the action's window, as in its original definition.
- **Coverage, probe-level.** Every other-mainline process the execution probe shows must be covered. This is checked separately.

GPU memory use cannot show whether a process is a waiter, so the waiter fact comes from the user's confirmation and never from `===APPS`.

**Evidence types and what each authorizes.**

| Evidence | Authorizes | Never authorizes |
|---|---|---|
| **Job reply record** `OTHER_MAINLINE_COEXISTENCE_<JOB>_V1.json` (for CL107: the existing `OTHER_MAINLINE_COEXISTENCE_DECISION_V3.json`). It binds the job key, the other mainline's reply about that job (relayed by the user, verbatim, SHA-pinned) and the user's 11-09 bottom line. | processes of that job key running and holding GPU memory during the window | any other job key |
| **The user's window confirmation**: the quiet answer in force, asked with this question: "另一主线在接下来多长时间内：除下面已列出、已有回复的作业外，没有任何作业会使用 GPU（包括已经启动、还在准备、尚未占用显存的作业）；不会启动新的 preflight 或 launch；也没有等待上卡的进程？" The listed jobs are named in the question. | for that period: only the listed, reply-backed jobs may perform GPU work; no new preflight or launch; no waiter. Every other-mainline process that holds no GPU memory is covered as not doing GPU work and not waiting, unless the probe contradicts that (below). | any GPU work by an unlisted job |

**Job key.** The path segment `code/task_<JOB>/` or `configs/task_<JOB>/` in the command line. A process without one has no job key.

**Coverage check at execution** (`coexistence_evidence_v2`, a new module of the v24 chain). It replaces v23's single-decision `generic_coexistence_evidence_v1.validate_approval_fields` for `diag_rerun`. For every process in the execution probe whose command line is under `/mnt/disk1/thsxw/unitraj_av2_v1`:
Every such process goes through three checks, in this order:
1. **Waiter evidence refuses, for every process** (listed job, unlisted job or no job key). The basename of the script or executable in the command line contains `launch`, `queue` or `wait` (case-insensitive). The user's confirmation says no waiter exists in the window, so any such process contradicts it.
2. **GPU-work evidence requires a listed, reply-backed job.** GPU-work evidence is any of the following:
   - the PID is in `===APPS` (it holds GPU memory);
   - the command line shows a training or job entry: `train_entry.py`, `job_*.py`, `--mode train`;
   - the command line carries a non-empty `CUDA_VISIBLE_DEVICES=` or `--device cuda`.

   Such a process must have a job key, and that key must have a reply record listed in this rerun's approval. Otherwise it refuses, including when it has no job key.
3. **Everything else** (no waiter evidence, no GPU-work evidence) is covered by the window confirmation, provided the confirmation uses the v6 wording and covers the action. Coverage never depends on a label; a newly observed process inherits nothing from an earlier process's label.

A refusal here comes before init. Claude asks the user, and the attempt is not used.

**R1 and the related field.**
- R1 is true exactly when the user's approval lists at least one GPU job with a reply record as allowed to run in the window. Its basis is the record and the approval. It is false otherwise; the no-waiter part rests on the window confirmation.
- `other_mainline_server_action_running` is a probe fact: true when the probe shows any other-mainline process.

**Full replacement of the v23 branch for `diag_rerun`.** v24 replaces all three parts of v23's coexistence branch with `coexistence_evidence_v2`:
- the `GPU_QUIET ⇒ RUNNING` implication;
- the single decision-and-reply check;
- the generic validator.

So R1 true with `RUNNING` false is valid. That is the case where a listed job finished before a later probe, for example at a readback.

**Preflight refusals** (before init; the attempt is not used):
- **P1 (kept from v13).** A same-account process that is none of the following:
  - this probe's own chain;
  - an allowed system or user-session process (v13 `ALLOWED`);
  - an other-mainline process.
- **P2.** An other-mainline process that fails the coverage check above.

**Tests.**

| Case | Expected |
|---|---|
| CL107 listed, finishes before the readback probe | R1 true, RUNNING false, accepted |
| an unlisted `task_CL110/train_entry.py --mode train`, no GPU memory yet | refused (contradicting evidence) |
| an unlisted `task_CL98…/production_entry.py`, no GPU memory, no GPU or waiter pattern | covered by the window confirmation |
| a GPU-holding process of an unlisted job | refused |
| a zero-memory `…/code/task_CL107_formal_v3/wait.py` (CL107 is listed) | refused (waiter evidence applies to listed jobs too) |
| a keyless `/mnt/disk1/thsxw/unitraj_av2_v1/scripts/wait_gpu.sh` | refused (waiter evidence applies to keyless processes) |
| a keyless process with `--mode train` and no GPU memory yet | refused (GPU-work evidence without a listed job) |

**Text conflict resolved.** A GPU-holding other-mainline job always needs its own reply record. The user's confirmation alone never authorizes GPU sharing with a new job. The v4 self-check row and the v4 §5.3 text disagreed on this; v4 §5.3 is withdrawn.

**Free GPU memory.** The launch also requires at least 10,240 MiB free at the probe. No other-mainline process is ever signalled.

## 6. Admission guard and window (round-2 item 2, round-3 items 1–2, round-4 item 2)

**Deadline references (stage v17r start; round-9 item 1).** v17r takes both deadlines from its arguments and derives neither:
- `D_mono` from `--supervised-deadline`, which the supervisor computes as `origin + timeouts.inner`;
- `D_utc` from `--supervised-deadline-utc`, which the supervisor computes from the launch receipt's paired sample.

The supervisor reads both from the SHA-checked `launch.json`. A wall-clock step anywhere after the launch sample, including between launch sampling and scheduler initialisation, therefore shows up as a clock mismatch at the first admission, and becomes a clock-evidence stop.

Test: UTC steps back 120 s between the launch sample and scheduler start. The result must be `CLOCK_INCONSISTENT_NOT_SPAWNED` at the first admission and `REPORT_USER`, with no admission.

**Stamp-then-spawn (stage v17r).** At each admission, including readmissions:
1. **Stamp.** Take t_s: `time.monotonic()` and `datetime.now(timezone.utc)`, read back to back.
2. **Evaluate every condition on that one sample** (T = 57,600), and record all of the values:
   - **clock:** `|(D_utc − t_s.utc) − (D_mono − t_s.mono)| ≤ 1 s`;
   - **supervised_mono:** `D_mono − t_s.mono ≥ T + 660`;
   - **supervised_utc:** `D_utc − t_s.utc ≥ T + 660`;
   - **auth:** `expiry − t_s.utc ≥ T + 660`.

   **2a. Precedence.**
   - If `clock` fails, the result is the clock-evidence stop, whatever the other three show. v17r spawns nothing for this admission and admits nothing more. The run's status is `CLOCK_INCONSISTENT_NOT_SPAWNED`, and the state records the sample, all four values and the failing set.
   - Only if `clock` holds and one of the other three fails does the run become `NOT_STARTED_DEADLINE`, as before.

   So a 120 s forward step that leaves T + 700 s on the monotonic clock and T + 580 s on UTC gives the clock stop, not `NOT_STARTED_DEADLINE`.

   This is the clock-evidence stop. No child was spawned at that admission, and any earlier admissions were verified pre-training refusals, so no training ran. A persistent wall-clock step can therefore never lead to an admitted run whose recorded remainders disagree.
3. **Record.** Compute `A_mono = t_s.mono + (expiry − t_s.utc)`. Record the admission row: `started_at_utc`, `started_monotonic` and the guard fields of §4.2.
4. **Spawn.** Start run-one with `--admitted-monotonic`, `--supervised-deadline-monotonic`, `--auth-deadline-monotonic` and `--auth-expires-at` (the ISO expiry). Linux's `CLOCK_MONOTONIC` is system-wide, so parent and child share the clock domain.
5. **Run-one entry check.** These are run-one's first statements after `load_closure`, before any data, GPU or `training/` access. It takes `now_mono = time.monotonic()` and `now_utc = datetime.now(timezone.utc)` back to back and evaluates four named checks:

   | Check | Condition |
   |---|---|
   | `elapsed` | `0 ≤ now_mono − admitted ≤ 60` |
   | `supervised` | `D_mono − now_mono ≥ T + 600` |
   | `auth_monotonic` | `A_mono − now_mono ≥ T + 600` |
   | `auth_wall` | `expiry − now_utc ≥ T + 600` |

   The `auth_wall` check makes the promised margin explicit against the current wall-clock expiry. If any check fails, run-one prints one JSON line and exits with code 5, having written nothing else:

   `{"status": "SPAWN_LATE_REFUSED_BEFORE_TRAINING", "failed_checks": [...], "admitted_monotonic": …, "now_monotonic": …, "elapsed_s": …, "supervised_deadline_monotonic": …, "auth_deadline_monotonic": …, "remaining_supervised_s": …, "remaining_auth_monotonic_s": …, "auth_expires_at": …, "now_utc": …, "remaining_auth_wall_s": …}`
6. **End record.** At the end of each admission, v17r records `finished_monotonic` next to `finished_at_utc`.
7. **Deadline.** Run-one's own deadline is `min(started + T, A_mono, D_mono)` in the monotonic domain. The existing wall-clock `check_budget` keeps running during training.

**Verifying an exit-5 refusal at acceptance** (§4.3). The acceptor first recomputes every check value from recorded quantities, then compares.

1. **Recorded inputs must agree with the admission row.**
   - `admitted_monotonic` equals the row's `started_monotonic`.
   - `supervised_deadline_monotonic` and `auth_deadline_monotonic` equal the row's guard values.
   - `auth_expires_at` equals the run's policy expiry.
2. **Recompute:**
   - `elapsed = now_monotonic − admitted_monotonic`;
   - `supervised = supervised_deadline_monotonic − now_monotonic`;
   - `auth_monotonic = auth_deadline_monotonic − now_monotonic`;
   - `auth_wall = auth_expires_at − now_utc`.

   Each recorded value must equal its recomputation within 1 s.
3. **Compare.** `failed_checks` must be non-empty and equal to exactly the set of checks whose recomputed values fail their thresholds.

There is no requirement relating `now_utc` to the admission's `started_at_utc`. Those are samples of different clocks, and a backward wall-clock step can legitimately reverse their order. That is self-check case 74: the child starts 90 s late by the monotonic clock while the wall clock stepped back 120 s. The refusal is valid with `failed_checks = ["elapsed"]`, and it links correctly to the next admission.

A genuine wall-clock refusal is accepted even when all the monotonic values pass. A record whose recomputed values all pass is rejected.

**Exit 5 within the action.**
- Exit 5 with `training/` absent is readmitted like exit 3, under a fresh guard, and counts toward `max_admissions` = 5.
- If the last allowed admission ends with exit 5, the status is `NOT_STARTED_SPAWN_LATE`. Under the current amendment text that is class (四). The case is remote: a spawn normally takes 1–3 s, and a wall-clock jump past expiry within one minute of a stamp that had 16 h + 660 s left would be extraordinary. It is disclosed as a residual risk.

**Why the guard holds.**
- **One sample, the real threshold.** The guard and the classifier use the same instant, `started_at_utc`, and acceptance checks T + 660.
- **No late start.** Lateness and both deadline checks use the monotonic clock, and the wall-clock expiry margin is checked explicitly.
- **End window.** The end lies in [T_cap, T_cap + 197 s] and before D − 463 s.

**Window (unchanged).**
- W = 24 h by default, never below 4 h. `action_seconds` = W + T + 660, plus transport margins.
- The authorization and the quiet window cover the whole action.
- The first rerun approval refreshes the quiet confirmation; the current one ends at 2026-11-12T10:15Z.

**Tests.** Each case runs through terminal acceptance by accept v15 and classification.

| Case | Expected |
|---|---|
| five exit-5 refusals | `NOT_STARTED_SPAWN_LATE`, class (四) |
| admissions 3, 5, 3, 5, 3 | `NOT_STARTED_GPU`, class (三) |
| 5, 5, then a guard refusal | `NOT_STARTED_DEADLINE`, class (三) |
| 3, 5, then a started run that ends at its cap | linkage valid; (一) if the other conditions hold |
| child started 61 s late (injected) | exit 5, `failed_checks = ["elapsed"]` |
| transient step: only the child's wall clock is stepped back 120 s (injected in the child) | admission 1: valid exit 5; admission 2: the scheduler's clocks are consistent, so it spawns, runs to its cap, and is classified normally |
| forward step of 120 s: T + 700 s monotonic, T + 580 s UTC (both `clock` and `supervised_utc` fail) | `CLOCK_INCONSISTENT_NOT_SPAWNED`, not `NOT_STARTED_DEADLINE`; `REPORT_USER` |
| persistent step: the server wall clock steps back 120 s and stays, before admission 2 | admission 2: no spawn, `CLOCK_INCONSISTENT_NOT_SPAWNED`; `REPORT_USER`; the ledger counts the attempt; no new reservation |
| wall step of −120 s during a running 16 h child | the end window is evaluated on monotonic durations; (一) if the other conditions hold |
| case 74: child 90 s late by the monotonic clock, wall clock stepped back 120 s, then a second admission that runs | first admission: a valid exit-5 refusal (`now_utc` earlier than `started_at_utc` is accepted); linkage to admission 2 valid |
| child's wall clock stepped past expiry while the monotonic values pass (injected) | exit 5, `failed_checks = ["auth_wall"]`; accepted at acceptance |
| exit-5 record whose values all pass | rejected, class (四) |

## 7. Supervisor v15, remote v16 and accept v15 (summary)

**Supervisor v15**
- Supports only `diag_rerun`.
- Takes the run count from the spec, which must be 1.
- Runs `a4_remote_stage_v17r.py` from its own bundle.
- Adds `training_dir_present` (`lstat`) to each run's class.
- Treats `NOT_STARTED_SPAWN_LATE` and `CLOCK_INCONSISTENT_NOT_SPAWNED` like the other not-started statuses, with no `training/`.
- Writes `server_started_monotonic`, `child_started_monotonic`, `child_finished_monotonic` and `terminal_finished_monotonic` into the result body beside the UTC fields.
- For every admission m, attests `gpu_checks_dir_present[m]` from an `lstat` of `gpu_checks_a<m>` in the run directory. A present directory is also pinned file by file, as in v14.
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
- **Monotonic interval check** (with runner v24; round-7 item 1). For `diag_rerun`, v7's UTC `validate_interval` is replaced by the same bounds in the monotonic domain:
  - `origin ≤ server_started_monotonic ≤ child_started_monotonic ≤ child_finished_monotonic ≤ terminal_finished_monotonic ≤ origin + remote_hard`;
  - `child_finished_monotonic − child_started_monotonic ≤ child_hard`.

  Supervisor v15 writes `server_started_monotonic` and `terminal_finished_monotonic` into the result body; the latter is the instant the terminal result is finalised, just before `result.json` is written. Both are covered by the terminal SHA. This restores the original check that the server finished within `remote_hard`, now in the monotonic domain (round-8 item 1).

  `origin` comes from the authenticated launch receipt; supervisor v15 writes the two child values into the task envelope, next to the UTC fields. The UTC fields (`server_started_at`, `server_finished_at`, `child_started_at`, `child_finished_at`) are kept for reporting only, and the authorization-expiry check stays in UTC. A backward wall step between launch and the terminal therefore cannot reject a valid terminal.
- **Negative interval tests:**
  - a valid child interval with `terminal_finished_monotonic` = `origin + remote_hard + 1` must be rejected;
  - `terminal_finished_monotonic` < `child_finished_monotonic` must be rejected.
- **Test (case 140, end to end).** UTC steps back 120 s after launch and before admission 1. The scheduler stops with the clock stop, and the supervisor writes its terminal within those 120 s. The test runs through wire acceptance, the zero-census occupancy release and `REPORT_USER`.
- Never treats a `LAUNCH_TERMINAL` acknowledgement as terminal evidence.
- Computes no §3.4 selection.

## 8. Carried-forward checks and downstream handoff

**Gate and runner v24.**
- They keep every v23 check: exact upload receipt (now `a4_dr_bundle`'s), accepted D0/V0 stores, codec-1 predecessor, distinct owned roots, writer and return caps, single-use probe and VPN evidence, clock conversion, projected expiry, and locked target/marker binding.
- New in v24:
  - the profile rules (§2);
  - the reservation and readback sequence rules (§3.2, §5.2);
  - the `RELEASED_NOT_RUN` fix;
  - `coexistence_evidence_v2` in place of v23's single-decision coexistence validator (§5.3);
  - the ledger-view comparison at launch precheck (§3.1).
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

## 9. Addendum v5.1

Round 4 closed both earlier wording corrections. Round 7 appended two sentences to item 3 of §9. This round rewrites the first of them in place to state the one-sample evaluation and the precedence of the clock stop; all other bytes are unchanged. The sentences cover:
- the pre-spawn clock-consistency check and the clock-evidence stop;
- the monotonic end window for extra attempts.

The previous version is archived as `ADDENDUM_V51_AS_REVIEWED_ROUND6.md`.

## 10. Order of work

1. Code: common, gate and runner v24; stage v17r; supervisor v15; remote v16; accept v15; executor v14; preparer; bindings builder.
2. Tools: `classify_attempt_v1`, `amended_state_v1`, `compute_u_v3`, `estimate_budget_v3`.
3. Server CPU tests:
   - one case per self-check row;
   - the watchdog-startup tests of §2.2;
   - the exit-5, monotonic and reservation tests of §6 and §3.2;
   - the readback walk and failure-phase tests of §5.2;
   - the upload → clock → launch sequence on a policy copy (§3.1);
   - the coexistence coverage cases (§5.3);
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
