VERDICT: PASS
SCOPE_COMPLETE: yes
BLOCKING_COUNT: 0

## Scope Read

This is a fresh, single-turn, read-only review under `CLAUDE_V0R02F_EXACT_BUNDLE_REVIEW_REQUEST_V1.md` (`4736d6b1…`). The scientific and data scope and the tool chain are taken as closed by the prior V0R02E PASS (`a59aaace…`). Its N1–N7 are not reopened unless a changed binding makes them relevant.

I read every supplied document in full:

**Prior PASS and V0R02E failure evidence**
- `POST_20261104_V0R02E_RETRY_PREP_V1/CALL_CLAUDE_OPUS55_EXACT_REVIEW_V1/REVIEW_RESPONSE.md` (`a59aaace`)
- `POST_20261104_V0R02E_RETRY_PREP_V1/V0R02E_EXECUTION_20261104/CONTROL_UPLOAD_FAILURE_REPORT_V1.md` (`2aca9fd6`)
- `POST_20261104_V0R02F_MORNING_RETRY_PREP_V1/V0R02E_CONTROL_UPLOAD_STDOUT_TRANSCRIPT_V1.txt` (`8bc7ca58`)
- `POST_20261104_V0R02F_MORNING_RETRY_PREP_V1/V0R02E_CONTROL_UPLOAD_STDERR_TRANSCRIPT_V1.txt` (`ed4bce0f`)

**V0R02F bundle under `SCALEOUT_BATCHES_20261031/v0r02f/`**
- `control_upload.sh` (`3dc5a4e9`)
- `control_upload_manifest.json` (`b56cc87a`)
- `bundle/plan.json` (`507321ba`)
- `bundle/upload_list.json` (`9b219ff1`)
- `bundle/…veh-47/worker_request.json` (`57dccabe`)
- `bundle/…veh-47/extraction_request.json` (`37d0bbe4`)
- `bundle/…veh-47/control_policy.json` (`187227f0`)

**Retry sidecar**
- `ledgers/V0/retry_approvals/v0r02f-…veh-47.json` (`ce95fd9e`)

**Prep documents under `POST_20261104_V0R02F_MORNING_RETRY_PREP_V1/`**
- `V0R02F_RETRY_EXECUTION_REQUEST_V1.md` (`800f47d5`)
- `V0R02F_RUNTIME_POLICY_INIT_DRAFT_V1.json` (`e47e93d4`)
- `v0r02f_retry_authorization.json` (`b496c95a`)
- `v0r02f_canonical_batch_spec.json` (`36f5c8a2`)
- `v0r02f_validation_spec.json` (`1c17f490`), supplied but not pinned in the request
- `v0r02f_validation_result.json` (`f77fb28b`)
- `v0r02f_spec.json` (`81163a8a`), supplied but not pinned in the request

All 17 SHAs pinned in the review request match the supplied document labels: 4 prior/failure artifacts and 13 package artifacts.

## Blocking Findings

None.

## Non-Blocking Findings

**N1. The sidecar decision still runs ahead of the final approval.**
- `v0r02f_retry_authorization.json` → `user_decision_verbatim` translates as: "I'm going to sleep. Write the version to launch tomorrow morning now, set the cutoff at 12:00 tomorrow morning, have Claude re-review it, and when I wake up it can start directly."
- Both the sidecar and the authorization source record `decision:"AUTHORIZE_ONE_RETRY"`.
- The user's wording ("can start directly") could be read as pre-approval. However, request §4 still requires a separate final morning approval binding fresh facts.
- That package posture is stricter than the verbatim text, and is correct. The final approval must not be skipped on the strength of the sidecar.
- The 12:00 cutoff the user asked for is honoured: `start_cutoff_utc 2026-11-05T04:00:00+00:00` equals 12:00+08:00.

**N2. The hold identity is not named.**
- The failure report says `v0r02e-hold` "remains active pending an explicit user decision".
- Request §4 requires "a new occupancy window and unreleased hold", and §6 says "release hold", but neither names which hold (`v0r02e-hold` or a new V0R02F hold).
- The final approval should name the hold explicitly.

**N3. The clock record is now about 15+ hours stale and its reuse is not stated in prose.**
- The plan, both specs and request §3 cite `scaleout_clock_remeasure_v0r02d/…/clock_measurement.json` (`444e2530`), offset −244.
- The V0R02E request disclosed this reuse in prose. Here it is visible only from the path.
- The 300 s margin still bounds the risk. Drift since the measurement is unmeasured.
- A fresh clock check at approval time would be prudent, but is not required by the stated scope.

