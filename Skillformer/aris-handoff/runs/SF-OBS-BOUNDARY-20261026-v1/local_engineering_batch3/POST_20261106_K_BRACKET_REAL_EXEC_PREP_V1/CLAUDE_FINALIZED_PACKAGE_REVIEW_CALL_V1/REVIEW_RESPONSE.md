VERDICT: PASS
SCOPE_COMPLETE: yes
BLOCKING_COUNT: 0

## Scope Read

I read the request's seven obligations and checked each against the supplied artifacts:

- **Report, authorization and template:** `K_BRACKET_REAL_FINALIZATION_REPORT_V1.md`, `K_CONTROL_POLICY_AUTHORIZED_V1.json`, `USER_K_CONTROL_AUTHORIZATION_VERBATIM_V1.txt`, `STABLE_BUNDLE_V2/K_CONTROL_POLICY_AUTHORIZATION_TEMPLATE_V1.json`.
- **Builders:** `prepare_k_bracket_real_inputs_v1.py`, `validate_k_bracket_real_inputs_v1.py`, `finalize_k_bracket_real_bundle_v1.py`.
- **Stable bundle:** `STABLE_BUNDLE_V2/{SUMMARY,FINALIZATION_INPUTS_V1}.json` and the `files/` controls, catalogs, binding, gate projections, matching rule, contract, role freeze, parents.csv, preregistration and K decision.
- **Finalized outputs:** `FINALIZED_REAL_BUNDLE_V1/{spec,dependency_lock,upload_plan,read_plan,*_approval_template,SUMMARY}.json` and the request draft.
- **Clock evidence:** `CLOCK_GENERIC_V1/.../clock_measurement.json`, the runner `SUMMARY.json` and `CLOCK_ACCEPTANCE_REPORT_V1.md`.
- **Reviewed chain:** `k_select_{common,gate,runner,remote,worker}_v3.py`, `formal_k_bracket_v1.py`.

## Blocking Findings

None.

## Non-Blocking Findings

1. **Approval templates do not match the validator. Fix before asking for action approval.**
   - `upload_approval_template.json` and `read_approval_template.json` contain `other_mainline_server_action_running_user_confirmed`.
   - `k_select_common_v3.validate_approval` does not read that field.
   - The templates lack fields the validator requires: `occupancy_hold_user_guaranteed`, `occupancy_released_user_confirmed`, `vpn_connected_user_confirmed`, `local_awake_user_confirmed`, `K_mainline_mutex_released_user_confirmed`, and `other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed` (an int ≥60).
   - The effect is fail-closed: `KeyError` is caught in `k_select_gate_v3.main`, so `open` refuses.
   - However, the user should approve the exact validator-shaped document, not this template.

2. **The anchor-difference decision label is inconsistent and not hash-linked to a decision record.**
   - `anchor_comparison_gate_projection_v1.json` has `difference_decision="USER_APPROVED_BOUNDED_BRACKET_PLAN_B"`.
   - `K_control_request_v1.json` has `pre_K_checks.anchor_difference_decision="USER_APPROVED_CONTINUE_WITH_REPORTED_DIFFERENCES"`.
   - Both strings are assigned by the preparer. Neither pins the SHA of a user decision record.
   - The underlying comparison is bound (`source_full_comparison_sha256`, `difference_count=28770`). The provenance of the label should still be recorded.

3. **The time window is tight.**
   - Authorization expires 2026-11-06T15:59:59Z.
   - The read runner requires `expires_at − now > 1800+21600+60+300 = 23760 s`.
   - The worker also checks the authorization expiry server-side (`check_budget`).
   - Upload and read must therefore both happen early. The read must start no later than about 09:20Z (17:20 +08:00) on 2026-11-06.

4. **Transport caps are not re-checked by the finalizer.**
   - The remote checks `package_b64 ≤ 2 MiB` (`k_select_remote_v3.decode_package`); the runner checks payload ≤ `SCRIPT_CAP` (2 MiB).
   - The stable 259-file encoding is 1,804,948 B. Adding the policy and spec should leave roughly 200–250 KB of margin, but this was not recomputed for the 261-item package.
   - A cap failure would consume the single upload attempt. A local dry computation of the exact payload size is recommended.

5. **The clock offset is the floored value.**
   - My recomputation gives a midpoint offset of about −158.5 s; the record holds −159.
   - Flooring is conservative here, because it makes the server cutoff earlier.
   - The acceptance report records driver `validate_clock_measurement` PASS.

## Evidence

**1. Authorization matches the template except for the two allowed fields.**
- Every non-`authorized`/`expires_at` key in the template's `input_only_K_template` matches the authorized policy exactly:
  - `purpose`, `request_sha256=5d80df…`, `control_sha256{contract 7889bf…, freeze e3450a…, parents ff525b…}`;
  - `preregistration_sha256 d54aee…`, `decision_sha256 2c73e9…`, `roles [D0,A]`;
  - `K_tool_sha256`, `K_dependency_sha256`, `limits{21600, 134217728}`, `tool_sha256` (12 entries).
