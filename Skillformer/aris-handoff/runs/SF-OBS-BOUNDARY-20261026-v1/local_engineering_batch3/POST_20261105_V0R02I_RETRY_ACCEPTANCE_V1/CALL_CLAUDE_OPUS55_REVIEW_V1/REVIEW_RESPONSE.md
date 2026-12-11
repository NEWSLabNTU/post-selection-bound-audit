VERDICT: BLOCK
SCOPE_COMPLETE: yes
BLOCKING_COUNT: 2

## Scope Read

I reviewed all six requested items against the supplied text only:

- **Adapter:** `POST_20261105_V0R02I_RETRY_ACCEPTANCE_V1/validate_v0_retry_acceptance_v1.py`
- **Tests:** `test_validate_v0_retry_acceptance_v1.py`
- **Report:** `V0R02I_LOCAL_RETRY_ACCEPTANCE_REPORT_V1.md`
- **Acceptance spec and result:** `V0R02I_RETRY_ACCEPTANCE_SPEC_V1.json`, `V0R02I_RETRY_ACCEPTANCE_RESULT_V1.json`
- **Runtime evidence:** batch summary, plan, handshake, limits, receipt, worker result and argv, worker request, retry approval
- **Pre-run validator:** pre-run validation spec and result, `tools/validate_v0_retry_bundle_v2.py`
- **Pinned validator chain:** full-batch validators v5, v4, v3, v2 and v1
- **Tools:** `formal_extraction_ledger_v2.py`, `formal_parent_receipt_v4.py`
- **Control upload:** summary, outcome and stdout transcript
- **Ledger digest:** used as a convenience only, not as the source of truth.

## Blocking Findings

**B1. The pre-run bundle-validator result is not bound to the executed runtime evidence.**
- **Location:** `validate_v0_retry_acceptance_v1.py`, function `validate_retry_bundle_precheck`.
- **What the code and report claim:**
  - The code comment says the adapter will "validate every identity that connects that immutable pre-run result to the executed runtime evidence below."
  - The report says it checks the result's 父日志 (parent log) and plan.
- **What the code actually checks:** only internal consistency of the result.
  - `result.plan_sha256 == validation_spec.plan.sha256`
  - `retry_parent == parent_order[0]`
  - The retry approval SHA, status, and the not-authorized / not-connected / no-arrays flags.
- **Bindings that are never compared:**
  - `result.plan_sha256` against `spec["runtime_plan"]["sha256"]` or `batch_summary.plan_sha256`.
  - `result.retry_parent` against `row["parent_log"]`.
  - `result.latest_ledger_revision` (268) against `pre["revision"]` or `spec["pre_ledger"]`.
  - `result.start_cutoff_utc` against the computed `cutoff`.
  - `result.worker_sha256` against `runtime_plan["remote_worker"]["sha256"]`.
  - `worker_checks[0].request_sha256` (worker request 648b…) against `job["worker_request"]["sha256"]`.
- **Unused pin:** `spec["retry_bundle_validator"]["path"]` is never read. Only its SHA is compared to a constant.
- **Consequence:** an acceptance spec could pair a valid pre-run result for a different plan or bundle with this runtime evidence, and the adapter would still publish `retry_bundle_precheck_status`. Item 3 of the request requires this identity validation.
- **Impact on the current result:** the supplied values do agree (plan 136dfd… equals runtime plan 136dfd…; parent, 268, 12:00Z cutoff and worker 37c3… all match). The defect is in fail-closed enforcement, not in this outcome.
- **Fix:** add these equalities to `validate_retry_bundle_precheck` or to `validate`. Add negative tests for each.

**B2. The CUDA-token and frozen-grid disclosures come from an unpinned file.**
- **Location:** `validate_v0_retry_acceptance_v1.py`, function `validate`. It builds `worker_request_path` from `spec["retry_validation_spec"]["path"].resolve().parents[1] / "SCALEOUT_BATCHES_20261031" / batch_id / "bundle" / parent / "worker_request.json"` and reads it with a plain `json.loads(path.read_bytes())`.
- **Checks that are missing:**
  - No SHA check against `runtime_plan.jobs[0].worker_request.sha256` (648b…).
  - No symlink, nlink or size checks, unlike `v2.read_raw`.
  - No canonical-JSON check.
- **What depends on this file:**
  - `cuda_visible_devices_empty_exactly_once: true`
  - `frozen_grid_points_disclosure: 1148`
- **Consequence:** both result fields can be produced from bytes that the validator never tied to the uploaded or executed request.
- **Related weakness in the same block:** `worker_argv.json` is "pinned" with a SHA computed from the file itself, which proves nothing. Only `isinstance(argv["argv"], list)` is then checked.
- **Impact on the current result:** the supplied `bundle/.../worker_request.json` is labeled 648b…, matching the plan and the control-upload FINAL line. The token appears exactly once, and `limits.json` (pinned 543e…) also has `grid_points=1148`. So the evidence is consistent, but the validator does not enforce it (item 4).
- **Fix:**
  - Read the request through `v2.read_json` with pin `{path, job["worker_request"]["sha256"]}`.
  - Take `grid_points` from the pinned limits file.
  - Either pin `worker_argv.json` in the spec or drop the vacuous check.

## Non-Blocking Findings

