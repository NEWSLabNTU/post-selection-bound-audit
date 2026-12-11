VERDICT: PASS
SCOPE_COMPLETE: yes
BLOCKING_COUNT: 0

## Scope Read

**Reviewer.** Claude Opus 5.5, fresh single-turn read-only review. This is a known cross-family review relative to the Codex author. I ran no code and opened no files outside the supplied text. SHA values are taken as printed; I did not recompute them.

**Read in full:**
- `AGENTS.md`
- `USER_CONTINUOUS_AUTHORIZATION_VERBATIM_V1.txt`
- Prior `CLAUDE_REVIEW_CALL_V1/REVIEW_RESPONSE.md` and `CALL_META.json`
- `REAL_EXECUTION_V1/UPLOAD_EXECUTION_REPORT.md` and `UPLOAD_RESULT_AUDIT.json`
- `KBS1/k_bracket_real_v2_upload/ATTEMPT1/SUMMARY.json` and `METHOD.json`
- `formal_k_boundary_v7.py`
- `k_select_input_stream_v2.py`
- `k_select_worker_v4.py`
- `k_select_common_v4.py`
- `k_select_gate_v4.py`
- `k_select_runner_v4.py`
- `k_select_remote_v4.py`
- `test_k_bracket_worker_v4.py` and `WORKER_V4_3cd6cf50/TEST_RESULT.json`
- From `FINALIZED_OPERATIONAL_FIX_V3`: `dependency_lock.json`, `spec.json`, `upload_plan.json`, `read_plan.json`, `read_approval_template.json`, `K_control_request_v2.json`, `K_control_policy_authorized_v2.json`

**Authorized by this PASS.** Only the single one-shot action `k_bracket_real_v2_read` (plan SHA `c77dd129…`), under standing authorization `379a32e2…`. This is the separate fresh PASS that the user wording requires for each server action. It resolves prior finding N3 for the read.

**Not authorized.** K freeze, A4, training, GPU use, B/targets/DB/map access, any retry, or any change to the contract, preregistration or K rules.

## Blocking Findings

None.

## Non-Blocking Findings

**NB1. The read approval template still omits fields that `validate_approval` requires.**
- `read_approval_template.json` lacks:
  - `occupancy_hold_user_guaranteed`
  - `occupancy_released_user_confirmed`
  - `vpn_connected_user_confirmed`
  - `local_awake_user_confirmed`
  - `K_mainline_mutex_released_user_confirmed`
- `k_select_common_v4.validate_approval` indexes these keys directly, so omission fails closed with `KeyError`.
- The placeholders `BIND_AT_EXECUTION`, `PASS_REQUIRED` and `DERIVE_FROM_CLOCK` also fail closed.
- The upload succeeded, so the operator evidently added these fields for the upload approval. Neither the actual upload approval nor the future read approval was supplied.
- Each added value must be traceable to the verbatim authorization:
  - Hold guaranteed and not released, machine awake, and VPN connected are explicit in the verbatim.
  - The mutex flag and the `410`-minute quiet value are inferential.
- `410 × 60 = 24600 ≥ 23760`, so the runner's quiet-window check passes with that value.

**NB2. `RLIMIT_CPU` counts CPU time across all threads.**
- `k_select_remote_v4.main` sets `RLIMIT_CPU = reader_seconds + 5`, which is 21605 s.
- `env -i` drops any `OMP_NUM_THREADS` or `MKL_NUM_THREADS` setting, so multithreaded BLAS could exhaust the CPU budget before the wall budget.
- The outcome is a non-zero exit and `FAILED_NO_RETRY`. That is fail-closed, but it would consume the only authorized read.
- With `max_records = 78450`, this is unlikely, and it is not a regression. It is recorded here as residual risk.

**NB3. Any stderr output fails the read (repeats prior N7).**
- `remote_v4` requires `reader.stderr` to be empty.
- A benign numpy or library warning on real data would therefore turn into `FAILED_NO_RETRY`.

**NB4. The real-data `k_gate` path beyond `validate_frozen_roles` has never run on production bytes (repeats prior N5).**
- Not yet exercised on real data: the pre-K anchor and missing-ego-pose checks, the A-filter binding, and the output-directory check.
- The `formal_k_boundary_v6.py`, `formal_k_run_v6.py`, `formal_data_boundary_v5.py` and `formal_k_bracket_v1.py` sources were not supplied in this package.

