VERDICT: PASS
SCOPE_COMPLETE: yes
BLOCKING_COUNT: 0

## Scope Read

This is a fresh, read-only review of the exact `v0r02b` bundle under `CLAUDE_V0R02B_EXACT_BUNDLE_REVIEW_REQUEST_V1.md` (`aa8e114a…`). I read only the supplied text.

**Prior reviews**
- review205 response `CALL06_V0_RETRY_EVIDENCE/REVIEW_RESPONSE.md` (`518e8e4c…`)
- review212 response `CALL11_V0R01_EXACT_BUNDLE/REVIEW_RESPONSE.md` (`d54f35a9…`)

**Request and preparation files (`POST_20261104_V0R02_REBUILD_REV268_V1/`)**
- `V0R02B_RETRY_EXECUTION_REQUEST_V1.md` (`1d0e4e54…`)
- `V0R02B_RUNTIME_POLICY_INIT_DRAFT_V1.json` (`23c4220d…`)
- `USER_APPROVAL_CONTEXT_V1.md`
- `LOCAL_PREPARATION_REPORT_V1.md`
- `v0r02b_retry_authorization.json`
- `v0r02b_spec.json`
- `v0r02b_canonical_batch_spec.json` (`97d480f7…`)
- `v0r02b_validation_spec.json` (`db2f0a51…`)
- `v0r02b_validation_result.json` (`10720595…`)

**Bundle files (`SCALEOUT_BATCHES_20261031/v0r02b/`)**
- `control_upload.sh` (`b0e388ac…`)
- `control_upload_manifest.json` (`97c12bb2…`)
- `bundle/plan.json` (`3274a8ee…`)
- `bundle/upload_list.json` (`a8e677d3…`)
- Per-parent `worker_request.json` (`238bafe3…`), `extraction_request.json` (`37d0bbe4…`) and `control_policy.json` (`acdcb119…`)

**Ledger and supporting evidence**
- Retry sidecar `ledgers/V0/retry_approvals/v0r02b-2021.07.23.00.10.00_veh-47.json` (`45e0dd33…`)
- `ledgers/V0/ledger_revision_000268.json` (`431b0baa…`)
- v0b05 `failure_record.json` (`850c70dd…`)
- `batch_sources_v5.json` (`716fcbc7…`)
- `clock_measurement.json` (`31cc7acf…`)

**Tools (read only to check bindings)**
- gate v11 (`d22f1c5f…`), runner v7 (`d505de40…`), driver v16 (`4b948272…`), preparer v2 (`00078da1…`), validator v2 (`1b03e82e…`)
- `formal_extraction_ledger_v2.py` (`e5ef502f…`)

Prior review205 and review212 findings were not reopened.

## Blocking Findings

None.

## Non-Blocking Findings

**N1. Every `created_at_utc` is earlier than the ledger revision it pins.**
- The value `2026-11-04T14:03:47.6726448+08:00` (= `06:03:47Z`) appears in:
  - `v0r02b_canonical_batch_spec.json`, `plan.json` and `worker_request.json`;
  - `v0r02b_validation_spec.json` and `v0r02b_validation_result.json`;
  - the sidecar `approved_at_utc` and `v0r02b_retry_authorization.json`.
- Revision 268 has `updated_at_utc 2026-11-04T06:32:28.674530Z`, and the v0r01 attempt it records only started at `06:29:44Z`.
- So a bundle that pins revision 268 cannot have been created at `06:03:47Z`. The timestamp is being inherited from the original authorization time, which is also the timestamp review212 N2 noted for v0r01.
- No gate consumes this field. The validator records `validation_time_source: datetime.now(timezone.utc)`, so its cutoff checks use real time. This is a provenance-labelling defect, not a safety defect.
- Recommendation: disclose this in the request, or have future preparers stamp the actual build time separately from `approved_at_utc`.

**N2. The stated cause of the prior failure is not evidenced by the supplied failure record.**
- Request §1 says receipt v5 lacked the worker-required `run()` interface.
- The supplied `failure_record.json` records only `reason: "worker exit code 1"`.
- The claim is consistent with the bundle now pinning receipt v6 (`03d37853…`, the same chain v0r01 passed with). However, the specific cause cannot be confirmed from the supplied text.

