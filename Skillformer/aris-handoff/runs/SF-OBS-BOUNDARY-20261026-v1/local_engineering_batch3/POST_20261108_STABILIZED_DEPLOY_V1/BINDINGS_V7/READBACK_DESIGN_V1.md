# Raw readback preparation (executor v8, BINDINGS_V7), 2026-11-08, Claude Opus 5.5

User instruction verbatim (2026-11-08 ~11:20 local): "先准备 readback".

State:
- upload PASS;
- raw launch LAUNCHED, remote RUNNING since 03:10Z server time (`EXECUTION_V7/EXECUTION_SUMMARY_20261108.md`);
- live policy `c4427dbf…`.

This round only prepares and tests locally. Nothing is executed on the server.

Changes from the reviewed executor v7 (`ba199a5b…`, Codex attempt 7 PASS) to executor v8 (`f0bac70a…`). The rest of
v7, including every rule and fix from reviews 1–7, is unchanged.

Case names are keys in `BINDINGS_V7/EXECUTOR_V8_TEST_RESULT.json.txt` (158 cases, PASS) and
`BINDINGS_V7/DRY_WALK_EXECUTOR_V8_RESULT.json.txt` (A–H, R1, R2, PASS).

## 1. Readback binding

`BINDINGS_V7/RAW_READBACK_FINAL.json` (`aead9d2c…`) is the reviewed draft `DEPLOY_DRAFTS_V5/RAW_READBACK_DRAFT.json`
(`7e04902b…`) with exactly two changes:
- the status is READY;
- the target pin is the one the live policy recorded for the launched raw task: `BINDINGS_V6/RAW_LAUNCH_FINAL.json`
  `8d6c25c3…`.

The builder asserts both: the field diff is only `/status` and `/payload/target_plan*`, and the pin equals the policy's.
Everything else comes from the draft: limits (action_seconds 300, local hard 907 s, return 64 MiB), proc scope, legacy
false, root.

The readback approval text carries `PROC_SCOPE`, `UNKNOWN_SCOPE` and `LOG_SCOPE` verbatim, as `validate_approval` requires
for a readback. Upload and launch plans are the V3–V6 bytes, kept so one executor serves all three.

## 2. The clock record is an input

The existing clock record expires at 07:29Z. The readback needs a fresh measurement from the existing reviewed clock tool
(`scaleout_clock_runner_v8.py`, gate v7, remote command only `/usr/bin/date -u +%s.%N`), as a separate approved action.

**Rule.** The executor accepts a clock label only when all of these hold:
- the label is a plain name and its directory lies directly under `CLOCK_GENERIC_V1`;
- the live policy's entry for that label is the clock tool's record: schema, bound entry name and record root, status
  `RESULT_PASS_RECORDED`, result PASS, locked, one attempt, one result;
- `CLOCK_MEASURE_ATTEMPT1/SUMMARY.json` has the SHA recorded in that result and status
  `CLOCK_MEASURE_PASS_PENDING_ACCEPTANCE`;
- `clock_measurement.json` equals the summary's `result`.

The gate still checks age (at most 86,400 s), round trip and offset. Live mode requires the real root and no TEST label.

Tests:
- `refused_clock_label_path`, `refused_clock_entry_absent`, `refused_clock_entry_not_pass`, `refused_clock_root_mismatch`,
  `refused_clock_summary_sha_mismatch`, `refused_clock_measurement_not_summary_result`;
- `live_policy_refuses_test_clock_root`;
- `stale_clock_refused_before_gate`.
- The real entry `scaleout_clock_remeasure_raw1107b` passes `check_clock` and gives `b91c1363…`, the record used for
  today's launch.

## 3. Policy precheck for the readback

**Rule.** No open entry. The set of active occupancies must equal exactly `{the readback's target}`, and for upload and
launch the empty set.

Tests:
- `readback_without_active_target_refused`;
- `readback_with_other_active_occupancy_refused`;
- `readback_entry_present_refused`;
- `active_occupancy_refused` (upload).

## 4. Reconcile after READBACK_PASS

After record-result, if the readback entry is `READBACK_PASS`, the executor runs the gate's `reconcile` once. Its before-SHA
is the record-result audit's after-SHA, and its audit must name the target entry. Reconcile is not attempted after
`READBACK_FAILED` (the gate would refuse). A failed or interrupted reconcile is recorded; the readback stays registered and
the target unresolved, and nothing is retried.

**Final check for the readback:**
- status `READBACK_PASS`;
- the summary SHA;
- locked, hold kept;
- the target `remote_occupancy` is `RELEASED`, with `terminal_by_readback.readback_entry` equal to this readback and an
  outcome in the chain's `RELEASE_OUTCOMES`.

A FAILED training outcome is a valid terminal result: it is released and preserved as a negative result.
`RUNNING_BY_READBACK` is not success.

Tests:
- `readback_complete_reconciled_released`;
- `readback_failed_outcome_is_terminal_and_released`;
- `readback_still_running_not_success`;
- `readback_failed_no_reconcile_occupancy_kept`;
- `readback_reconcile_2_recorded`, `readback_reconcile_bad_audit_recorded`, `readback_reconcile_interrupt_recorded`.

Dry walk with the real gate and runner:
- R1: COMPLETE, then the real reconcile releases with outcome COMPLETE;
- R2: altered curve, `READBACK_FAILED`, no reconcile, occupancy stays `LAUNCHED`.

## 5. Readback only after training has ended

The chain has one readback entry per stage. A readback while the task still runs would record `RUNNING_BY_READBACK` and
leave no further readback entry without new chain versions. The existing probe rule covers this: every same-account
process outside the allow-list stops the action. The detached watchdog, supervisor, stage and trainer all run under the
account and are therefore visible.

On a normal end, the supervisor writes `result.json` and notifies the watchdog. The watchdog's census then finds the tree
gone, it writes `watchdog.json` (NOT_NEEDED) and exits, so no task process remains. Expected end: H=19,200 at about 1.14 s
per update plus validation, roughly 09:30–10:30Z. The remote hard limit is 36,000 s from start.

## Execution order once reviewed (not before training ends)

1. A fresh clock measurement with the existing clock tool (its own entry, approval and method record).
2. A fresh read-only probe and Claude's inspection. Any task process means stop and wait.
3. `vpn_record_v2.py begin`, the escalated bare `rasdial`, then `finish`.
4. `execute_delegated_action_v8.py raw_readback <review> <probe> <vpn> <clock>`, run in the background (runner wall up to
   656 s).
