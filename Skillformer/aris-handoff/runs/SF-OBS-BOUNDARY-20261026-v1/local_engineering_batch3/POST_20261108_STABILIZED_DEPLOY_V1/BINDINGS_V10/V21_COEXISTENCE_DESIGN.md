# v21 readback coexistence with CL107 (executor v11, BINDINGS_V10), 2026-11-08, Claude Opus 5.5

## User decisions, verbatim (2026-11-08, Claude Code session)

- **About 17:35:** "CL107这个是正式训练，大约要训练至少3-5天，`CL107`这个任务是接受共卡的，我们的进程不会影响到他（因为其他组会也会使用服务器）。我的建议是不要等它跑完，选择并行"
- **About 17:40** (the reply about CL107, given by the user): "CL107接受共卡，为launch发布，不依赖ssh，你方的ssh不会影响本进程"
- **About 17:50:** "107要训练很多天，我们等不了，如果目前的链条读不了，那就只能修订了"
- **Earlier:** "待会需要复审的话就采用codex复审，你弄好直接发我就行，我来发给codex"

## State

The read-only probe at 17:29 (`SERVER_PROBES/clock_20261108T1730`) found two things:

- The other mainline's CL107 is training on the GPU (since about 13:57 local, about 10 GB).
- None of our a4 processes are left, so the raw task has ended.

The clock was measured with the existing tool, with running=true coexistence evidence: entry
`scaleout_clock_remeasure_rb1108a`, PASS, offset −161 s. The live policy is `8b336a51…`, and the raw task is still LAUNCHED.

## Why a revision is needed, and why it is small

The reviewed v20 chain requires `other_mainline_gpu_job_or_waiter_running_user_confirmed` to be false for every action.
With CL107 on the GPU that would be untrue. The rule sits in `a4_action_common_v20.validate_approval`, and the v20 chain
fingerprint (`chain_sha256`) is bound into both the launched raw plan and the readback plan, so editing any v20 file would
invalidate those plans.

v21 therefore leaves every v20 file unchanged. It adds three files around them, in the same pattern as the clock gate v7
wrapping v5:

- **`a4_action_coexist_v21.py`** (`4b3a8c66…`) does four things:
  - checks the v20 common, gate and runner and the generic coexistence evidence v1 against their reviewed SHA-256 before
    use;
  - replaces only `a4_action_common_v20.validate_approval` in the process;
  - when the approval says no other-mainline GPU job runs (false), the v20 function runs exactly as before;
  - when it says one runs (true), it is accepted only if all of these hold, and then the v20 function runs on a copy with
    that one field set to false, so every other v20 check applies unchanged:
    - the action is `task-readback` (no GPU use);
    - `other_mainline_server_action_running` is true;
    - evidence v1 validates the bound decision and its repeated fields;
    - the decision's sibling `OTHER_MAINLINE_REPLY_V1.md` is plain, at most 1 MiB, and has the decision's reply SHA.

  Launch and upload keep the v20 rule. The approval file keeps the true value.
- **`a4_action_gate_v21.py`** (`6c2bc679…`) and **`a4_action_runner_v21.py`** (`843cda4c…`) load the coexistence module,
  then the reviewed v20 gate or runner after its SHA check, and run the v20 `main`. The command lines are the same. The
  runner's SUMMARY still records the v20 runner's own SHA, which record-result checks.

## Executor v11 (`690a5a2d…`) = executor v10 plus the following

- **Gate and runner:** it calls the v21 entries.
- **Review binding:** the review's request record must also cover the three v21 files and the three coexistence files in
  the bindings: the decision, the reply and `COEXISTENCE_PROCESSES.json`. The decision and the process list must bind each
  other, and the decision must bind the reply.
- **Readback probe:** for the readback only, the probe may also show exactly the processes in
  `COEXISTENCE_PROCESSES.json`. Each has exact comm and args and a maximum count:
  - `job_formal.py`: 1;
  - `train_entry.py`: 1;
  - `pt_data_worker`: 8 (4 observed).

  These come row for row from the 17:29 probe. Those processes may hold the GPU; any other same-account GPU process is
  still refused.
- **Approval fields follow what the probe saw:**
  - With CL107 present, `other_mainline_server_action_running` and `other_mainline_gpu_job_or_waiter_running` are true, the
    coexistence fields bind the decision (path in the bindings), and the R1 sentence uses the coexistence template (CL107
    rows and GPU MiB seen).
  - Without CL107, both fields are false, the coexistence fields are null, and the v20 path applies.
- **Upload and launch:** unchanged. They have no allow-list, and CL107 makes them refuse.

## Bindings V10

- **Plans:** the V7–V9 bytes (the readback plan is still `aead9d2c…`).
- **Coexistence decision:** `02971533…`, a copy of `POST_20261108_CL107_COEXISTENCE/CL107_COEXISTENCE_DECISION_V1.json`.
- **Reply:** `ba390d26…`, which states that it was relayed by the user.
- **Process list:** `COEXISTENCE_PROCESSES.json` `3f76d3a7…`, which names its source probe.
- **Texts:** they name executor v11 and the v21 entries, and add the user's latest instructions.

## Evidence

**Tests.** `test_execute_delegated_action_v11.py`, 196 cases, PASS (`BINDINGS_V10/EXECUTOR_V11_TEST_RESULT.json.txt`). The
174 v10 cases are kept, plus:

- `readback_alongside_cl107_running_and_gpu_true_bound`;
- `readback_without_cl107_takes_the_v20_path`;
- `upload_with_cl107_refused`;
- `readback_refused_cl107_args_changed`, `readback_refused_cl107_too_many_workers`,
  `readback_refused_other_same_account_gpu_process`;
- `review_refused_record_without_gate_v21`, `_runner_v21`, `_coexist_v21`, `_decision`, `_processes`;
- `review_refused_reply_drift`;
- a unit table for the v21 check:
  - `v21_readback_with_bound_job_runs_v20_on_gpu_false_view`;
  - `v21_gpu_false_passes_through_unchanged`;
  - refused, without ever reaching the v20 function: `launch_with_gpu_job`, `upload_with_gpu_job`, `running_false`,
    `decision_sha_differs`, `job_name_differs`;
  - `v21_refused_reply_sha_differs`, `v21_refused_reply_missing`;
  - `v21_refuses_changed_v20_file`.

**Dry walk.** `dry_walk_executor_v11.py`, A–H and R1–R7, PASS (`BINDINGS_V10/DRY_WALK_EXECUTOR_V11_RESULT.json.txt`). The
gate runs as a real `a4_action_gate_v21.py` child process and the runner through `a4_action_runner_v21`. R7: the probe shows
the CL107 rows (one on the GPU); the approval says true and binds the decision; the real v21 gate opens; the readback and
the reconcile release with COMPLETE. The live policy is unchanged.

**Test-only launch plan.** The executed raw launch's authorization (expires 2026-11-08T17:00Z) no longer leaves a
36,575 s window, so the tests and the dry walk launch a plan made by `test_launch_plan_v1.py`. It is the reviewed draft,
built like the real one; its only difference is expires_at three days ahead. The dry walk reads back that plan. This
affects the tests only; the real readback targets the real launched plan.

**Path lengths** (absolute, all files): test tree 243, dry-walk tree 244, production run record 228. All are under 260.

## Not changed

The contract, the preregistration, every v20 chain file, the readback plan bytes, the clock tool, the probe tool and the
VPN recorder are unchanged.
