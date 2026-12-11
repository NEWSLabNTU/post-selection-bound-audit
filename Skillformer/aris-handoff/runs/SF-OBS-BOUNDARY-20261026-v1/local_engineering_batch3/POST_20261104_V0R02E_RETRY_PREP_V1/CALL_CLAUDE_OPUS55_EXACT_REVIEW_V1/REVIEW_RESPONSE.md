VERDICT: PASS
SCOPE_COMPLETE: yes
BLOCKING_COUNT: 0

## Scope Read

This is a fresh, single-turn, read-only review under `CLAUDE_V0R02E_EXACT_BUNDLE_REVIEW_REQUEST_V1.md` (`131d7c46…`). The scientific scope and tool chain are taken as closed by the prior V0R02D PASS (`de0f5e6a…`). Its N1–N7 and R1–R5 are not reopened unless a changed binding makes them relevant.

I read every supplied document in full:

**Prior PASS and V0R02D failure evidence**
- `CALL_CLAUDE_OPUS55_B1_REREVIEW_V2/REVIEW_RESPONSE.md` (`de0f5e6a`)
- `V0R02D_EXECUTION_20261104/CONTROL_UPLOAD_FAILURE_REPORT_V1.md` (`a135e7ee`)
- `V0R02D_CONTROL_UPLOAD_STDOUT_TRANSCRIPT_V1.txt` (`ab51be31`)
- `V0R02D_CONTROL_UPLOAD_STDERR_TRANSCRIPT_V1.txt` (`ed4bce0f`)

**V0R02E bundle under `SCALEOUT_BATCHES_20261031/v0r02e/`**
- `control_upload.sh` (`fed2378f`)
- `control_upload_manifest.json` (`4642212b`)
- `bundle/plan.json` (`201aecae`)
- `bundle/upload_list.json` (`8ebbbc52`)
- `bundle/…veh-47/worker_request.json` (`bd0240c3`)
- `bundle/…veh-47/extraction_request.json` (`37d0bbe4`)
- `bundle/…veh-47/control_policy.json` (`d40e7b9c`)

**Retry ledger sidecar**
- `ledgers/V0/retry_approvals/v0r02e-…veh-47.json` (`258518f9`)

**V0R02E prep documents under `POST_20261104_V0R02E_RETRY_PREP_V1/`**
- `V0R02E_RETRY_EXECUTION_REQUEST_V1.md` (`98fa827f`)
- `V0R02E_RUNTIME_POLICY_INIT_DRAFT_V1.json` (`55ad7319`)
- `v0r02e_retry_authorization.json` (`1bda1125`)
- `v0r02e_canonical_batch_spec.json` (`bd943c5b`)
- `v0r02e_validation_spec.json` (`b66d43de`)
- `v0r02e_validation_result.json` (`8bc1ee85`)
- `v0r02e_spec.json` (`c85f9e29`)

All 17 SHA labels pinned in the review request match the supplied document labels. These are the four prior/failure artifacts plus the 13 package artifacts.

## Blocking Findings

None.

## Non-Blocking Findings

**N1. The retry sidecar says `AUTHORIZE_ONE_RETRY`, but the user's verbatim text only authorizes preparation now.**
- `v0r02e_retry_authorization.json` → `user_decision_verbatim` reads "那为什么不现在就准备好呢？然后到时间我就批准然后就可以直接开始了". In English: "why not prepare it now; when the time comes I'll approve and it can start directly".
- That is an instruction to prepare, with approval deferred.
- Both the sidecar (`258518f9` → `decision`) and the authorization source record `"decision":"AUTHORIZE_ONE_RETRY"`.
- This does not block, for three reasons:
  - the execution request (`98fa827f` §4–§5) requires a separate final approval that binds this sidecar SHA;
  - `v0r02e_validation_result.json` sets `execution_authorized:false`;
  - the policy's `candidate_status` is `PROPOSED_CONTROL_ONLY_NOT_CURRENT_EXECUTION_AUTHORIZATION`.
- No one should treat the sidecar alone as the user's execution approval. The final approval must be explicit.

**N2. The sidecar's `user_decision_reference` cannot be checked against the verbatim text.**
- The reference is `verbatim-sha256:1004adc1…`. I cannot compute SHA-256, so I cannot confirm it hashes the verbatim string in `1bda1125`.
- This is the same label-trust limit as the prior review.

