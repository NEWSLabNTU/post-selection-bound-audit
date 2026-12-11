VERDICT: PASS
SCOPE_COMPLETE: yes
BLOCKING_COUNT: 0

## Scope Read

**Reviewer.** Claude Opus 5.5, fresh single-turn read-only review. This is a known cross-family review relative to the Codex author. I ran nothing. Every statement below is inferred from the supplied text and the SHA-256 values printed in it.

**Read in full:**
- `AGENTS.md`
- The user's continuous authorization verbatim
- Readback `SUMMARY.json` and `reader.stderr`
- The v1 reapplication execution report
- `K_CONTROL_POLICY_AUTHORIZED_V1.json`
- `tools/formal_data_boundary_v3.py`
- `STABLE_BUNDLE_V2/files/formal_k_boundary_v6.py`
- `k_select_input_stream_v1.py`
- `k_select_worker_v2.py`
- `formal_k_boundary_v7.py`
- `k_select_input_stream_v2.py`
- `k_select_worker_v4.py`
- `k_select_common_v4.py`
- `k_select_gate_v4.py`
- `k_select_runner_v4.py`
- `k_select_remote_v4.py`
- Both test sources and both `TEST_RESULT.json` files
- `worker.err`
- Under `FINALIZED_OPERATIONAL_FIX_V3`: `dependency_lock.json`, `spec.json`, `upload_plan.json`, `read_plan.json`, both approval templates, `K_control_request_v2.json`, `K_control_policy_authorized_v2.json`, the execution request `.md`, and `SUMMARY.json`
- The fix report

**Authorized by this PASS.** Only the two one-shot actions `k_bracket_real_v2_upload` and then `k_bracket_real_v2_read`, under the standing authorization (SHA `379a32e2…`).

**Not authorized.** K freeze, A4, training, GPU use, or any wider data access. K is not frozen.

## Blocking Findings

None.

## Non-Blocking Findings

**N1. The fix report overstates "adds only".**
- `K_control_policy_authorized_v2.json` adds `operational_fix_authorization_sha256`, as the report says.
- It also replaces `user_approval_verbatim_sha256`: v1 had `ed576a73…`, v2 has `379a32e2…`.
- It also changes `status`.
- The required changes to `request_sha256` and `K_tool_sha256` are expected and fine.
- No gate consumes `user_approval_verbatim_sha256` or `status`, so behavior is unaffected.
- However, v2 no longer links to the original bounded-bracket user approval.
- Recommendation: correct the report wording, and preferably keep the original SHA under a separate key in a future version.

**N2. The approval templates omit fields that `validate_approval` requires.**
- `common_v4.validate_approval` requires `occupancy_hold_user_guaranteed`, `occupancy_released_user_confirmed`, `vpn_connected_user_confirmed`, `local_awake_user_confirmed` and `K_mainline_mutex_released_user_confirmed`.
- It may also require the coexistence fields checked by `generic_coexistence_evidence_v1`.
- Neither `upload_approval_template.json` nor `read_approval_template.json` contains these fields.
- This fails closed: a missing key raises `KeyError`, and the placeholders `BIND_AT_EXECUTION`, `PASS_REQUIRED` and `DERIVE_FROM_CLOCK` are refused.
- The boundary test added the fields by hand.
- At approval time, each added value must be traceable to the user verbatim. Hold kept and not released, local machine awake, and VPN connected are all stated there.
- The mutex flag and the 410-minute value are less explicit in the verbatim.

**N3. One review response may not satisfy "each server action" in the user's wording.**
- The user's text says 每个服务器动作必须先获 fresh Claude Opus 5.5 PASS ("each server action must first obtain a fresh Claude Opus 5.5 PASS").
- The package plans to bind this single review response into both approvals.
- Whether one fresh PASS covers both actions is the user's call to interpret.
- Review budget used so far appears to be 2 of 4.

**N4. The K policy can expire during the read.**
- K policy `expires_at` is `2026-11-06T23:59:59+08:00`.
- The runner requires the approval `expires_at` to be more than about 23,760 s after launch.
- Nothing ties the approval expiry to the K policy expiry.
- If the read starts after roughly 17:24 +08:00 and runs long, `check_budget` will fail closed mid-run with "K authorization expired".
- That would consume the only authorized read. Launch early.