**N3. The longest-path claim depends on the validator's list of evidence filenames.**
- I hand-counted the reported `handshake_timing.json` path at exactly 234 characters.
- Under the same directory, a file named `supervisor_exit_code.txt` would give 237 characters, and `supervisor_receipt.json` would give 236.
- Whether such files are written locally depends on the runner's evidence-name set, which was not supplied.
- Even the worst of these names stays below 240.

**N4. Gate-time facts are still unbound.** As in review212 N6:
- `occupancy_window_id=v0-retry-v0r02b-hold`, the coexistence fields and the verbatim gate init/open/close commands appear in no bound artifact.
- The midnight mainline time is baked into `worker_request.json`, `plan.json` and the specs. Any change at reconfirmation requires a rebuild, not just a re-approval.

**N5. The approval wording carries over from v0r01 (review212 N1).**
- The same verbatim text (`批准，VPN已经连接`, reference `verbatim-sha256:05c5e8bc…`) backs `decision: AUTHORIZE_ONE_RETRY`.
- This is now adequately mitigated:
  - `USER_APPROVAL_CONTEXT_V1.md` states the text is not execution approval.
  - Request §4 now explicitly requires fresh ratification of the request SHA, the sidecar SHA and the attempt ID.

**N6. The timing window is tight.**
- The bundle reuses v0r01's same-day deadline (17:00), cutoff (16:55) and expiry (17:45).
- The rebuild could only start after `14:32+08:00`. Review, the final user approval, control-upload and record-result must all finish before 16:55, or the bundle expires and must be rebuilt.
- This fails closed, but it should be stated plainly to the approver.

## Evidence

### Q1. Parent, preserved failure, retry decision, revision 268 and tools

**Parent row in revision 268:**
- `2021.07.23.00.10.00_veh-47` has `state: FAILED_PRESERVED` and `active_attempt: null`.
- Its single history attempt is `v0b05-2021.07.23.00.10.00_veh-47`, with `terminal_record.kind: failure_record` and SHA `850c70dd…`.
- That SHA matches the supplied failure record, whose `attempt_id`, `parent_log`, `role V0` and schema all match.

**Revision 268 binding:**
- `revision: 268`, chained to revision 267 via `previous_ledger_sha256 128d6fbc…`.
- `plan.json.role_ledger` and `v0r02b_canonical_batch_spec.json.role_ledger` both pin `ledger_revision_000268.json` with `431b0baa…`.
- `validation_result.latest_ledger_revision` is 268.

**Revision 268 records v0r01's outcome:**
- The v0r01 parent `2021.07.22.17.54.22_veh-17` is `ENGINEERING_ACCEPTED`.
- Its v0b04 failure is preserved as the first history entry, and its retry pin is `9e1a437e…`, matching review212.

**One parent only:**
- `plan.jobs` has length 1.
- `validation_result.parent_count` is 1, and `worker_checks[0].ledger_state` is `FAILED_PRESERVED`.

**Retry decision (sidecar):**
- `previous_attempt_id = v0b05-…_veh-47`, which matches the ledger.
- `new_attempt_id = v0r02b-2021.07.23.00.10.00_veh-47`, which matches `plan.jobs[0].attempt_id` and `worker_request.attempt_id`.
- `decision = AUTHORIZE_ONE_RETRY`.
- The sidecar's 11 keys exactly equal `RETRY_KEYS` in `formal_extraction_ledger_v2.py` and appear in sorted canonical order.

**Tool SHAs:**

| Tool | SHA | Matches |
|---|---|---|
| gate v11 | `d22f1c5f` | init draft; request §2 |
| runner v7 | `d505de40` | init draft; request §2 |
| driver v16 | `4b948272` | init draft; `runner_v7.DRIVER_V16_SHA256`; `validation_result.driver_sha256` |
| preparer v2 | `00078da1` | `validation_result.preparer_sha256`; `validator_v2.PREPARER_RETRY_V2_SHA256` |
| validator v2 | `1b03e82e` | request §2 |
| ledger tool | `e5ef502f` | init `approved_ledger_v2_sha256` (this is the tool, not revision 268, as review212 N4 noted) |

### Q2. Sidecar bindings and gates

