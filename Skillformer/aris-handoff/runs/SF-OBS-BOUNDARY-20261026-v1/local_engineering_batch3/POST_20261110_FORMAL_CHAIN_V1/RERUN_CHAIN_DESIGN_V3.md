# Rerun chain for the diagnostic screen (16 h attempts): design v3

> 中文摘要：针对设计复审第 2 轮（BLOCK，6 项）的修订。第 2 轮已确认第 1 轮的 profile 和"每个动作一条 run"两项关闭。本版改动：
> 1. **改为上传一个新 bundle。** 原 43 个文件逐字节不变，只把 supervisor v14 换成 v15、调度器 v17 换成 v17r。watchdog 从新 bundle 的 v15 文件启动，它的 import 全部来自同一个、已按 SHA 核对的 bundle。
> 2. **放行时刻先记录、后启动。** 调度器先取放行时刻（UTC 和单调时钟各一份），用这个时刻检查门槛，再启动子进程。子进程如果在这个时刻之后 60 s 才开始，就拒绝启动，什么也不写。
> 3. **认定工具自己做以下检查：** 进度是否连续；失败记录与记录器是否一致；有没有第 0 步行；先前每次放行是否都是训练前退回；超时标记是否属于最后一次放行。
> 4. **已认证的终态（WATCHDOG_KILLED、批次失败）按 v5 归入 (四)。** 只有真正未决的情况才算"待定"。台账按状态逐条入账，可以证明没有接触服务器的预留不算尝试。
> 5. **readback 顺序由 gate 强制。** 每次调用都要有新的探针、VPN 记录和时钟测量。
> 6. **共存：**
>    - 保留"未识别进程即拒绝"；
>    - 在 GPU 上的另一主线作业，必须有针对该作业的共存记录，目前只有 CL107；
>    - 新作业需要新的回复。
> 7. **预算估算保留端到端时间和固定开销两项。**

Author: Claude Opus 5.5, 2026-11-10. It supersedes v2 (`RERUN_CHAIN_DESIGN_V2.md`, `f2777f6e…0617`). Reviews: round 1 `CODEX_REVIEW_RERUN_DESIGN_ATTEMPT1/` (BLOCK), round 2 `CODEX_REVIEW_RERUN_DESIGN_ATTEMPT2/` (BLOCK).

**Authority**
- Time-limit amendment v5, approved by the user at about 10:15 local on 2026-11-10 (`aris-handoff/AMENDMENT_REQUEST.md`, last entry).
- The user's instruction, given in the same message, that operational decisions like these are Claude's to make.
- Addendum v5.1 (§9 of the entry), revised with this design (§9 below).

## 1. Changes from v2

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

**Tests** (server, CPU, our own test directory, no GPU):
- **(a) Positive.** A test copy of `a4_dr_bundle`, then remote v16's real launch function with a synthetic one-run spec whose run-one stub ends at once.
  - It must show the watchdog process's command line naming `a4_detached_supervisor_v15.py` in the test bundle.
  - The supervisor must start v17r from the same bundle.
  - A terminal envelope must be produced.
- **(b) Negative: old supervisor.** The same with a test copy of the old bundle, which holds supervisor v14. The launch must refuse `diag_rerun`, since `verify_files` fails on the file set and v14 rejects the stage.
- **(c) Negative: one changed byte.** One changed byte in a bundle file must refuse the launch before `launch.json` is written.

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

### 3.2 Ledger state table (round-2 item 4)

Every policy entry whose name matches the profile's task pattern is in exactly one state. Otherwise the output is `REPORT_USER`.

| State | Policy evidence | Server attempt? | Effect on R |
|---|---|---|---|
| `RESERVED_NO_CONTACT` | `LOCKED_NOT_STARTED` with `attempts_started = 0`; or `NOT_RUN_NO_RETRY` with no runner record folder (the runner creates its record before any SSH, and the gate's close verifies the folder's absence) | no | none; the next reservation k + 1 is allowed |
| `NEVER_STARTED_CERTIFIED` | launch result `LAUNCH_REFUSED` with the remote never-started proof, occupancy `RELEASED_NEVER_STARTED` (existing v23 path) | no training process was spawned | none; next reservation allowed |
| `IN_PROGRESS` | `OPEN_ONCE` or `CLOSED_PENDING_RESULT` | — | no new action until recorded |
| `LAUNCH_ACTIVE` | completed launch (`LAUNCHED`, `LAUNCH_UNKNOWN`, `UNKNOWN_NO_RETRY`) with occupancy in {LAUNCHED, LAUNCH_UNKNOWN, RUNNING_BY_READBACK} | yes, or possibly | R is pending (待定), with its attempt in progress; `AWAIT_READBACK` or `REPORT_USER` |
| `TERMINAL_BATCH` | occupancy RELEASED by an accepted readback with outcome `COMPLETE` | yes | classify R per amendment §2 (§4) |
| `TERMINAL_CERTIFIED_NO_RUN_EVIDENCE` | occupancy RELEASED with outcome `WATCHDOG_KILLED`, `FAILED` or `CHILD_HARD_KILLED` (authenticated terminal with zero census) | yes | class (四), under the existing v5 rule for an accepted attempt that lacks qualifying evidence |