1. **The "only ledger semantics replaced" claim is inaccurate.** The report and docstring say the ledger pair is the only semantic replacement. The adapter also drops the v1/v2 `plan_tool.validate_full_plan` path and the `plan_spec.ledger_tool` / `authoritative_ledger` binding, replacing them with the pre-run result (see B1). The pre-ledger is still bound through `runtime_plan.role_ledger == spec["pre_ledger"]`. The `ledger_tool` pin is not bound to any pre-run artifact.
2. **The completed attempt is not compared to the RUNNING attempt in full.** `validate_retry_parent_pair` checks id, request, policy, approval and terminal fields, but not `started_at_utc`. A stronger check would be `completed minus terminal_record == attempt minus terminal_record`.
3. **The retry-approval content is never re-read.** Fields such as `decision` and `previous_attempt_id == old history[-1].attempt_id` are not rechecked. `validate_ledger_chain` does not revalidate approvals; only `transition` did. Binding currently rests on SHA equality with the pre-run-validated sidecar. That is acceptable, but this should be disclosed.
4. **Spec-shape checks are weaker than v2's.**
   - The adapter's `valid_pin` does not require absolute paths, though reads go through `v2.read_raw`, which does.
   - `validate_spec_shape` omits v2's check that timeline-payload SHAs are unique.
5. **Import-time side effects and error handling.**
   - `retry = load_exact(...)` executes the whole pre-run validator stack (bundle v3, driver v16, preparer) at import, yet `retry` is never used.
   - `RuntimeError` at import, and `AttributeError` raised inside checks, escape `main`. The process exits 1 with a traceback rather than "REFUSED" and exit 2.
   - Publication remains fail-closed: output is written only at the end via `new_output` and `"xb"`.
6. **Negative-test gaps.** There are no tests for:
   - tampering with the old history in revision 270;
   - a receipt, terminal path or SHA mismatch;
   - a wrong final state;
   - a precheck result for a different plan or parent (B1);
   - a tampered worker request or CUDA token (B2);
   - a v5 rchar-formula mismatch.

   The six existing tests are logically sound. Each mutation reaches the intended `require`, and `test_spec_retry_sha_mismatch_is_rejected` asserts that no output is written.
7. **The rchar ratio is close to its limit.** It is 0.976 of the V0 limit. This is a disclosure only; it passes.

## Evidence

**Item 1 – v5 runtime checks preserved.**
- The adapter temporarily sets `v2.validate_limits_and_receipt = full.validate_limits_and_receipt`. That calls `base.v3._OLD_VALIDATE_LIMITS` (the original v2 check) and then the role-aware v5 formula check.
- It restores the v3 version in `finally`.
- `v2` resolves to one shared module object. v4 registers `validate_full_batch_acceptance_v1` and `_v2` in `sys.modules` before v3's `import_module`, so the patch reaches the global used by `validate_runtime_row`.
- `validate_plan_clock`, `validate_control_upload`, `timeline_grid_index` and `validate_runtime_row` are reused unchanged.

**Item 2 – ledger transitions.**
- `v1.only_parent_changed` is applied to both pairs, so non-target parents cannot change.
- Revision 268 must be `FAILED_PRESERVED` with non-empty history.
- Revision 269's history must equal the old history, and its active attempt's `retry_approval == retry_pin`.
- Revision 270 requires `history[:-1] == old` and length +1.
- `len(segment)==3` and `post.revision == pre.revision+2`. Contiguity is enforced by `validate_ledger_chain`.
- Digest values are consistent: v0b05 history is preserved; the approval path/SHA 8704c9ce… equals the spec's `retry_approval`; the terminal receipt b2b8c48c… equals the spec's receipt pin.

**Item 4 – runtime evidence bindings.**
- **Control upload:** three FINAL lines match the plan-derived request 37d0…, policy 7f99… and worker 648b…, each with mode=400 nlink=1; `CONTROL_UPLOAD_COMPLETE files=3`; stderr pin is e3b0 (empty); outcome has returncode 0 and `stream_errors` [].
- **Clock:** cutoff = min(12:05Z, 13:15Z − 2880 s) − 300 s = 12:00Z, matching `start_cutoff_utc`. Seconds left = 730.52, matching the handshake. Launch ≤ go < return.
- **Worker:** worker stderr pin e3b0. The worker result's receipt SHA, worker SHA 37c3…, `ssh_connections` 1, retry/cleanup false, and gate samples all equal the event. Gate sample 2 has io 0.41 ≤ 1.0/2.0 with a 30 s spacing.
- **Grid:** source d79e… is the b3of4 payload; 1145 + 4 = 1149.
- **rchar formula:**
  - 4·(4184547328 + 523767808) + 536870912 + 12582912·1206 = 34545123328.
  - ×1.1 = 37999635660.8, which matches `rchar_limit` 37999635661 if the limit is the rounded-up value.
- **Ratios:** rchar 0.97627, read 0.31348, output 0.75085. Leader plus other-process sums reconcile.
- **Wall time and RSS:** wall 148.2 s ≤ 1080 s; RSS 1472492 KiB.

**Item 5 – disclosure boundary.**
- `grid_points=1148` in the pinned limits and the worker argv, versus an extractor grid of 1149. The difference is disclosed, not explained.
- The receipt records `arrays_checked=false` and `numeric_arrays_read_by_receipt=false`. All `content_rehashed_by_receipt` fields are false.

**Item 6 – publication.** Output is written once, after all checks, using an exclusive create.

## Limits

- I ran no code. I did not open the following, so they remain unverified:
  - the raw ledger revision files;
  - `worker.stdout.bin`, assumed to be the READY line plus `worker_result.json`;
  - the timeline payloads that support the 1149 count;
  - `formal_rchar_formula_v5.py`, so the rounding mode is unconfirmed;
  - the bundle v3 validator, driver and preparer.
- The reported 6/6 unittest pass is taken from the report and was not reproduced.
- This is engineering review only. No scientific validity is inferred. Hold release, loader, next batch, K/A4 and training remain out of scope and unauthorized.