**N3. The validation result does not name its validator or bind the validation spec.**
- `v0r02e_validation_result.json` records `builder_sha256 a7b1614f…` and `preparer_sha256` `00078da1` (which matches the request).
- It has no field for validator v2 `1b03e82e…`, which the request cites.
- It also does not bind the validation spec `b66d43de`, the manifest, the upload list or the script SHA. It records only `control_upload_script_bytes`.
- The validation spec itself is bound by neither the request nor the init draft.
- The chain still closes through other bindings:
  - the init draft binds the plan and manifest;
  - the manifest binds the script;
  - the validation spec separately binds all four bundle files.
- This is a traceability gap, not an inconsistency.

**N4. Some pins cannot be cross-checked from supplied text.**

| Pin | Where it appears | Why it is unverifiable |
|---|---|---|
| `approved_ledger_v2_sha256 e5ef502f…` | init draft | The ledger revision268 file is not supplied. |
| `rchar_formula_sha256 8c18be8a…` | validation result | No other supplied text carries it. |
| `batch_sources_v5.json 716fcbc7…` | validation spec | No other supplied text carries it (same as prior R3). |
| `FAILED_PRESERVED` / revision 268 | validation result `worker_checks[0].ledger_state`, `latest_ledger_revision`; plan `role_ledger` SHA `431b0baa` | Known only from these fields; the ledger itself is not supplied. |

**N5. The clock record is reused from V0R02D.**
- The plan, both specs and the request cite `scaleout_clock_remeasure_v0r02d/…/clock_measurement.json` (`444e2530`), with offset −244.
- This is disclosed in request §3 and bounded by the 300 s safety margin. Drift since that measurement is unmeasured.

**N6. The stdout transcript size was not recounted.**
- I did not recount the 8,412-byte stdout transcript.
- I did recount the stderr transcript: `PREFLIGHT_TIMEOUT samples=60 elapsed_seconds=1800\n` is exactly 50 bytes ✓.

**N7. The prior N7/R5 naming issue carries over.**
- `_utc`-named fields still carry `+08:00` values. This is labelling only.

## Evidence

### Check 1 — SHAs and bindings

**Init draft (`55ad7319`)**

| Field | Value | Matches |
|---|---|---|
| `approved_plan_sha256` | `201aecae` | plan ✓ |
| `approved_upload_manifest_sha256` | `4642212b` | manifest ✓ |
| `approved_retry_approval_sha256` | `258518f9` | sidecar ✓ |
| `request_document_sha256` | `98fa827f` | request ✓ |
| `approved_driver_sha256` | `4b948272` | request §2 ✓ |
| `approved_gate_sha256` | `d22f1c5f` | request §2 ✓ |
| `approved_runner_sha256` | `d505de40` | request §2 ✓ |
| `batch_id` / `approved_role` | `v0r02e` / `V0` | ✓ |

**Manifest (`4642212b`)**
- `script_sha256` is `fed2378f`, matching the script label ✓.
- `plan.sha256` is `201aecae` ✓.
- `files[]` carry `37d0bbe4`, `d40e7b9c` and `bd0240c3`.
- Their remote paths equal the three `receive_one` targets in `control_upload.sh` ✓.