**N4. Traceability gaps carried over from prior N3.**
- `v0r02f_validation_result.json` names no validator SHA (validator v2 `1b03e82e` is cited only in the request).
- It does not bind the validation spec or the script SHA. It records only `control_upload_script_bytes`.
- The validation spec `1c17f490` is bound by neither the request nor the init draft.
- The chain still closes through other bindings:
  - init → plan and manifest;
  - manifest → script;
  - validation spec → batch spec, script, manifest, upload list and plan.

**N5. Some values cannot be verified from supplied text.**
- `approved_ledger_v2_sha256 e5ef502f`
- `rchar_formula_sha256 8c18be8a`
- `batch_sources_v5.json 716fcbc7`
- the revision-268 ledger contents and `FAILED_PRESERVED` state (known only from validation fields)
- the sidecar `user_decision_reference 4792c885` (I cannot compute SHA-256)
- the request §1 claims about `v0r02b` and `v0r02c` (no evidence for them is supplied)

**N6. The transcript SHA is not cross-referenced in the failure report.**
- The failure report records no stdout or stderr SHA.
- The request's "byte-identical to original runner evidence" claim therefore rests on labels.
- I recounted both sizes; see Check 2.

**N7. The `_utc`-named fields still carry `+08:00` values.** This is labelling only, carried over.

## Evidence

### Check 1 — SHAs and bindings

**Init draft (`e47e93d4`)**

| Field | Value | Matches |
|---|---|---|
| `approved_plan_sha256` | `507321ba` | plan ✓ |
| `approved_upload_manifest_sha256` | `b56cc87a` | manifest ✓ |
| `approved_retry_approval_sha256` | `ce95fd9e` | sidecar ✓ |
| `request_document_sha256` | `800f47d5` | request ✓ |
| driver / gate / runner | `4b948272` / `d22f1c5f` / `d505de40` | request §2 ✓ |
| `batch_id`, `approved_role` | `v0r02f`, `V0` | ✓ |

**Manifest (`b56cc87a`)**
- `script_sha256` is `3dc5a4e9` ✓ and `plan.sha256` is `507321ba` ✓.
- `files[]` are:
  - `extraction_request.json` `37d0bbe4`;
  - `control_policy.json` `187227f0`;
  - `worker_request.json` `57dccabe`.
- These exactly equal the three `receive_one <path> <sha>` calls in `control_upload.sh` ✓.

