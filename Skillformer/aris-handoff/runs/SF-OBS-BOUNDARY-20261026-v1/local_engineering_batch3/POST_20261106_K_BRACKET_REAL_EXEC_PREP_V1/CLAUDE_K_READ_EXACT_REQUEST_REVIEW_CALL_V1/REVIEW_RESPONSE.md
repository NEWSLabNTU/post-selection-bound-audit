VERDICT: PASS
SCOPE_COMPLETE: yes
BLOCKING_COUNT: 0

## Scope Read

I checked all seven obligations in `CLAUDE_K_READ_EXACT_REQUEST_REVIEW_V1.md` against the supplied files:

- **Under review:**
  - `K_BRACKET_READ_EXECUTION_REQUEST_V1.md` (`76abf5…`)
  - `K_BRACKET_READ_POLICY_INIT_DRAFT_V1.json` (`b159ea…`)
- **Upload evidence:**
  - `K_BRACKET_UPLOAD_EXECUTION_V1/{K_BRACKET_UPLOAD_ENGINEERING_ACCEPTANCE_REPORT_V1.md, APPROVAL.json, RESULT_AUDIT.json}`
- **Prior reviews:**
  - `CLAUDE_FINALIZED_PACKAGE_REVIEW_CALL_V1/REVIEW_RESPONSE.md` (`54d317…`)
  - `CLAUDE_K_OPERATIONAL_FIX_REREVIEW_CALL_V2/REVIEW_RESPONSE.md` (`9bb5d7…`)
- **Fixed bundle:**
  - `FINALIZED_REAL_BUNDLE_V2/{spec.json, dependency_lock.json, upload_plan.json, read_plan.json, read_approval_template_v2.json}`
  - `K_CONTROL_POLICY_AUTHORIZED_V1.json`
  - `clock_measurement.json`
- **Reviewed chain:**
  - `k_select_common_v3.py`, `k_select_gate_v3.py`, `k_select_runner_v3.py`
  - `k_select_remote_v3.py`, `k_select_worker_v3.py`, `formal_k_bracket_v1.py`
  - `tools/generic_coexistence_evidence_v1.py`

## Blocking Findings

None.

## Non-Blocking Findings

1. **The request does not cap the approval `expires_at` at the exact K authorization expiry, and it does not state a latest start time.**
   - `K_CONTROL_POLICY_AUTHORIZED_V1.json` `input_only_K.expires_at` is `2026-11-06T23:59:59+08:00`.
   - `k_select_common_v3.validate_approval` does not compare the approval's `expires_at` with that value. Only the worker's `check_budget` (in `formal_k_boundary_v6`, not supplied) enforces it, and only server-side, during the run.
   - An approval whose expiry falls after the K authorization would pass gate `open`. The worker would then fail mid-run. That outcome is fail-closed, but it consumes the single attempt.
   - Recommendation: require `approval.expires_at ≤ 2026-11-06T23:59:59+08:00`. Under that cap, the runner's `> 23760 s` check means the runner must start no later than about `2026-11-06T17:23:59+08:00`. The request should state this explicitly.

2. **The server-side margin is about 1 s short in the worst case.**
   - The runner guarantees `expires_at − now_local > 23760`.
   - The server cutoff is `server_expires_at − (ceil(0.906) + 30 + 300) = expires + offset − 331` (`k_select_runner_v3.run`).
   - In server time, the remaining budget at SSH start is therefore `> 23429 s`.
   - After a gate wait just under 1,800 s, `k_select_remote_v3.main` requires `time + 21600 + 30 < deadline`, i.e. more than 21,630 s remaining. The worst case leaves about 21,629 s.
   - The failure mode is a fail-closed refusal ("insufficient server authorization time") before the worker starts, but it still consumes the attempt.
   - The upload's gate released after two samples (about 30 s), so this is unlikely in practice. A few minutes of extra approval margin would remove the edge case.

3. **Approval `review_response_sha256` should bind this review.**
   - The init draft's `review_response_sha256` is `9bb5d7…`, which is the operational-fix review.
   - The validator only checks the value's 64-hex shape.
   - For provenance, the read approval should bind the response to this exact-request review rather than the prior one.

4. **The live policy was not supplied.**
   - The predecessor state is evidenced only by `RESULT_AUDIT.json` (`policy_sha256_after 8b9ae8…`, `result_status PASS`) and the acceptance report.
   - Gate `open` re-checks the live predecessor fields itself, so any mismatch fails closed.

## Evidence

**1. Scope limited to D0/A input arrays.**
- `spec.json` has:
  - `read_roles ["D0","A"]`, `A_future_read false`, `B_access false`;
  - `max_records 78450`, which equals 60,830 + 17,620;
  - `max_seconds 21600`.
