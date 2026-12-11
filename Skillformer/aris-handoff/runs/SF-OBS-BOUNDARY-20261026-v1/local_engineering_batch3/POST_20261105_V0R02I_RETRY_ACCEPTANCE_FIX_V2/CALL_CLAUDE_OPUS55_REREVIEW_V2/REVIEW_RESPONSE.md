VERDICT: PASS
SCOPE_COMPLETE: yes
BLOCKING_COUNT: 0

## Scope Read

I reviewed the following against the supplied text only:

- **v2 adapter:** `POST_20261105_V0R02I_RETRY_ACCEPTANCE_FIX_V2/validate_v0_retry_acceptance_v2.py`
- **v2 tests:** `test_validate_v0_retry_acceptance_v2.py`, all 15 tests.
- **v2 report and result:** `V0R02I_LOCAL_RETRY_ACCEPTANCE_REPORT_V2.md`, `V0R02I_RETRY_ACCEPTANCE_RESULT_V2.json`
- **Prior review:** `REVIEW_RESPONSE.md` (SHA `64adda9f…`), plus the v1 adapter and tests for diffing.
- **Acceptance spec:** `V0R02I_RETRY_ACCEPTANCE_SPEC_V1.json` (`dcd9c697…`)
- **Pre-run artifacts:** `v0r02i_validation_spec.json` (`6165edef…`), `v0r02i_validation_result.json` (`b0d15569…`), `tools/validate_v0_retry_bundle_v2.py` (`1b03e82e…`)
- **Runtime evidence:**
  - `plan_used.json` (`136dfd3e…`)
  - `batch_summary.json`
  - `handshake_timing.json`
  - `limits.json` (`543e57dd…`)
  - `parent_receipt.json` (`b2b8c48c…`)
  - `worker_result.json`
  - `bundle/…/worker_request.json` (`648b2097…`)
  - retry approval (`8704c9ce…`)
  - control-upload summary, outcome and stdout transcript
- **Pinned chain:** full-batch validators v5, v4, v3, v2 and v1; `formal_extraction_ledger_v2.py`; `formal_parent_receipt_v4.py`
- **Ledger digest:** used for convenience only.

## Blocking Findings

None.

## Non-Blocking Findings

1. **The plan-mismatch test does not isolate the new runtime binding.**
   - `test_precheck_plan_mismatch_is_rejected` sets `result["plan_sha256"] = "0"*64`.
   - That value already fails the first clause, `== validation_spec["plan"]["sha256"]`, which v1 also enforced.
   - So the test would pass against v1 code. It does not prove the new `== spec["runtime_plan"]["sha256"]` and `== batch_summary["plan_sha256"]` clauses.
   - The code does enforce them (see Evidence, B1). Only the test discrimination is weak.
   - By contrast, the parent test is well isolated: it changes `retry_parent`, `parent_order` and `worker_checks[0].parent_log` together, so only the runtime binding fails.
   - There are no negative tests for these cases:
     - the validator path or bytes check;
     - a `batch_summary.plan_sha256` mismatch;
     - a worker-request limit mismatch;
     - the `limits`↔request grid cross-check.
   - None of the tests assert the refusal message, so a refusal could come from an earlier gate.

2. **The symlink gate is weakened by `resolve()`.**
   - In `validate_worker_request_binding`, `local_request` is `.resolve()`d before `v2.read_raw`.
   - Because of this, the `not path.is_symlink()` check inspects the symlink target, not the link.
   - The report's claim of a "非符号链接" (non-symlink) gate is therefore slightly overstated.
   - Integrity is unaffected:
     - the bytes are still SHA-bound to `job["worker_request"]["sha256"]`;
     - those bytes equal the uploaded `FINAL … 648b… mode=400 nlink=1` line, which `validate_control_upload` enforces;
     - the `parent.parent == bundle_root` containment check still applies to the resolved path.

3. **Some malformed values can escape `main` with a traceback.**
   - `result.get("parent_order", [None])[0]` on an empty list raises `IndexError`.
   - `checks[0].get` on a non-dict raises `AttributeError`.
   - Neither exception is in `main`'s except tuple, so the process exits 1 with a traceback instead of `REFUSED`/exit 2.
   - It still fails closed, because no output is written. This is a continuation of prior NB5.
   - v2 did remove the unused import-time `retry = load_exact(...)`, which resolves the side-effect part of NB5.

