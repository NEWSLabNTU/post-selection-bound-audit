VERDICT: PASS
SCOPE_COMPLETE: yes
BLOCKING_COUNT: 0

## Scope Read

I checked all six obligations in `CLAUDE_K_OPERATIONAL_FIX_REREVIEW_REQUEST_V2.md` against these supplied files:

- **Prior review:**
  - `CLAUDE_FINALIZED_PACKAGE_REVIEW_CALL_V1/REVIEW_RESPONSE.md` (`54d317…`)
  - `CLAUDE_FINALIZED_PACKAGE_REVIEW_ARCHIVE_V1.md`
- **V1 templates:** `FINALIZED_REAL_BUNDLE_V1/{upload,read}_approval_template.json`
- **Fix artifacts:**
  - `K_BRACKET_OPERATIONAL_FIX_REPORT_V2.md`
  - `MANIFEST_OPERATIONAL_FIX_V2.json`
  - `ANCHOR_DIFFERENCE_DECISION_PROVENANCE_V1.md`
  - `repair_k_bracket_real_execution_package_v2.py`
  - `test_k_bracket_operational_fix_v2.py`
  - `test-evidence/K_REAL_OPERATIONAL_FIX_V2/TEST_RESULT.json`
- **V2 bundle:** `FINALIZED_REAL_BUNDLE_V2/{spec,dependency_lock,upload_plan,read_plan,upload_approval_template_v2,read_approval_template_v2,transport_payload_cap_report_v1,SUMMARY}.json` and `K_BRACKET_REAL_EXECUTION_REQUEST_DRAFT_V2.md`
- **Reviewed chain:**
  - `POST_20261105_K_BRACKET_SENSITIVITY_V1/k_select_common_v3.py` (`fb3849…`)
  - `k_select_runner_v3.py` (`569690…`)
  - `k_select_remote_v3.py` (`4d4ea5…`)
- **Coexistence validator:** `aris-handoff/tools/generic_coexistence_evidence_v1.py` (`c51cd4…`)

## Blocking Findings

None.

## Non-Blocking Findings

1. **The test does not pin the validator module it loads.**
   - `test_k_bracket_operational_fix_v2.load_common` imports `k_select_common_v3.py` by path without checking its SHA.
   - `TEST_RESULT.json` does not record which bytes were exercised.
   - The supplied file at that path has the chain SHA `fb3849…`, which `upload_plan.chain_sha256` also binds.
   - Inside that module, `validate_approval` loads the coexistence validator through `load_exact` with the fixed SHA `c51cd4…`.
   - The risk is therefore provenance-only. A future test revision should pin `fb3849…` and record it in the result.

2. **The repair builder does not verify per-file SHAs when computing the cap.**
   - `repair_k_bracket_real_execution_package_v2.transport_report` reads upload bytes with `raw(item["path"], PER_FILE_CAP)` and does not compare them to `item["sha256"]`.
   - This is compensated by the test, which rebuilds the package via `common.read_pin(item, 4 << 20)`. That call is SHA-checked.
   - The test then requires equality of all four recorded byte counts.

3. **The "conservative" timestamp claim holds only approximately.**
   - `"9999-12-31T23:59:59.999999+00:00"` (32 chars) is maximal only for offsets with whole minutes.
   - An offset with nonzero seconds would make the `isoformat()` string longer.
   - This is immaterial: the margin is 245,705 B, and the realistic `+08:00`/`+00:00` forms are the same length or shorter.

4. **V2 plans still pin the spec and lock at V1 paths.**
   - `upload_plan.reader_spec`, `upload_plan.dependency_lock` and `uploads["spec.json"]` point to `FINALIZED_REAL_BUNDLE_V1\…`. The same applies to `read_plan`.
   - This is required, because the plans must stay byte-identical.
   - The V1 files must therefore be preserved unmodified until both actions finish. `read_pin` would fail closed otherwise.