**Rules**
- **Attempt in substance.** R has had its extra attempt exactly when it has an entry in `LAUNCH_ACTIVE`, `TERMINAL_BATCH` or `TERMINAL_CERTIFIED_NO_RUN_EVIDENCE`.
  - The gate refuses a new reservation for R if any such entry exists.
  - It also refuses one if k would exceed 3.
- **Reservations.** k may increase only past entries in `RESERVED_NO_CONTACT` or `NEVER_STARTED_CERTIFIED`. A refusal before contact therefore never consumes the extra attempt, and never blocks R permanently either.
- **Carried fix in gate v24.** When a launch closes as `NOT_RUN_NO_RETRY` with no runner record, the record-result step sets the occupancy to `RELEASED_NOT_RUN`. In v23 that occupancy stays `LAUNCH_UNKNOWN`, which would block every later action.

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
| Guard record (rerun) | `admissions[m].guard`: `sampled_at_utc` (= `started_at_utc`), `sampled_monotonic`, `deadline_monotonic`, `deadline_utc`, `auth_expires_at`, `remaining_supervised_s`, `remaining_auth_s`, `required_s` = T + 660 | the classifier recomputes both remainders from the recorded instants and requires each ≥ T + 600 at `started_at_utc` |
| Overdue | Rerun: `admissions[m].overdue_terminated`. Original: run-level flag, attributed by §4.3 | |
| `training/` absent | Rerun: terminal `training_dir_present`. Original: unavailable | |

**Margin rule for §2.C** (the T_cap ≤ D − 600 s part):
- **Original batch:**

  | Condition | Result |
  |---|---|
  | T_cap ≤ S + I − 300 − 600 | margin certified |
  | T_cap > S + I − 600 | margin proved too short: class (四) |
  | in between | margin unproved: class (四) with the reason `MARGIN_UNPROVED`, and `REPORT_USER` before the classification is used |

- **Rerun:** the recorded `supervised_deadline_utc` is used directly. It is valid only within the receipt interval; outside it, class (四).
- **Authorization expiry:** compared directly in both chains, since it is a recorded instant.

### 4.3 Explicit checks before any exception class (round-2 item 3)

Accept v14 can pass a BATCH_TERMINAL envelope while a run's failure evidence is marked `FAILURE_PREFIX_EVIDENCE_INVALID`, or while an `UNKNOWN` run's files have only been matched against their pins. The classifier therefore re-parses the authenticated bytes itself. Any parse or check failure means the evidence is missing for that purpose.

**Progress.** `training/diagnostics/steps.jsonl` must satisfy all of the following:
- it is UTF-8 and every line is one JSON object of the recorder's step schema (`formal_s6_diag_record_v1`);
- the file ends with a newline (otherwise "无法确定");
- the updates are exactly 1, 2, …, N_s with no gap or repeat;
- `TRUNCATED.json` is absent.

Only then may route (ii) use N_s + 50 < 19,200.

**Agreement (G).** If the failure record exists, it must agree with every `failure` row in `diagnostics.jsonl` in `error`, `phase` and `last_completed_update`. No step, diagnostic, validation or curve update may exceed the failure record's `last_completed_update`.

**Step-0 row (route (二)).**
- `diagnostics.jsonl` must parse completely.
- It must contain no row whose update is 0 (no `step0` row).
- There must be no step rows, no diagnostic rows and no prefix curve.

**D1–D4.** Checked on the same parsed bytes.
- When a definitive failure (D) and missing evidence ((四)) both apply, the report names both.
- Both mean "确定失败" for amendment §4.