**NB5. `runner.validate_result` does not check the envelope status for reads.**
- For `action == "read"` it does not assert `value["status"] == "READ_COMPLETE"`, and it does not assert that `error` is absent.
- In `remote_v4`, `report_b64` is populated only after every `require` has passed, immediately before `status = "READ_COMPLETE"`. So a non-null report implies completion, and this is a hardening gap only.

**NB6. Request text versus code on the gate.**
- The request says the plan, gate, runner, remote, worker v4, stream v2 and v7 "form one fixed-SHA chain".
- `formal_k_boundary_v7.py` is not in `common_v4.FILES`. It is pinned instead through:
  - `spec.module_sha256`
  - worker v4 `REVIEWED`
  - `dependency_lock`
  - `K_code_sha256` in request v2 and `K_tool_sha256` in policy v2
- The spec itself is SHA-pinned by the plan, and the plan by the approval. Closure therefore holds.

**NB7. V0 parents appear in pre-K metadata.**
- `K_control_request_v2.pre_K_checks.missing_ego_pose_scope` lists V0 parent logs.
- This is pre-K report metadata, not an array read.
- `data_artifacts` contains only D0 and A.

**NB8. Upload server timestamps precede local start.**
- The upload's server start (18:17:05Z) is about 158 s earlier than its local start (18:19:43Z).
- This is consistent with a server clock offset. `validate_approval` bounds the offset at ≤3600 s and checks the expiry conversion to within ±1 s. It was not flagged as an anomaly.

## Evidence

**1. Predecessor upload PASS for the same root and spec.**
- `KBS1/.../ATTEMPT1/SUMMARY.json`:
  - `status: PASS`, `retry_performed: false`, `automatic_cleanup_performed: false`
  - `plan_sha256 766dd3f0…` equals the SHA of `upload_plan.json`
  - `runner_sha256 0745a4d9…` equals `chain_sha256["k_select_runner_v4.py"]`
- `UPLOAD_RESULT_AUDIT.json`:
  - `mode: record-result`, `result_status: PASS`
  - `true_authorization_switches_after: []`
  - `non_target_entries_equal: true`
- `gate_v4` record-result:
  - Re-validates `stdout.bin` through `runner.validate_result`. For uploads this requires `verified_uploads` to equal the plan's uploads file by file and `status == "UPLOAD_VERIFIED"`.
  - Then writes `remote_root = plan.remote_root` and `spec_sha256 = plan.reader_spec.sha256` into the entry.
- `upload_plan.json` and `read_plan.json` share the same `remote_root` (`…/k_bracket_real_v2_20261106`) and the same `reader_spec.sha256` (`8dd3c3e2…`).
- `UPLOAD_EXECUTION_REPORT.md` reports 262 verified uploads and no retry, cleanup or reconnect.
- `METHOD.json`: `ssh_launches_max: 1`, `retry: false`, `cleanup: false`, `shell: false`.

**2. Fixed chain and read-side predecessor gate.**
- `read_plan.chain_sha256` equals `upload_plan.chain_sha256`.
- Its entries match the printed SHAs of common (`ccb006fe`), gate (`8d81f7ec`), runner (`0745a4d9`), remote (`04e86548`), worker v4 (`b620c436`), stream v2 (`271f09d3`) and bracket (`d775d132`).
- `common_v4.load_plan` enforces:
  - `chain_sha256` equals live file hashes
  - upload closure equals `dependency_lock` plus `spec.json`
  - `spec.module_sha256` equals all `.py` uploads
- The worker re-hashes every module on the server before any import ("module differs").
- `gate_v4.open` for `plan.action == "read"` requires `all_policy[upload_entry]` to have `status == "PASS"`, the same `remote_root`, and `spec_sha256 == plan.reader_spec.sha256`.
- `gate_v4.open` also requires:
  - the entry is `LOCKED_NOT_STARTED` with `attempts_started == 0`
  - the record directory is absent
  - no other `k_`/`scaleout_` entry is open
  - an approval with `review_status == "PASS"` bound to the plan, request and review SHAs

**3. Freeze-binding defect removed without changing rules.**
- `formal_k_boundary_v7.validate_k_frozen_roles`:
  - re-authenticates the policy bytes
  - requires `input_only_K.control_sha256.freeze == hashes["freeze"]`
  - projects `{"role_freeze": {"sha256": …}}` with a recomputed hash
  - calls the unchanged shared `formal_data_boundary_v5.validate_frozen_roles`