**Request and policy bindings:**
- Sidecar `request_sha256 37d0bbe4…` matches:
  - `extraction_request.json`;
  - `plan.jobs[0].request_sha256`;
  - `worker_request.control_sha256.request` and the `--request-sha256` argv;
  - `control_policy.formal_data_extraction.request_sha256`.
- Sidecar `policy_sha256 acdcb119…` matches:
  - `control_policy.json`;
  - `plan.jobs[0].policy_sha256`;
  - `worker_request.control_sha256.policy` and the `--policy-sha256` argv.

**No change to data or role scope:**
- The request SHA `37d0bbe4…` is byte-identical to v0b05's `request_sha256` in revision 268.
- Data, shard, map and role scope are therefore unchanged:
  - `db_files` are two `train_vegas_6` shards (1,688,551,424 + 2,495,995,904 = 4,184,547,328, which equals `shard_bytes`).
  - `map_bytes` is 523,767,808.
- Only the policy changed (`b4643ee6…` → `acdcb119…`), with `expires_at 2026-11-04T17:45:00+08:00`.

**Role and data gates:**
- `control_policy` has `roles: ["V0"]` and `db_identity_mode: approved_path_size_mtime_and_log_identity`.
- Its `control_sha256` values for contract, freeze and parents equal those in `batch_sources_v5.json`.
- Its `tool_sha256` set equals `extraction_request.code_sha256`.
- Remote worker (`37c3bef5`), supervisor (`2060496a`), receipt v6 (`03d37853`) and extractor (`32895ddf`) all equal `batch_sources_v5.remote_tools`.

**Resource gates (`worker_request.expected_limits` and argv):**
- `rchar_limit` 37,999,635,661; `read_bytes_limit` 6,855,798,784; `output_cap_bytes` 261,095,424.
- `prlimit --as=8589934592 --fsize=186646528`.
- These equal request §3.

**Hard gates:**
- Load1 24.0, MemAvailable 8,388,608 KiB, I/O some 10.0 and full 5.0, gate wait 1,800 s, parent timeout 1,080 s.
- These are identical across `plan.gates`, `worker_request.gates` and `control_upload.sh:hard_gate_passes`/`read_pressure`.

**No retry and no cleanup:**
- `receive_one` refuses any existing partial or final file and any symlink. It checks SHA before and after `mv -n`, and checks mode 400 and nlink 1.
- Request §6 forbids retry, cleanup and reconnect.

**Spot decodes of the `control_upload.sh` base64:**
- Each payload's prefix matches its file: `{"all_registered_shards_included":true,…`, `{"candidate_status":…`, and `{"attempt_id":"v0r02b-20…`.
- The policy payload contains `"expires_at":"2026-11-04T17:45:00+08:00"`.
- The worker payload contains `CUDA_VISIBLE_DEVICES=","OMP_NUM_THREADS=1"`.

### Q3. The `v0r02b` naming

- The stale `v0r02` preview pins revision 266, which v0r01 superseded.
- `control_upload.sh` requires `test ! -e "$TARGET"`. Driver v16 and validator v2 locate the sidecar by `attempt_id`, so reusing `v0r02` would have collided with the preserved preview's batch directory and identifiers.
- The distinct id isolates every path:
  - `SCALEOUT_BATCHES_20261031\v0r02b\…`
  - remote `requests/v0r02b` and `runs/v0r02b`
  - attempt `v0r02b-…`
- This is disclosed in request §1/preamble, `USER_APPROVAL_CONTEXT_V1.md` and `LOCAL_PREPARATION_REPORT_V1.md`.
- No `v0r02` artifact is referenced by any `v0r02b` file.

### Q4. Fail-closed behaviour, one parent/one attempt, and upload before extract

**Init draft (`V0R02B_RUNTIME_POLICY_INIT_DRAFT_V1.json`):**
- Pins:
  - `approved_retry_approval_sha256 45e0dd33…`
  - `approved_plan_sha256 3274a8ee…`
  - `approved_upload_manifest_sha256 97c12bb2…` (the manifest carries `script_sha256 b0e388ac…`)
  - `request_document_sha256 1d0e4e54…` (equal to the request doc)
  - `batch_id v0r02b`
- Gate v11 `validate_entry` requires the retry SHA, and `INIT_KEYS` adds `EXTRA_KEY`.