**Final-admission linkage.** All of the following must hold, or the result is class (四):
- the admissions are numbered 1…n with no gaps;
- the run status agrees across `batch_state.json`, `batch_result.json` and the terminal;
- `exit_code` of row n equals `runs[R].exit_code`;
- the pinned child logs are exactly `child_a1…an_std{out,err}.bin`;
- `gpu_checks_a<m>` exists only for m ≤ n;
- **every earlier admission m < n ended as a pre-training refusal:**
  - `exit_code` is 3, its stdout's last line is the JSON `INSUFFICIENT_GPU_MEMORY_DO_NOT_START` refusal, and its `gpu_checks_a<m>` observation decision is `INSUFFICIENT` or `UNKNOWN` (the v14 `admission_decision` rule);
  - or, for reruns only, `exit_code` is 5 with the late-spawn refusal line (§6).

**Overdue attribution.**
- **Rerun:** v17r writes `overdue_terminated` on the admission row, so only `admissions[n].overdue_terminated` counts.
- **Original batch:** v17 writes the flag at run level, before it looks at the exit code. The flag counts for admission n only if every earlier admission ran for less than T + 120 s − 60 s, measured as `finished_at_utc − started_at_utc`. An admission becomes overdue only after T + 120 s, so in that case none of the earlier ones can have set the flag. Otherwise the overdue route is not used; the stderr line and the failure record remain available as termination evidence.

**Directory absence.** Unavailable for the original batch. For a rerun it is used only when `training_dir_present = false` and the linkage holds.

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
  - the signal, unknown-process, storage and batch-evidence scopes, word for word.