5. **Two provenance claims cannot be verified from the supplied files.**
   - The quoted Plan B wording comes from `AMENDMENT_REQUEST.md`, and the provenance record cites its SHA `fa91dd…`. That file was not supplied.
   - The claim that the labels "are not algorithm branches" depends on worker and formal code that was not supplied. See Limits.

## Evidence

**Obligation 1: the four reviewed files are byte-identical.**
- The V1 approval templates from the reviewed package pin the plans:
  - `upload_approval_template.json`: `plan_sha256 = 1b1602…`
  - `read_approval_template.json`: `plan_sha256 = 11a77f…`
- Those plans in turn pin `reader_spec.sha256 = 0ebffb…` and `dependency_lock.sha256 = 85099d…`.
- The V2 file headers match all four values exactly:
  - `spec.json` `0ebffb…`
  - `dependency_lock.json` `85099d…`
  - `upload_plan.json` `1b1602…`
  - `read_plan.json` `11a77f…`
- `repair…copy_immutable` enforces these four SHAs before and after copying, using `IMMUTABLE` and `write_new` with `"xb"`.
- Content checks on the V2 copies:
  - Roles and access: `read_roles ["D0","A"]`, `A_future_read false`, `B_access false`.
  - Request and controls: `controls.request 5d80df…`, `controls.policy 086459…`.
  - Budget: `max_seconds 21600`.
  - Remote root: `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/k_bracket_real_v1_20261106`.
  - Chain: `chain_sha256` matches the supplied chain files.
- Nothing in the fix touches authorization, K rules, or freeze behavior.

**Obligation 2: the templates are complete and non-executable.**
- `k_select_common_v3.validate_approval` reads 17 fields: `schema`, `attempt_number`, `plan_sha256`, `request_document_sha256`, `review_status`, `review_response_sha256`, `user_approval_verbatim`, `occupancy_window_id`, `occupancy_hold_user_guaranteed`, `occupancy_released_user_confirmed`, `vpn_connected_user_confirmed`, `local_awake_user_confirmed`, `K_mainline_mutex_released_user_confirmed`, `other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed`, `expires_at`, `clock_measurement`, `server_expires_at`.
- `generic_coexistence_evidence_v1.validate_approval_fields` reads `other_mainline_server_action_running_user_confirmed` plus the five `APPROVAL_FIELDS`.
- Both v2 templates contain all of these fields, plus `action`.
- `k_select_runner_v3.run` additionally reads `expires_at`, the quiet-window integer, `clock_measurement` and `server_expires_at`. All are present.
- The placeholders cannot pass the validator:
  - `review_status` is `"PASS_REQUIRED"`, but the validator requires `== "PASS"`.
  - Boolean facts are strings such as `"BIND_TRUE_AT_ACTION_APPROVAL"`, which fail the `is True`/`is False` checks.
  - The quiet window is a string, which fails `type(...) is int`.
  - `"BIND_BOOLEAN…"` fails the `type(running) is bool` check.
  - `expires_at` is not ISO, so `datetime.fromisoformat` raises.

**Obligation 3: the test exercises the real validator.**
- For each action, `test…main` instantiates the template via `instantiate`.
- `instantiate` sets these values:
  - review: `review_status "PASS"` and a 64-hex review SHA;
  - occupancy and environment facts: booleans `True`/`False`;
  - quiet window: `400`;
  - coexistence: `running=False` with all five fields `None`;
  - expiry: `expires_at` 8 h ahead, and `server_expires_at = expires_at + clock offset`, which satisfies the ±1 s conversion check.
- It calls `common.validate_approval(value, plan_sha, request_sha)` with no exception guard, so the positive path must pass.
- Three negatives are each derived from the passing instance by changing a single field:
  - **Missing field:** deleting `occupancy_hold_user_guaranteed` raises `KeyError` in the second `require`.
  - **Short quiet window:** a value of `59` raises `Refused`.
  - **Coexistence field set while not running:** `coexistence_other_mainline_job_name="BAD"` with `running=False` raises `CoexistenceEvidenceError(ValueError)`.