**N5. Most of the real-data `k_gate` path has never run in production.**
- The v1 read failed at the first statement of `v6.k_gate` (`validate_frozen_roles`).
- The remaining checks have therefore never run on the remote real bytes: `_pre_k_checks` against the real anchor and missing-ego-pose reports, the S2 source, the A-filter binding, and the output-directory check.
- I verified the request fields by inspection: sort order of `missing_ego_pose_scope` by (role, parent), D0/A coverage, limits, decision, preregistration, and controls all match.
- The contents of the pre-K report files were not supplied.
- These checks are unchanged from the previously prepared package, so this is a residual risk, not a defect.

**N6. `formal_k_boundary_v7.py` is not in the runner's chain.**
- `common_v4.FILES` / `chain_sha256` do not include v7.
- v7 is still pinned three ways: `dependency_lock`, worker v4 `REVIEWED`, and `K_code_sha256` in both request v2 and policy v2.
- It is also checked by `v6.k_gate` against `v6.K_FILES` as patched by v7.
- Closure is sound.

**N7. Any stderr output fails the read.**
- `remote_v4` fails if `reader.stderr` is non-empty.
- A benign library warning on real data would turn into `FAILED_NO_RETRY`.
- `worker.err` was empty on synthetic data. This is a pre-existing strictness, not a regression.

**N8. Local tests do not exercise the read-side gate or runner.**
- Not covered: gate `open` for the read plan (it requires the predecessor upload `status == "PASS"` with the same root and spec SHA) and the runner's `validate_result` for the read action.
- I verified both by code inspection only. They are unchanged in the "v3 action protocol".

## Evidence

**1. Root cause and least-change fix**
- `reader.stderr` (SHA `adea0f1e…`, 30 bytes, matching readback `SUMMARY.json`) contains exactly `policy freeze binding differs`.
- `formal_data_boundary_v3.validate_frozen_roles` raises that message when `policy.get("role_freeze",{}).get("sha256") != hashes["freeze"]`.
- `K_CONTROL_POLICY_AUTHORIZED_V1.json` has no `role_freeze` key. It binds `e3450a0c…` at `input_only_K.control_sha256.freeze`.
- `v6.k_gate` and input stream v1 both call the shared validator with that K policy.
- `formal_k_boundary_v7.validate_k_frozen_roles` does the following, in order:
  - Re-verifies the original policy digest against `hashes["policy"]`.
  - Requires `controls.freeze == hashes["freeze"]`.
  - Builds a validation-only `canonical({"role_freeze":{"sha256":…}})` with a recomputed projected hash.
  - Calls the unchanged shared validator on that projection.
- `v7.k_gate`:
  - Temporarily swaps `v6.validate_frozen_roles` and `v6.K_FILES`, with a main-thread guard and restore in `finally`.
  - Passes the original `data` and `hashes` to `v6.k_gate`, so every K authorization check still reads the original policy.
- Role membership, thresholds, candidates `{4,6,8,12,16}/{2,3,4}/{2,3}` and `n_min=30` live in v6 and are untouched.

**2. No remaining legacy-validator path**
- Worker v4 imports `k_gate` from v7 and `iter_parents` from `k_select_input_stream_v2`.
- It uses `scope['frozen_roles']` instead of the second `boundary_v5.validate_frozen_roles` call that worker v2 made.
- Stream v2 imports `validate_k_frozen_roles` from v7. Apart from that import, its body is identical to v1, including:
  - authorization check
  - catalog coverage
  - receipt identity
  - `role_dir` uniqueness
  - `read_manifest`
  - `FUTURE_VALIDITY`
  - record cap
  - `INPUT_SPEC`
  - per-array SHA/size binding
  - count check
  - `_validated_rows`
- `formal_k_run_v6` was not supplied. The worker test still ran end-to-end through `write_candidate`/`accept_candidate` with `role_freeze` removed, which demonstrates no legacy call remains on that path.