- `k_select_common_v3.load_plan` and `k_select_worker_v3.run` both enforce these values.
- The worker additionally enforces:
  - `CUDA_VISIBLE_DEVICES == ""`, which the runner's `env -i … CUDA_VISIBLE_DEVICES=` command sets;
  - the `REVIEWED` module set;
  - the module SHA closure;
  - `validate_frozen_roles`.
- The request explicitly excludes B, targets, DBs, A future data, GPU, A4 and training.

**2. Same-root upload predecessor.**
- `k_select_gate_v3.run` (`open`, action `read`) requires the `upload_entry` policy entry to have:
  - `status == "PASS"`;
  - `remote_root == plan.remote_root`;
  - `spec_sha256 == plan.reader_spec.sha256`.
- `record-result` writes those two fields from the upload plan.
- `upload_plan.json` and `read_plan.json` share:
  - `remote_root` `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/k_bracket_real_v1_20261106`;
  - `reader_spec.sha256` `0ebffb…`;
  - an identical upload map.
- On the read path, the remote does not `mkdir`. It requires `root.is_dir()` and then a per-file `st_nlink==1`/SHA readback, which `validate_result` cross-checks against `plan.uploads`.

**3. The 396-minute quiet window is correct.**
- The runner computes `seconds = 1800 + 21600 + 60 = 23460`.
- It requires both of the following:
  - `expires_at − now > 23460 + 300 = 23760`;
  - `quiet_minutes × 60 ≥ 23760`.
- 23760 / 60 = 396 exactly.
- This matches the request and `minimum_quiet_minutes: 396` in the init draft.

**4. Clock and expiry rules stay fail-closed.**
- `validate_approval` checks:
  - clock schema and contract;
  - `round_trip ≤ 10` and `|offset| ≤ 3600`;
  - clock age ≤ 86,400 s, with the pinned clock taken at `2026-11-05T16:39:31Z`, so it is fresh until `2026-11-06T16:39:31Z`, after the K authorization expiry;
  - an unexpired `expires_at`;
  - the `server_expires_at` conversion within ±1 s.
- It runs at gate `open` and again at runner start and immediately before SSH.
- The worker's `check_budget` enforces the K authorization expiry server-side.

**5. No result can freeze K.**
- `k_select_runner_v3.validate_result` requires `actual_K_frozen is False` at the result, completion, selection, selection.result and sensitivity levels.
- It also requires `GO_requires_explicit_user_K_freeze is True` and `registered_K_rule_unchanged is True`.
- `formal_k_bracket_v1` and the worker hard-code `actual_K_frozen False`.
- Gate `record-result` only records the status. The request repeats that a GO result does not freeze K and does not authorize A4 or training.

**6. Locked init, one-shot execution, close before read.**
- Gate `init` writes `LOCKED_NOT_STARTED`, `attempts_started 0`, `execution_forbidden true`, all `AUTH` switches false, and a pinned request.
- The draft's request SHA matches this request (`76abf5…`).
- `open` requires:
  - `attempts_started==0`;
  - an absent record directory;
  - no other K/read entry open (the upload entry is closed with `execution_forbidden=true`);
  - a validated approval.
- The runner:
  - launches one `Popen` with `shell=False`;
  - creates the record directory with `record.mkdir()` without `exist_ok`;
  - writes files with `xb`;
  - has no retry or cleanup paths.
- `close` must precede `record-result`, matching request step 4.

**7. Upload evidence is sufficient for the predecessor check.**
- `RESULT_AUDIT.json` shows `target_entry k_bracket_real_v1_upload`, `result_status PASS`, `true_authorization_switches_after []`, and `policy_sha256_after 8b9ae8…`.
- That SHA equals the draft's `expected_real_policy_sha256_before_init`.
- The acceptance report shows:
  - 261 of 261 files verified, with 0 mismatches;
  - empty stderr;
  - read `uninitialized`.
- The upload approval (`a98a34…`) was action-scoped to `upload`, with a 60-minute quiet window.
- Nothing in the upload evidence or gate code treats the upload PASS as authorization for the read. Read requires its own `open` with a new approval.

## Limits

- **Not supplied, so not reviewed:** live `execution_policy.json`, `formal_k_boundary_v6.py` (`check_budget`, `k_gate`), `update_execution_policy_gate_v8.py`, `first_d0_server_request_runner_v3.py`, `k_select_input_stream_v1.py`, the runner `SUMMARY.json`, and remote file bytes.
- **No code was run.** SHAs are taken from the document headers.
- **What this PASS covers:** only that the exact read request and init draft faithfully bind the reviewed artifacts and the upload predecessor, and that they preserve fail-closed handling.
- **What this PASS does not authorize:**
  - policy init or open, or server connection;
  - the numeric-array read;
  - a K freeze, A4, GPU use or training.
- Each of those still requires the user's explicit, separately bound approval. K remains unfrozen.