- `TEST_RESULT.json` records `positive_validator_pass`, `missing_field_rejected`, `short_quiet_window_rejected` and `false_running_coexistence_rejected` as true for both templates, with template SHAs `b0326c…` and `caddcc…` matching the manifest.

**Obligation 4: the cap report reconstructs the runner payload exactly.**
- `transport_report` mirrors `k_select_runner_v3.run`:
  - the package is `canon({name: b64(file)})`, built with sort_keys;
  - compression is `gzip.compress(package, mtime=0)`;
  - the package is then base64-encoded;
  - config keys are inserted in the same order (`action, remote_root, reader_seconds=60` (the upload budget), `report_cap_bytes, server_expires_at, files, package_b64`);
  - the payload is `"CONFIG=" + repr(config) + "\n"` followed by the bytes of `k_select_remote_v3.py`.
- The remote module SHA is recorded as `4d4ea5…`, which equals the chain value.
- The numbers are internally consistent:
  - 4·⌈1,358,434/3⌉ = 1,811,248 encoded bytes.
  - 2,097,152 − 1,811,248 = 285,904 margin on the encoded package.
  - 2,097,152 − 1,851,447 = 245,705 margin on the stdin payload.
- These checks map to the caps in code:
  - `k_select_remote_v3.decode_package`: encoded ≤ `2 << 20`, compressed 1,358,434 ≤ `2 << 20`, unpacked 8,252,760 ≤ `32 << 20`.
  - `k_select_runner_v3.transport_once`: payload ≤ `SCRIPT_CAP`.
  - `PACKAGE_CAP`: 32 MiB.
- The test independently recomputes all four byte counts and requires equality with the report. `TEST_RESULT.json` matches: 1,811,248 / 285,904 / 1,851,447 / 245,705, with 261 files.

**Obligation 5: the provenance record maps the labels correctly.**
- `ANCHOR_DIFFERENCE_DECISION_PROVENANCE_V1.md` (`6b47b5…`) quotes the Plan B decision, which requires a later explicit freeze.
- It maps both labels, `USER_APPROVED_BOUNDED_BRACKET_PLAN_B` and `USER_APPROVED_CONTINUE_WITH_REPORTED_DIFFERENCES`, to that decision.
- It states that `K_control_request_v1.json`, the authorized policy and the freeze state are unmodified. `dependency_lock` still pins `K_control_request_v1.json 5d80df…` and `K_control_policy_authorized.json 086459…`.
- It states that `actual_K_frozen=false` and that a later user freeze is required. It does not claim K is frozen.
- The record is not in the upload closure, so the executable bytes are unchanged.

**Obligation 6: the documents remain honest.**
- The repair and test scripts contain no network, SSH or policy-write code. They use only local reads and `xb` writes.
- `MANIFEST`, `SUMMARY.json` and `TEST_RESULT.json` all report `server_connected=false`, `real_policy_modified=false`, `K_computed=false` and `K_frozen=false`.
- The request draft is titled "UNAPPROVED". It states that upload and read are separate one-shot user approvals, with no retry, cleanup, B/GPU access or K freeze, and that `actual_K_frozen=false` requires an explicit later freeze.
- The fix report's "Remaining gates" section states the same constraints.

## Limits

- The following were not supplied and were not reviewed:
  - `AMENDMENT_REQUEST.md`, so fidelity of the quoted wording is unverified;
  - `k_select_gate_v3.py`, so any approval fields read only at gate `open` are unchecked;
  - the worker and formal modules, so the claim that the labels do not drive branching is unverified;
  - `first_d0_server_request_runner_v3.py`;
  - `execution_policy.json`;
  - the actual upload file bytes.
- I did not run any code. SHAs are taken from the document headers, and runtime results come from `TEST_RESULT.json`.
- This PASS closes only the limited operational-fix rereview. It does not authorize server access, upload, array read, policy initialization, K freeze, A4, GPU use or training.