- `v7.k_gate`:
  - swaps `v6.validate_frozen_roles` and `v6.K_FILES` under a main-thread guard and restores both in `finally`
  - passes the original `data` and `hashes` to v6
- `k_select_input_stream_v2.iter_parents` imports `validate_k_frozen_roles` from v7.
- `k_select_worker_v4` imports `k_gate` from v7 and `iter_parents` from stream v2, and uses `scope["frozen_roles"]`.
- No legacy path remains: `test_k_bracket_worker_v4` pops `role_freeze` from the policy and still reaches GO through `write_candidate`/`accept_candidate`.
- Rules, thresholds, candidates and classification are unchanged, by three pieces of evidence:
  - The v6, `formal_k_select_v3`, `formal_k_math_v2` and `formal_k_bracket_v1` SHAs come unchanged from `STABLE_BUNDLE_V2`.
  - Request v2 and policy v2 are bound to `decision 2c73e9b6…` and `preregistration d54aee7d…`.
  - The test asserts the registered `selection.result` is byte-equal to the worker v2 output (populations 31/32), and preserves both STOP cases.

**4. D0/A inputs only, no GPU, no A4 or training.**
- `spec.json`: `read_roles ["D0","A"]`, `A_future_read: false`, `B_access: false`, `mode: PRODUCTION`.
- `worker_v4.run` re-checks the spec fields above and requires `CUDA_VISIBLE_DEVICES == ""`.
- The remote command sets `CUDA_VISIBLE_DEVICES=`, and `remote_v4` checks it.
- `K_control_request_v2.data_artifacts` contains only D0 and A `inputs` catalogs.
- `stream_v2`:
  - requires the role to be in `{D0, A}` and the catalog to cover the complete frozen role
  - checks receipt identity with `numeric_arrays_read_by_receipt false`
  - loads only `INPUT_SPEC` arrays, each bound to a receipt SHA and size
  - never opens exclusions or targets
- No training or A4 entry point appears anywhere in the chain.

**5. Fail-closed authorization and timing; one launch.**
- Runner checks:
  - exact `OPEN_ONCE` state, `attempts_started == 1`, and the exact AUTH switch set for read
  - gate and chain SHAs, then re-validates the approval
  - `approval.expires_at − now > 23760` s
  - quiet-window minutes × 60 ≥ 23760
  - policy equality immediately before SSH
  - a single `Popen` with `shell=False`
- Exceptions produce `FAILED_NO_RETRY`, and `record.mkdir()` refuses reuse.
- `remote_v4`:
  - gate wait is capped at 1800 s and bounded by the server deadline
  - `report.json` and `reader.stderr` are opened `"xb"`
  - reader timeout triggers `killpg` with no retry
  - there are no cleanup or reconnect paths
- `worker_v4.check` calls `check_budget(deadline, auth.expires_at)`.
- K policy expiry is `2026-11-06T23:59:59+08:00`. Upload was recorded at about 02:21+08:00 on 11-06, so a prompt read (at most about 6.6 h) fits comfortably.
- Thresholds in `gate_flags` and in the runner re-check are unchanged constants.

**6. Engineering-only result; K not frozen.**
- Worker v4 hardcodes `actual_K_frozen: False` and `registered_K_rule_unchanged: True`.
- `runner.validate_result` requires all of the following:
  - `actual_K_frozen is False` at the result, completion, selection, selection.result and sensitivity levels
  - `GO_requires_explicit_user_K_freeze is True`
  - status in `{…GO_REQUIRES_USER, …STOP_REQUIRES_USER}`
  - GO/STOP paired correctly with registered status and completion exit
- The user verbatim limits the next step to requesting an explicit K freeze.

## Limits

- **Not supplied:**
  - `formal_k_boundary_v6.py`, `formal_k_run_v6.py`, `formal_data_boundary_v5.py`, `formal_k_bracket_v1.py`, `formal_k_select_v3.py`
  - `formal_data_store_v5.py` and `formal_data_load_v5.py`
  - `generic_coexistence_evidence_v1.py`, `update_execution_policy_gate_v8.py`, `first_d0_server_request_runner_v3.py`
  - the live `execution_policy.json` entries
  - the actual upload approval and the future read approval
  - the pre-K report contents and the real catalogs and receipts
- Invariance of those modules rests on SHA pinning, the prior review's inspection, and the byte-equality test on synthetic data.
- I did not count the 262 upload entries. I relied on runner `validate_result` equality and the report.
- This review is not research evidence. It does not freeze K, unlock any split, or modify the contract or preregistration.