4. **The pre-run result is pinned and cross-checked, but its provenance cannot be re-derived.**
   - The result has no field naming the validation-spec SHA. Binding to the validation spec goes through `plan_sha256` only.
   - This is acceptable as disclosed in the report: the pre-run validator cannot be rerun after ledger revision 270.
   - Substituting `bundle_root` changes only where the worker request is looked up, not its pinned bytes.

5. **Some pre-run result fields are not cross-checked.**
   - `rchar_formula_sha256` (`8c18…`) is not compared with v5's `FORMULA_V5_SHA256`.
   - The same applies to `driver_sha256` and `preparer_sha256`.
   - This is optional hardening.

6. **Prior non-blocking findings NB2–NB4, NB6 and NB7 remain as stated and remain non-blocking.**
   - NB1, the "only ledger semantics replaced" wording, is corrected in the v2 docstring and report.

## Evidence

**B1 – `validate_retry_bundle_precheck_values` and `validate_retry_bundle_precheck`.**

The function performs the following fail-closed checks in a single `require`:

- **Plan:** `result.plan_sha256` must equal `validation_spec.plan.sha256`, `spec.runtime_plan.sha256` and `batch_summary.plan_sha256`. Supplied values: `136dfd…` in all four places.
- **Parent:**
  - `retry_parent` must equal `parent_order[0]`, `row.parent_log` and `job.parent_log`.
  - `parent_count == 1`.
  - `worker_checks` must have length 1, and `checks[0].parent_log` must equal the row's parent.
- **Ledger revision:** `latest_ledger_revision` must equal the revision of the pinned `pre_ledger`, read with `v2.read_json(spec["pre_ledger"])`. Supplied values: 268 and 268, per the digest.
- **Cutoff:** `parse_time(start_cutoff_utc)` must equal the computed `cutoff` from `v2.validate_plan_clock`.
  - Start deadline 20:05+08 is 12:05Z.
  - Mainline 13:15Z − 2880 s is 12:27Z.
  - min(12:05Z, 12:27Z) − 300 s = 12:00Z, which equals the result's `2026-11-05T12:00:00+00:00`.
- **Worker:** `worker_sha256` must equal `runtime_plan.remote_worker.sha256`. Supplied values: `37c3…` in both.
- **Worker request:** `checks[0].request_sha256` must equal `job.worker_request.sha256`. Supplied values: `648b…` in both.
- **Approval:** both approval SHA fields must equal `spec.retry_approval.sha256` (`8704…`).
- **Flags:** `execution_authorized`, `numeric_arrays_opened` and `server_connected` must all be false.

Missing keys cannot pass silently through `None == None`, because later strict accesses would raise:

- `runtime_plan["remote_worker"]["sha256"]` in `validate_runtime_row`;
- `job["worker_request"]["sha256"]` with `valid_pin` in the worker-request reader;
- the ledger `revision` int check in `validate_ledger`.

The validator pin is actually consumed:

- `v2.read_raw(spec["retry_bundle_validator"])` enforces the pin SHA, single link, regular file and absolute path.
- The code also requires `Path(...).resolve() == RETRY_V2.resolve()` and `sha256(raw) == RETRY_V2_SHA256`.
- The spec path is `D:\…\aris-handoff\tools\validate_v0_retry_bundle_v2.py`, with SHA `1b03…`.

**B2 – `validate_worker_request_binding`.**

- **Path:** the code builds `bundle_root/<parent>/worker_request.json`.
  - `parent_log` already passed `v1.PARENT.fullmatch`, so it contains no separators.
  - Containment is checked with `local_request.parent.parent == bundle_root`.