- `user_reply_verbatim`: the user's explicit reply.
- the quiet question and answer, when refreshed.
- the pin of the per-action review PASS (Codex relay or API reviewer gpt-6-astra xhigh with the ARIS prompt; the reviewer's identity is recorded).

**Validity.** The approval is valid from the reply until that rerun's terminal acceptance, and for at most 7 days. Each executor invocation assembles its own approval document with an expiry inside that validity and inside the quiet window. The executor's factual sentences go in a separate field, not in the user's words. Earlier delegation texts are never used.

### 5.2 Readback sequence and per-invocation evidence (round-2 item 5)

Gate v24 opens `<task>_r<i>` only if all of the following hold:
- The target is the launch entry with the same prefix. Its plan equals the readback plan's `target_plan`, its marker equals the one recorded at launch, and its occupancy is active.
- **i = 1:** no readback entry of this target exists.
- **i = 2 or 3:**
  - entry `<task>_r<i−1>` exists, is closed (`execution_forbidden`, no active action, `completed_action = task-readback`) and has the same target entry and marker;
  - its recorded outcome is eligible: `RUNNING_BY_READBACK`, `UNRESOLVED`, or a runner transport failure (`READBACK_FAILED` with no verified wire);
  - no `<task>_r<j>` with j ≥ i exists.
  - After a terminal outcome the target is released, so no further readback can open.
- After `_r3` without a terminal acceptance, the output is `REPORT_USER`. An active occupancy then blocks every launch.

**Per invocation** (upload, launch and each readback):
- a fresh single-use probe;
- a VPN record;
- a clock measurement taken for this invocation, single-use and recorded with its label. The 24 h validity of v23 can lapse inside a 40 h window, so each invocation gets a new measurement; the approval names these measurements;
- the approval-window, quiet-window and freshness checks of v13 at init, open and runner.

**Timing (operational).** Claude runs `_r1` when the read-only monitor shows the batch terminal or the window's end has passed. It runs `_r2` and `_r3` only after a further monitor check.

### 5.3 Coexistence and preflight refusals (round-2 item 6)

The executor refuses before init, and the attempt is not used, if either of the following holds:

- **P1 (kept from v13).** The probe shows a same-account process that is none of:
  - this probe's own chain;
  - an allowed system or user-session process (v13 `ALLOWED`);
  - an other-mainline process (command line under `/mnt/disk1/thsxw/unitraj_av2_v1`).

  A preflight never proceeds past such a process. The four-field retention rule applies only to cleanup scans.
- **P2 (new).** An other-mainline process holds GPU memory (its PID is in `===APPS`), and its job is not covered by a job-specific coexistence record.
  - **The job** is the path segment `code/task_<JOB>/` in its command line, for example `task_CL107_formal_v3`. A GPU-holding PID without such a segment is uncovered.
  - **Covered today:** `task_CL107_formal_v3`, by `OTHER_MAINLINE_COEXISTENCE_DECISION_V3.json` and the CL107 reply ("CL107接受共卡……").
  - **A later job J** is covered only by a new record `OTHER_MAINLINE_COEXISTENCE_<J>_V1.json`, which binds:
    - the other mainline's reply about J, relayed by the user and saved verbatim;
    - the user's 11-09 bottom line;
    - J's identifying path segment.
  - That record enters the per-action review. Until it exists, the launch is refused and Claude asks the user for the reply.

**Other-mainline processes that hold no GPU memory** (for example the CL98 production entry and data rsync seen in the probe):
- They are covered by the user's bottom line of 2026-11-09:

  > 后续所有的任务只要不kill另一主线的进程就行……我们这边可以挤占资源，不kill就行。

- They are listed in the approval record and never signalled.

**Approval fields.**
- `other_mainline_server_action_running` is true when any other-mainline process is present.
- `other_mainline_gpu_job_or_waiter_running` is true when any of them holds GPU memory. In that case the coexistence fields must bind a record covering every observed GPU job.

**Free GPU memory.** The launch also requires at least 10,240 MiB free at the probe (v2).

## 6. Admission guard and window (round-2 item 2)

**Stamp-then-spawn (stage v17r).** At each admission, including readmissions:
1. Take the stamp `t_s`: `datetime.now(timezone.utc)` and `time.monotonic()`, read back to back.
2. **Guard on that sample:**
   - `D_mono − t_s.mono ≥ T + 660`;
   - `D_utc − t_s.utc ≥ T + 660`, where `D_utc` is `supervised_deadline_utc`, written once at start;
   - `expiry − t_s.utc ≥ T + 660`.
   - If any of them fails, admit nothing more; the run becomes `NOT_STARTED_DEADLINE`.
3. Record the admission row: `started_at_utc = t_s.utc`, `started_monotonic = t_s.mono`, and the `guard` fields of §4.2.
4. Spawn run-one with `--admitted-at-unix t_s` and `--spawn-limit-seconds 60`.
5. **Late-spawn refusal in run-one.** At its first statement after `load_closure`, before any data, GPU or `training/` access, run-one checks `time.time() − admitted_at ≤ 60`.
   - If the check fails, it prints the refusal line `SPAWN_LATE_REFUSED_BEFORE_TRAINING` and exits with code 5, having written nothing.
   - The scheduler treats code 5 with `training/` absent like code 3: readmission under a fresh guard, counted against `max_admissions`.

**Why this closes item 2**
- **One sample.** The guard and the classifier use the same instant, `started_at_utc`, so §2.C's T_cap ≤ min(D, expiry) − 600 s holds by construction. The extra 60 s covers the wall-versus-monotonic difference between the start-time conversion of D and the stamp.
- **No late start.** A delayed spawn cannot begin training after the condition ceases to hold, because the child refuses after 60 s.
- **End window.** The child's own deadline is `started_child + T`, where the child started between t_s and t_s + 60 s. So its end lies in [T_cap, T_cap + 60 + 137 s] ⊂ [T_cap, T_cap + 600 s]: 120 s child grace, 10 s overdue grace, 2 s log join and at most 5 s poll.
- **No cut by D.** The end also comes before D − 400 s, so the batch deadline cannot cut the run.

**Window (unchanged from v2).**
- W = 24 h by default; it may be lowered to fit the quiet window, never below 4 h.
- `action_seconds` = W + T + 660: 144,660 s by default, 72,660 s at the minimum W.
- Plus the plan's transport margins.
- The run authorization and the quiet window cover the whole action.
- The first rerun approval asks for a fresh quiet confirmation, because the current one ends at 2026-11-12T10:15Z.

## 7. Supervisor v15, remote v16 and accept v15 (summary)

**Supervisor v15**
- Supports only `diag_rerun`.
- Takes the run count from the spec, which must be 1.
- Runs `a4_remote_stage_v17r.py` from its own bundle.
- Adds `training_dir_present` (`lstat`) to each run's class.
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

The §9 text in `AMENDMENT_REQUEST.md` is rewritten in place to match this design; the bytes before §9 are unchanged. The changes from the round-2 version:
- v17r and supervisor v15 travel in a new bundle;
- the guard is taken on the stamp before spawn, with the 60 s late-spawn refusal;
- certified terminals without run evidence go to (四), and only non-terminal outcomes stay pending;
- the reservation rule;
- the unproved-margin handling for the original batch.

## 10. Order of work

1. Code: common, gate and runner v24; stage v17r; supervisor v15; remote v16; accept v15; executor v14; preparer; bindings builder.
2. Tools: `classify_attempt_v1`, `amended_state_v1`, `compute_u_v3`, `estimate_budget_v3`.
3. Server CPU tests:
   - one case per self-check row;
   - the watchdog-startup tests of §2.2;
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