**Upload list (`8ebbbc52`)**
- Same three remote paths and SHAs.
- Local paths are under `v0r02e\bundle\…veh-47\` ✓.

**Plan (`201aecae`)**
- `jobs[0]`:
  - `attempt_id` is `v0r02e-2021.07.23.00.10.00_veh-47`;
  - `policy_sha256` is `d40e7b9c` and `request_sha256` is `37d0bbe4`;
  - `worker_request.sha256` is `bd0240c3`, at path `requests/v0r02e/…` ✓.
- `role_ledger` is `ledger_revision_000268.json` `431b0baa`, which equals request §1 and the canonical batch spec ✓.
- `remote_worker.sha256` is `37c3bef5`, which equals the validation result's `worker_sha256` ✓.
- These also match the worker request:
  - `parents_csv` `ff525b69`;
  - `map_reports.las_vegas` `9cb10684` (worker `map_report`);
  - `stat_report` `b2de1b37`;
  - `freeze_sha256` `e3450a0c` ✓.

**Worker request (`bd0240c3`)**
- `control_sha256` contains `request 37d0bbe4`, `policy d40e7b9c`, `freeze e3450a0c`, `parents ff525b69` and `contract 7889bf9a`.
- These are identical in the argv `--*-sha256` values and in `extraction_controls.*.sha256` ✓.
- `extraction_tool.sha256` is `32895ddf`, which equals `code_sha256["formal_data_extract_v5.py"]` in the extraction request and `tool_sha256` in the policy ✓.
- All `runs/` and `requests/` paths use `v0r02e`. No `v0r02b`, `v0r02c` or `v0r02d` string appears ✓.
- `created_at_utc` is `19:54:42.5661364+08:00`, equal to the plan, specs, validation spec/result and sidecar ✓.

**Control policy (`d40e7b9c`)**
- `request_sha256` is `37d0bbe4` ✓.
- `roles` is `["V0"]`.
- `expires_at` is 23:15+08:00, equal to `policy_expires_at` in both specs ✓.

**Retry sidecar (`258518f9`)**
- `new_attempt_id` is `v0r02e-…veh-47`.
- `policy_sha256` is `d40e7b9c` and `request_sha256` is `37d0bbe4` ✓.
- `previous_attempt_id` is `v0b05-…`, the preserved failed extraction attempt named in request §1 ✓.

**Validation spec (`b66d43de`)**
- It binds:
  - `batch_spec` `bd943c5b` ✓;
  - `control_upload_script` `fed2378f` ✓;
  - `control_upload_manifest` `4642212b` ✓;
  - `upload_list` `8ebbbc52` ✓;
  - `plan` `201aecae` ✓.

**Validation result (`8bc1ee85`)**
- `plan_sha256` ✓.
- `retry_approval_sha256` and `approved_retry_approval_sha256` are both `258518f9` ✓.
- `driver_sha256` ✓ and `preparer_sha256` ✓.
- `worker_checks[0].request_sha256` is `bd0240c3`, which is the worker request ✓.
- `start_cutoff_utc` is `14:25Z`, which equals 22:25+08:00 (22:30 − 300 s) ✓.

**Spot-decoded base64 in `control_upload.sh`**
- The worker payload:
  - begins `{"attempt_id":"v0r02e-2021.07.23.00.10.00_veh-47",`;
  - contains `"created_at_utc":"2026-11-04T19:54:42.5661364+08:00"`;
  - contains `runs/v0r02e/`;
  - contains `"CUDA_VISIBLE_DEVICES=",`;
  - ends `"true_start_deadline_utc":"2026-11-04T22:30:00+08:00","work_root":"/mnt/disk1/thsxw/skillformer_obs_boundary_v1"}\n`.
- The policy payload contains `"expires_at":"2026-11-04T23:15:00+08:00"` and `"roles":["V0"]`.
- Full byte equality is enforced at runtime: `receive_one` runs `sha256sum` against the expected hash before and after `mv -n`.

### Check 2 — Scope limited to one V0 parent, prior attempts preserved

- Every artifact names a single parent:
  - plan `jobs` has length 1;
  - both specs have `parents:["2021.07.23.00.10.00_veh-47"]`;
  - extraction request `parent_logs` has one entry, and both `db_files[].parent_log` values are `veh-47`;
  - validation result has `parent_count:1`.
- Role is `V0` throughout ✓.
- The new attempt id is `v0r02e-…`.
- Pre-run state: `ledger_state:"FAILED_PRESERVED"`, `latest_ledger_revision:268` (validation result) ✓.
- Nothing overwrites or cleans up earlier attempts:
  - the script writes only under a fresh `requests/v0r02e`;
  - it guards with `test ! -e "$TARGET"` and `test ! -L`;
  - `receive_one` requires the partial and final files to be absent and uses `mv -n`;
  - runs paths are `runs/v0r02e/…`.
- Request §6 forbids retry and cleanup.
- The V0R02D failure is preserved and disclosed (request §1; failure report "retry: none", "cleanup: none").

**V0R02D failure evidence agrees across report and transcripts**
- The stdout transcript has 60 `hard_pass=false` samples, at elapsed 0–1770 s.
- The script then sleeps 30 s. On the next loop it emits `PREFLIGHT_TIMEOUT samples=60 elapsed_seconds=1800`, which equals the stderr transcript ✓.
- The report's ranges match the transcript:

| Metric | Report range | Transcript min | Transcript max |
|---|---|---|---|
| load1 | 2.07–5.45 | #25 | #59 |
| MemAvailable (KiB) | 43,507,992–49,493,804 | #59 | #6 |
| I/O PSI some avg60 | 48.45–60.94 | #50 | #60 |
| I/O PSI full avg60 | 46.31–58.05 | #50 | #60 |

- There is no `CONTROL_UPLOAD_PREPARED` line, so no write occurred ✓.

### Check 3 — Thresholds unchanged, timeout fails closed

- `hard_gate_passes()` in `control_upload.sh` evaluates `exit !(l <= 24.0 && m >= 8388608 && s <= 10.0 && f <= 5.0)`. This is identical to the V0R02D values recorded in the prior PASS ✓.
- In `read_pressure()`:
  - the wait times out at `-ge 1800`, printing `PREFLIGHT_TIMEOUT` to stderr and calling `return 1`;
  - under `set -eu` the bare `read_pressure` call aborts the script;
  - a failing `test` or regex check inside `read_pressure_sample` also aborts it.
- `read_pressure` runs before any `test -d "$ROOT"`, `mkdir` or `receive_one`. It reads only `/proc`, so a timeout fails closed before the first write and before any data read ✓.
- The worker and plan `gates` blocks are unchanged from those the prior PASS verified:
  - hard I/O full 5.0, some 10.0;
  - load1 24.0, mem 8388608;
  - wait 1800, parent timeout 1080;
  - start I/O full 1.0, some 2.0;
  - 2 consecutive samples, 30 s interval, stop-before-mainline 2880.
- The plan additionally carries `minimum_cooldown_seconds 60`.
- Request §3 discloses that I/O PSI risk may recur, without relaxing any gate.

### Check 4 — CUDA token and access limits

- `"CUDA_VISIBLE_DEVICES="` appears exactly once in the worker request's `extraction_argv`, inside the `env -i` segment, with an empty value.
- It appears nowhere else in the worker JSON.
- The validation result records `cuda_visible_devices_empty_exactly_once:true` ✓.
- No other access is authorized:
  - the only role is V0 (policy `roles:["V0"]`);
  - there is no B or mini role, and no other parent;
  - `numeric_arrays_opened:false`;
  - request §6 keeps arrays unopened and the loader unused;
  - request §3 says "CPU only; no GPU process" ✓.

### Check 5 — Path length and script size

- `longest_local_evidence_path.length` is 234, below `max_local_evidence_path_length_exclusive` 240 (validation spec: 240) ✓.
- `control_upload_script_bytes` is 21,803, below 1 MiB ✓.
- That byte count is plausible because the d→e substitutions preserve length. It is bound via `script_sha256` in the manifest and the validation spec.

### Check 6 — Local only, no authorization

- The request status is `NOT_APPROVED_FOR_SERVER_EXECUTION; FRESH_CROSS_FAMILY_EXACT_BUNDLE_REVIEW_REQUIRED`.
- Request §1 says the document authorizes nothing.
- Validation result: `status STRICT_BUNDLE_VALIDATED_LOCAL_ONLY_NOT_AUTHORIZED`, `execution_authorized:false`, `server_connected:false`.
- Policy: `candidate_status PROPOSED_CONTROL_ONLY_NOT_CURRENT_EXECUTION_AUTHORIZATION`.
- The init draft is a draft with no authorization field.
- Request §4 requires a fresh final approval that binds:
  - the occupancy window and unreleased hold;
  - VPN and local-awake facts;
  - the quiet window and `running=false`;
  - the request SHA, sidecar SHA and attempt id;
  - this PASS response SHA.
- The `v0r02d-hold` remains active pending a user decision (failure report) ✓.

### Check 7 — New blocking inconsistencies

- None found.
- Time values agree everywhere:
  - deadline 22:30;
  - cutoff 22:25 / 14:25Z;
  - expiry 23:15;
  - mainline 00:00;
  - offset −244.
- The remaining items are N1–N7 above.

## Limits

- **Reviewer:** Anthropic, Claude Opus 5.5 (Claude family). This was a fresh, single-turn, read-only session, cross-family relative to Codex.
- **No execution:** I executed no code and computed no hashes. SHA labels were taken as given and checked only for consistency between documents.
- **Partial decoding:** the base64 payloads were spot-decoded by hand, not fully decoded. The ledger revision268 file, the V0R02D bundle (needed for a byte diff) and the tool sources were not supplied.
- **Reliance:** unchanged tool-chain findings rely on prior PASS `de0f5e6a`.
- **Not authorization:** this verdict authorizes no policy initialization, gate open, VPN or server access, upload, extraction, retry, cleanup, data/array/loader access, GPU use or hold release. A separate exact user approval is required (see N1), and any execution must respect the 22:25 cutoff.