- **Reader:** the file is read through `v2.read_json` using pin `{path, job["worker_request"]["sha256"]}`. That reader applies the bounded size, single link, regular file, SHA and canonical JSON checks.
- **Identity:** the request must have schema `…remote_worker_request_v6`, the contract, role `V0`, `parent_log` and `attempt_id`.
- **CUDA:** the result is derived only from this pinned request. The list of `CUDA_VISIBLE_DEVICES=`-prefixed string tokens must equal `["CUDA_VISIBLE_DEVICES="]`. The supplied argv contains that token exactly once, and it is empty.
- **Limits:** all nine `LIMIT_KEYS` in the request must equal the pinned `limits.json`.
  - The keys are fsize, grid, map, max_records, output_cap, per_record, rchar, read_bytes and shard.
  - Supplied values match exactly: 186646528, 1148, 523767808, 1206, 261095424, 171208, 37999635661, 6855798784 and 4184547328.
  - `limits.json` must contain all keys, because the earlier `validate_limits_and_receipt` key-set check enforces this. A key missing from the request therefore cannot match.
- **Grid disclosure:** `frozen_grid_points_disclosure` is taken from `limits["grid_points"]`, read through `v2.read_json(row["limits"])`. It is then cross-checked against the request's `expected_limits.grid_points` before any output is written.
- **Upload binding:** the request bytes are tied to the upload, because `validate_control_upload` requires the `FINAL …/worker_request.json 648b… mode=400 nlink=1` line to match the job pin.

**Item 3 – `worker_argv` removal.**

- No v2 result field depends on `worker_argv.json`.
- CUDA now comes from the pinned request, and grid comes from limits.
- The v1 check was self-hashed and asserted only `isinstance(argv["argv"], list)`, so removing it loses no evidence.

**Item 4 – runtime, v5 path and publication.**

- **v5 patch:** the code swaps `v2.validate_limits_and_receipt` for `full.validate_limits_and_receipt` and restores it in `finally`.
  - That function runs `base.v3._OLD_VALIDATE_LIMITS`, the original v2 check, and then `validate_role_aware_formula`, the V0 ×1.1 check.
  - `v2` is the shared `sys.modules["validate_full_batch_acceptance_v2"]` object, so `validate_runtime_row`'s global lookup sees the patch.
- **Supplied values are consistent with the checks:**
  - handshake seconds-left 730.52 versus computed 730.516, within the 2 s tolerance;
  - records 1145 + exclusions 4 = 1149, the grid source `d79e…`;
  - read, rchar and output ratios reconcile with the limits.
- **Publication:**
  - `v1.new_output` requires a new absolute `.json` path, and the file is opened with `"xb"`.
  - This happens only after every `require`, including the final grid cross-check.
  - `test_spec_retry_sha_mismatch_is_rejected_without_output` refuses at the precheck approval-SHA clause and asserts that no output file exists.

**Item 5 – tests (15 counted).**

| Group | Tests | What the mutation reaches |
|---|---|---|
| Full run | 1 | The full real-evidence run passes. |
| Ledger pair | 4 | Each reaches its intended `require`. |
| B1 | 6 | Each mutation fails the precheck. Parent, ledger revision, cutoff (+1 s), worker SHA and worker-request SHA each target a new runtime binding. The plan test is the exception (NB1). |
| Real request | 1 | Real request with pin and CUDA passes. |
| Tampering | 2 | Tampered bytes with the old pin fail on SHA. A re-pinned canonical request with `CUDA_VISIBLE_DEVICES=0` passes SHA, canonical and identity checks, then fails on the CUDA token. |
| Spec mismatch | 1 | Refuses without writing output. |

**Item 6 – boundaries.**

- The result keeps `grid_count_difference_not_explained=true`.
- No array, loader, server, next-batch or release authority is claimed.
- `release_decision` is `NOT_JUDGED`.

## Limits

- I ran no code. The 15/15 pass is taken from the report.
- I did not open these files, so the parts that depend on them rest on the unchanged v1 review path:
  - raw ledger revisions 268–270;
  - `worker.stdout.bin`;
  - the timeline payloads;
  - `formal_rchar_formula_v5.py`;
  - the bundle v3 validator, driver and preparer;
  - `clock_measurement_used.json`;
  - `policy_used.json`.
- The v2 changes (precheck binding and worker-request binding) are fully verifiable from the supplied text.
- This is an engineering review only. No scientific validity is inferred. Hold release, loader, next batch, K/A4, training and policy mutation remain unauthorized.

VERDICT: PASS
SCOPE_COMPLETE: yes
BLOCKING_COUNT: 0