**Upload list (`9b219ff1`)**
- Same three remote paths and SHAs.
- Local paths are under `v0r02f\bundle\…veh-47\` ✓.

**Plan (`507321ba`)**
- `jobs` has length 1. `jobs[0]` has:
  - `attempt_id` `v0r02f-…veh-47`;
  - `policy_sha256` `187227f0` and `request_sha256` `37d0bbe4`;
  - `worker_request` `requests/v0r02f/…` `57dccabe` ✓.
- `role_ledger` is `ledger_revision_000268.json` `431b0baa`, equal to request §1 and the batch spec ✓.
- `remote_worker.sha256` `37c3bef5` equals validation `worker_sha256` ✓.
- These match the worker request:
  - `parents_csv` `ff525b69`;
  - `las_vegas` `9cb10684`;
  - `stat_report` `b2de1b37`;
  - `freeze` `e3450a0c` ✓.

**Worker request (`57dccabe`)**
- `control_sha256` carries policy `187227f0`, request `37d0bbe4`, freeze `e3450a0c`, parents `ff525b69` and contract `7889bf9a`.
- These are identical in the argv `--*-sha256` values and in `extraction_controls.*.sha256` ✓.
- `extraction_tool.sha256` `32895ddf` equals extraction request `code_sha256["formal_data_extract_v5.py"]` and policy `tool_sha256` ✓.
- Every `runs/` and `requests/` path uses `v0r02f`. No `v0r02e` string appears ✓.

**Control policy (`187227f0`)**
- `request_sha256` `37d0bbe4` ✓, `roles:["V0"]`, `expires_at 2026-11-05T12:50:00+08:00` ✓.
- The policy hash changed from V0R02E's `d40e7b9c` only because the expiry changed.
- The extraction request contains no batch, attempt or time fields, so its unchanged `37d0bbe4` is consistent.

**Sidecar (`ce95fd9e`)**
- `new_attempt_id` `v0r02f-…`, policy `187227f0`, request `37d0bbe4` ✓.
- `previous_attempt_id` `v0b05-…` ✓.

**Validation result (`f77fb28b`)**
- `plan_sha256` ✓.
- `retry_approval_sha256` and `approved_retry_approval_sha256` are both `ce95fd9e` ✓.
- `driver_sha256` and `preparer_sha256` ✓.
- `worker_checks[0].request_sha256` `57dccabe` ✓.

**Validation spec (`1c17f490`)**
- Binds `batch_spec 36f5c8a2`, script `3dc5a4e9`, manifest `b56cc87a`, upload list `9b219ff1` and plan `507321ba` ✓.

**Common timestamp**
- `created_at_utc` / `approved_at_utc` is `2026-11-04T22:33:12.3442969+08:00`.
- It is identical in plan, worker, batch spec, validation spec, validation result, sidecar and authorization ✓.

**Hand spot-decoded base64 in `control_upload.sh`**
- Worker payload:
  - begins `{"attempt_id":"v0r02f-2021.`;
  - contains `"created_at_utc":"2026-11-04T22:33:12.3442969+08:00"`;
  - contains `"policy":"187227f0…`;
  - ends `…"true_start_deadline_utc":"2026-11-05T12:05:00+08:00","work_root":…`.
- Policy payload contains `"expires_at":"2026-11-05T12:50:00+08:00"`.
- Full byte equality is enforced at runtime by `receive_one`'s `sha256sum` checks before and after `mv -n`.

### Check 2 — Scope and preservation

**Single parent, single role**
- The plan has one job.
- Both specs have `parents:["2021.07.23.00.10.00_veh-47"]`.
- The extraction request has `parent_logs` of length 1, and both `db_files[].parent_log` values are `veh-47`.
- The validation result has `parent_count:1` and `retry_parent` `veh-47`.
- Role is V0 throughout ✓.

**Pre-run state**
- Validation `worker_checks[0].ledger_state` is `"FAILED_PRESERVED"` and `latest_ledger_revision` is 268 ✓.

**No overwrite of earlier attempts**
- The script writes only to a fresh `requests/v0r02f`.
- It guards with `test ! -e "$TARGET"; test ! -L "$TARGET"`.
- `receive_one` requires the partial and final files to be absent and uses `mv -n`.
- Request §1 preserves `v0b05`, `v0r02b`, `v0r02d` and `v0r02e`. §6 forbids retry and cleanup ✓.

**V0R02E failure evidence agrees across report and transcripts**
- Stdout has 60 `hard_pass=false` samples, at elapsed 0–1770.
- The script then sleeps 30 s, and the loop top emits `PREFLIGHT_TIMEOUT samples=60 elapsed_seconds=1800`, which equals stderr ✓.
- Report ranges against transcript extremes:

| Metric | Report range | Transcript min | Transcript max |
|---|---|---|---|
| load1 | 2.09–8.33 | #46 | #17 |
| MemAvailable (KiB) | 31,515,216–45,721,636 | #17 | #58 |
| I/O PSI some avg60 | 12.67–63.07 | #2 | #60 |
| I/O PSI full avg60 | 11.36–59.70 | #1 | #60 |

- There is no `CONTROL_UPLOAD_PREPARED` line ✓.
- Runner interval 21:47:42.67 → 22:17:44.32 equals 1801.64 s ✓.

**Byte counts recomputed**
- Stdout: the base line (1-digit index and elapsed) is 137 bytes. All load1 values are 4 characters, all memory values 8 digits, all PSI values 5 characters.
  - 60 × 137 = 8,220.
  - Two-digit indices add 51.
  - Longer elapsed values add 3 + 60 + 78.
  - Total: **8,412 bytes** ✓.
- Stderr: 50 bytes ✓. The content is identical to the V0R02D stderr, so the shared `ed4bce0f` label is expected.

### Check 3 — Timing

**Values agree across artifacts**
- Deadline 12:05+08:00 in plan, worker (JSON and base64), batch spec, `v0r02f_spec` and request §3 ✓.
- Cutoff: `start_cutoff_utc 04:00Z` = 12:00+08:00 = 12:05 − 300 s (`clock_safety_margin_seconds 300`), matching request §3 ✓.
- Expiry 12:50 in policy, both specs and request ✓. That is deadline + 45 min, the same spacing as V0R02E.
- Mainline 14:00 in plan, worker, both specs and request ✓.
- Offset −244 in plan, worker, batch spec and request ✓.

**Worst-case run fits the window**
- If extraction starts at 12:05, `parent_timeout 1080` ends it by about 12:23.
- 12:23 is before expiry (12:50) and before 14:00 − `stop_before_mainline_seconds 2880` (13:12) ✓.

**Final approval obligation**
- Request §3 and §4 require final approval to freshly confirm the quiet window through 14:00, or the bundle must not run ✓.

### Check 4 — Thresholds and fail-closed behaviour

- `hard_gate_passes()` evaluates `l <= 24.0 && m >= 8388608 && s <= 10.0 && f <= 5.0`, unchanged ✓.
- The worker and plan `gates` are unchanged:
  - hard I/O 10/5, load1 24, mem 8388608;
  - wait 1800, parent timeout 1080;
  - start I/O 2.0/1.0, 2 consecutive samples, 30 s interval, stop-before-mainline 2880.
- The plan also carries `minimum_cooldown_seconds 60` ✓.
- `read_pressure()` times out at `-ge 1800`, prints to stderr and calls `return 1`. Under `set -eu` the bare `read_pressure` call aborts.
- It runs before `test -d "$ROOT"`, `mkdir` and any `receive_one`, and reads only `/proc`.
- The V0R02E run empirically confirms the timeout is closed before the first write ✓.

### Check 5 — CUDA token and access limits

- `"CUDA_VISIBLE_DEVICES="` appears exactly once in the worker `extraction_argv`, inside the `env -i` segment, with an empty value. It appears nowhere else in the worker JSON.
- The validation result records `cuda_visible_devices_empty_exactly_once:true` ✓.
- No other access is authorized:
  - only role V0, with no B or mini role and no other parent;
  - `numeric_arrays_opened:false`;
  - request §6 keeps arrays unopened and the loader unused;
  - request §3 says "CPU only; no GPU process" ✓.

### Check 6 — Path length and script size

- `longest_local_evidence_path.length` is 234, below `max_local_evidence_path_length_exclusive` 240 (validation spec: 240) ✓.
- `control_upload_script_bytes` is 21,803, below 1 MiB ✓.
- The count is plausible because it equals V0R02E's:
  - all changed values are length-preserving (`e`→`f`; the timestamp, expiry, deadline and mainline strings have equal widths; the policy hash is 64 hex characters);
  - so the JSON lengths and base64 lengths are unchanged.

### Check 7 — Local only, no authorization

- Request status is `NOT_APPROVED_FOR_SERVER_EXECUTION; FRESH_CROSS_FAMILY_EXACT_BUNDLE_REVIEW_REQUIRED`, and §1 says it authorizes nothing.
- Validation result: `status STRICT_BUNDLE_VALIDATED_LOCAL_ONLY_NOT_AUTHORIZED`, `execution_authorized:false`, `server_connected:false`.
- Policy: `candidate_status PROPOSED_CONTROL_ONLY_NOT_CURRENT_EXECUTION_AUTHORIZATION`.
- The init draft has no authorization field.
- Request §4 requires the final approval to bind:
  - occupancy window and hold;
  - VPN and local-awake facts;
  - quiet window through 14:00;
  - `running=false`;
  - request SHA, sidecar SHA and attempt id;
  - the PASS response SHA.
- Request §4 also requires no automatic reconnect, and §6 forbids automatic hold release ✓.

### Check 8 — New blocking inconsistencies

None found. The changed bindings (policy hash, timestamps, deadline, expiry and mainline) are propagated consistently. Items worth attention are N1–N7.

## Limits

- **Reviewer:** Anthropic, Claude Opus 5.5 (Claude family). Fresh, single-turn, read-only session, cross-family relative to Codex.
- **No execution:** no code was executed and no hashes were computed. SHA labels were taken as given and checked only for consistency between documents.
- **Partial decoding:** the base64 payloads were spot-decoded by hand, not fully decoded.
- **Not supplied:** the ledger revision-268 file, the tool sources, the V0R02E bundle (needed for a byte diff) and the `v0r02b` evidence.
- **Reliance:** unchanged tool-chain findings rely on prior PASS `a59aaace`.
- **Not authorization:** this verdict authorizes no policy initialization, gate open, VPN or server access, upload, extraction, retry, cleanup, data/array/loader access, GPU use or hold release. A separate exact morning user approval is required (see N1 and N2), and any execution must respect the 12:00+08:00 cutoff.