- The only differences are `authorized:true` and `expires_at "2026-11-06T23:59:59+08:00"`.
- The policy `status` is `USER_AUTHORIZED_FOR_BOUNDED_BRACKET_EXECUTION_NOT_K_FREEZE`.
- The verbatim file approves the exact authorization plus a new clock record, and its SHA `ed576a…` matches.
- The finalizer enforces this field match (`for key, value in expected.items()`) and requires at least 7 h remaining.

**2. Roles are D0 and A only; V0/B/targets are not read.**
- `spec.json` has `read_roles ["D0","A"]`, `A_future_read false`, `B_access false`.
- The request `data_artifacts` lists only D0 (174 sorted parents) and A (45), which match the A/D0 rows of `parents.csv` and `role_freeze.json` (174/45).
- The worker requires each role's list to equal the frozen roles via `validate_frozen_roles`.
- V0 parent names appear only as metadata in the missing-pose scope and the anchor projection. They are not read.
- Remote execution runs with `CUDA_VISIBLE_DEVICES=` (empty), which the worker enforces.

**3. Evidence bindings are derived from sources, not fabricated.**
- The preparer copies the 219 receipts (174+45) only after checking each source SHA against the complete catalog and its schema/status.
- The role catalogs pin each receipt by its flat remote basename.
- The four timelines are SHA-pinned constants, and the matching rule SHA is `507b27…`.
- The missing-pose projection is derived from D4 counts (352 rows, sum 0) and pins the source SHAs for spec, D4 and the acceptance report.
- The anchor projection pins `source_full_comparison_sha256`.
- `A_filter_binding_v1.json` pins the A catalog `b0d904…`, filter `995c3f…`, rule and timelines, and honestly states `formal_comparison_status NOT_PERFORMED…`.

**4. Plans bind the full closure, chain, limits and remote root.**
- The upload closure is 259 stable files + policy + spec = 261. `dependency_lock` has 260 keys, which is the uploads minus `spec.json`, as `load_plan` requires.
- `chain_sha256` equals the supplied chain file SHAs (`fb3849…, 7b572e…, 569690…, 4d4ea5…, 591fbe…, d775d1…`).
- `spec.module_sha256` equals the 24 uploaded `.py` SHAs, and the worker's `REVIEWED` set is a subset.
- Entry names fit `k_bracket_[a-z0-9_]{1,24}`. The remote root `k_bracket_real_v1_20261106` sits under `WORK`.
- Caps are 128 MiB report / 180 MiB wire, `reader_seconds = max_seconds = 21600`, 6,180,498 B total.
- The policy is bound as upload `086459…` and as `spec.controls.policy`.
- `read_plan.upload_entry = k_bracket_real_v1_upload`. Gate `open` requires the predecessor's `status PASS`, the same `remote_root`, and the same `spec_sha256`.

**5. The clock record is valid and was fresh.**
- Driver formula: −159 − ceil(0.906) − 30 = −190 ≥ −300.
- `round_trip ≤ 10` and `|offset| ≤ 3600`.
- Age at finalization was 85.6 s (limit 86400).
- The 24 h freshness bound (2026-11-06T16:39Z) falls after the authorization expiry.

**6. Behavior is fail-closed and one-shot.**
- An uninitialized entry means the runner refuses (status must be `OPEN_ONCE`).
- `init` creates `LOCKED_NOT_STARTED` with all switches false.
- `open` requires `attempts_started == 0`, a nonexistent record directory, no other K/read entry open, and an approval with `review_status PASS`, a 64-hex review SHA, a non-empty user verbatim, and an unexpired clock-converted expiry.
- The runner launches SSH once, with no retry and no cleanup, under a remote `timeout`.
- The `xb` writes and `root.mkdir` with no `exist_ok` prevent reuse.

**7. No K freeze is possible from the result.**
- The worker always sets `actual_K_frozen False`.
- `k_select_runner_v3.validate_result` requires False at the result, completion, selection and sensitivity levels, plus `GO_requires_explicit_user_K_freeze true`.

## Limits

- `execution_policy.json`, `formal_k_boundary_v6` (`read_k_controls`, `k_gate`, `check_budget`), `generic_coexistence_evidence_v1`, `update_execution_policy_gate_v8`, the receipt contents, D4 counts and the full comparison were not supplied.
- The locked state of the live policy (report claims SHA `cac965…`) is therefore accepted only because the K gate is structurally locked until `init`/`open`.
- The server-side acceptance of the `controls` shape relies on the prior worker code-review PASS.
- I did not run any code. File SHAs are taken as stated in the document headers.
- This PASS does not authorize connecting, uploading, reading arrays, freezing K, A4, GPU use or training.