**3. Fixed-byte closure and new root**
- `upload_plan.chain_sha256` and `read_plan.chain_sha256` match the report's SHAs for common, gate, runner, remote, worker v4, stream v2 and bracket v1.
- `spec.module_sha256` contains exactly the 25 `.py` uploads, with matching hashes. This is the condition enforced by `load_plan`.
- Worker v4 `REVIEWED` is a subset of `spec.module_sha256`.
- All `spec`, `controls`, request paths and `output_dir` point under `…/k_bracket_real_v2_20261106`.
- `load_plan` constrains the root's parent and name.
- `remote_v4` does `root.mkdir(mode=0o700)` with no `exist_ok`, so the upload fails if the root already exists.
- `record_path` uses new entry names under `KBS1`.
- Nothing references the v1 root, and nothing performs cleanup.

**4. Control bindings and research boundary**
- Request v2 and policy v2 agree on:
  - `request_sha256` = `7ec21c69…`
  - `K_code_sha256` = `K_tool_sha256`, with 4 files including v7
  - `K_dependency` hashes equal to v6 `K_DEPENDENCY_SHA256`
  - `limits` (`21600` s / `134217728` bytes)
  - `decision` = `2c73e9b6…` = v6 `DECISION_SHA256`
  - `preregistration` `d54aee7d…`
  - contract `7889bf9a…`, freeze `e3450a0c…`, parents `ff525b69…`, equal to the dependency-lock entries
  - `roles` `["D0","A"]`, `purpose` `D0_A_INPUT_ONLY_K`, unchanged `expires_at`
- `data_artifacts` contains only `{D0, A}`, each with `inputs` only.
- `spec`: `A_future_read=false`, `B_access=false`, `read_roles` `[D0,A]`.
- The remote command sets `CUDA_VISIBLE_DEVICES=`, and the worker requires it to be empty.
- The worker report hardcodes `actual_K_frozen: False`, and the runner requires it at every level.

**5. Tests are meaningful**
- Boundary test (`BOUNDARY_V4_6e33cbb5`):
  - Ran the v7 adapter on the real upload bytes of policy v2, freeze, parents and contract, returning 443 roles with all four role values present.
  - Rejected a tampered freeze binding.
  - Loaded the exact upload plan and asserted v7 and worker v4 are present and worker v3 is absent.
  - Ran init/open/close on a copy of the policy only, and asserted the real policy SHA was unchanged.
  - Reached exactly one `Popen` with `shell=False`.
- Worker test (`WORKER_V4_3cd6cf50`):
  - Used the real store/loader with policy `role_freeze` removed.
  - Produced the GO status; the registered result is byte-equal to worker v2; populations were 31/32.
  - Rejected a one-byte tamper of v7 with "module differs".
  - Preserved a STOP for an invalid minimum candidate (`completion.exit_code==2`, process rc 0).
  - Preserved a STOP for an invalid larger candidate.
- `worker.err` is empty.

**6. One-shot readiness**
- Gate `open` requires `LOCKED_NOT_STARTED`, `attempts_started==0`, no existing record directory, no other open `k_`/scaleout entries, and an approval with `PASS` bound to the plan, request and review SHAs.
- A read additionally requires a `PASS` upload entry with the same root and spec.
- The runner re-validates policy equality before SSH, makes one launch with no retry, and the summary records `FAILED_NO_RETRY`.
- Templates bind `plan_sha256` and `request_document_sha256` (`0a5f2086…`), and their placeholders fail closed. See N2.

## Limits

- Not supplied: `formal_data_boundary_v5.py`, `formal_k_run_v6.py`, `formal_k_bracket_v1.py`, `formal_k_select_v3.py`, `generic_coexistence_evidence_v1.py`, `update_execution_policy_gate_v8.py`, `first_d0_server_request_runner_v3.py`, the pre-K report contents, the real catalogs and receipts, and the old worker v3.
- The root-cause match relies on the v3 message string together with the passing synthetic v5-path test.
- File SHAs are taken as printed. I did not recompute them.
- I verified the 262-file upload count only as consistent with the previous 261 plus v7, not by counting entries.
- This review does not unlock K freeze, does not alter the contract or preregistration, and is not research evidence.