**Runner v7 (`batch_extract`):**
- Requires `approved_driver_sha256 == v16` and a well-formed retry pin.

**Driver v16:**
- `validate_plan` requires role V0, exactly one job, and a sidecar that exists and is not a symlink.
- `validate_policy` requires the policy entry's `approved_retry_approval_sha256` to equal the actual sidecar SHA.

**Ledger v2 (`transition`):**
- Permits `FAILED_PRESERVED → RUNNING` only with a new attempt ID and a sidecar that passes `validate_retry_approval`.
- Appends to history, which preserves v0b05.

**Request rules:**
- §5 orders control-upload first. Batch-extract runs only after close, engineering acceptance and local `record-result PASS`.
- Each runner command receives network permission at most once.
- §4 now requires fresh binding of the request SHA, sidecar SHA, attempt ID and a fresh cross-family PASS.

### Q5. Timing

| Item | Value | Check |
|---|---|---|
| Clock measured | `2026-11-03T11:14:41Z` (= 19:14:41+08:00) | Valid to about `2026-11-04T19:14:41+08:00` |
| Server clock offset | −243 s | Within the 300 s `clock_safety_margin_seconds` |
| Driver cutoff | 16:55+08:00 | Equals `validation_result.start_cutoff_utc` `08:55:00Z`; 5 min before the 17:00 deadline |
| Latest finish | 16:55 + 1,080 s = 17:13 | Before the 17:45 expiry |
| Next mainline | `2026-11-05T00:00+08:00` | Minus 2,880 s gives a stop at 23:12, after expiry; request §3 requires fresh confirmation |

- The ordering is deadline < expiry < clock validity < mainline stop.
- These values are identical across `v0r02b_spec.json`, the canonical spec, `plan.json`, `worker_request.json` and `control_policy.expires_at`.

### Q6. Local validation result

**Bindings checked by `v0r02b_validation_result.json`:**
- `status: STRICT_BUNDLE_VALIDATED_LOCAL_ONLY_NOT_AUTHORIZED`.
- `execution_authorized: false`, `server_connected: false`, `numeric_arrays_opened: false`.
- `latest_ledger_revision: 268`.
- `cuda_visible_devices_empty_exactly_once: true`. I confirmed from the plaintext `worker_request.extraction_argv` that `CUDA_VISIBLE_DEVICES=` appears exactly once.
- `retry_approval_sha256` and `approved_retry_approval_sha256` are both `45e0dd33…`.

**Path length:**
- `longest_local_evidence_path.length: 234`, against `max_local_evidence_path_length_exclusive: 240`.
- I counted the path segment by segment and got 234 (see N3).

**Pins in `v0r02b_validation_spec.json`:**
- They match the plan, upload list, manifest, script, canonical spec and batch sources by SHA.

**Validator v2 code:**
- It checks the sidecar's canonical form and its identity bindings.
- It runs `validate_ledger_chain` back to genesis.
- It requires the parent row to be `FAILED_PRESERVED`.

## Limits

- **Reviewer:** Anthropic, Claude Opus 5.5 (Claude family). This was a fresh, single-turn, read-only session, and it is cross-family relative to Codex.
- **No execution:** I ran no code. Supplied SHA-256 labels were accepted and cross-checked only for consistency between documents. Base64 payloads were spot-decoded, not fully decoded.
- **Unverified items:**
  - Revisions 0–267 of the ledger chain.
  - The prior v0b05 policy (`b4643ee6…`).
  - The rchar/read/output formula (`8c18be8a…`).
  - The v10 base-gate `INIT_KEYS`.
  - The runner's full set of local evidence filenames.
  - The 21,803-byte script size.
  - The `verbatim-sha256:05c5e8bc…` user-decision hash.
  - The preserved `v0r02` preview contents.
- **Not authorization:** this PASS is a review of the exact bundle and request only. It authorizes no policy initialization or mutation, no gate open, no server or VPN access, no control-upload, no batch-extract, no retry, no data/array/loader access, and no GPU use. Execution still requires the fresh user facts in request §4 and a separate final user approval that explicitly ratifies:
  - the request SHA `1d0e4e54…`;
  - the sidecar SHA `45e0dd33…`;
  - the attempt `v0r02b-2021.07.23.00.10.00_veh-47`;
  - this response's SHA.