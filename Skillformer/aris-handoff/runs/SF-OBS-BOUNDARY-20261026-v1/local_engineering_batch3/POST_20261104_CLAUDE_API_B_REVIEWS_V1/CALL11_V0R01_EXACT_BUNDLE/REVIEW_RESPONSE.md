VERDICT: PASS
SCOPE_COMPLETE: yes
BLOCKING_COUNT: 0

## Scope Read

This is a fresh, read-only review of the exact V0R01 retry bundle and request. It follows `CLAUDE_V0R01_EXACT_BUNDLE_REVIEW_REQUEST_V1.md` (`44599dc9…`). I read only the supplied text:

- **Request and approval documents (`POST_20261104_V0_RETRY_EXECUTION_PREP_V1/`):**
  - `V0R01_RETRY_EXECUTION_REQUEST_V1.md` (`69a85b92…`)
  - `V0R01_RUNTIME_POLICY_INIT_DRAFT_V1.json` (`77cbbd30…`)
  - `USER_APPROVAL_CONTEXT_V1.md`
  - `v0r01_retry_authorization.json`
  - `v0r01_spec.json`
  - `v0r01_canonical_batch_spec.json` (`92936f1c…`)
  - `v0r01_validation_spec.json`
  - `v0r01_validation_result.json` (`d6ef3e3c…`)
- **Bundle files (`SCALEOUT_BATCHES_20261031/v0r01/`):**
  - `control_upload.sh` (`36806401…`)
  - `control_upload_manifest.json` (`035d35dd…`)
  - `bundle/plan.json` (`61ddbf6b…`)
  - `bundle/upload_list.json` (`6946bfa5…`)
  - Per-parent `worker_request.json` (`f8f6dd47…`)
  - Per-parent `extraction_request.json` (`6ab0ad23…`)
  - Per-parent `control_policy.json` (`e69925a0…`)
- **Ledger files:**
  - Retry sidecar `ledgers/V0/retry_approvals/v0r01-2021.07.22.17.54.22_veh-17.json` (`9e1a437e…`)
  - `ledger_revision_000266.json` (`309e9c4c…`)
- **Supporting sources:**
  - `batch_sources_v5.json`
  - `clock_measurement.json`
- **Tools, read only to check bindings:**
  - gate v11, runner v7, driver v16, preparer v2, validator v2
  - `formal_extraction_ledger_v2.py`
- **Prior review:** the review205 response (`518e8e4c…`).

Prior review205 findings were not reopened.

## Blocking Findings

None.

## Non-Blocking Findings

**N1. The approval interpretation depends on the final approval step.**
- `USER_APPROVAL_CONTEXT_V1.md` treats "批准，VPN已经连接" as approval to *prepare* the bundles, not to open a gate.
- The sidecar and `v0r01_retry_authorization.json` nonetheless record `decision: AUTHORIZE_ONE_RETRY`. The ledger consumes this sidecar as the retry authority in `validate_retry_approval`.
- This is safe only because §5 requires a separate final user approval.
- §4 of the request does not list the sidecar SHA (`9e1a437e…`) or the `new_attempt_id` among the facts the user must freshly bind.
- Recommendation: the final approval should explicitly ratify the sidecar SHA, the attempt ID `v0r01-2021.07.22.17.54.22_veh-17`, and the request document SHA `69a85b92…`.

**N2. The sidecar timestamp is the bundle-creation time.**
- The sidecar `approved_at_utc` (`2026-11-04T14:03:47.6726448+08:00`) is identical to `created_at_utc` in the plan, spec and worker request.
- It is therefore the bundle-generation time, not the time of the user's reply.
- This is a provenance-labelling issue only.

**N3. Fields named `*_utc` carry `+08:00` offsets.**
- Examples: `true_start_deadline_utc`, `approved_at_utc`, `policy_expires_at`.
- The ISO offsets make the values unambiguous, but the names are misleading.

**N4. The policy init binds the validation result only indirectly.**
- `V0R01_RUNTIME_POLICY_INIT_DRAFT_V1.json` does not pin the validation result (`d6ef3e3c…`), the upload list or the control script.
- These are bound indirectly:
  - through `request_document_sha256` = `69a85b92…`, which lists them;
  - through `approved_upload_manifest_sha256`, whose manifest carries `script_sha256`.
- `approved_ledger_v2_sha256` = `e5ef502f…` is the ledger *tool* SHA (`formal_extraction_ledger_v2.py`), not revision 266. Revision 266 is bound through `plan.json.role_ledger`, and the plan is pinned via `approved_plan_sha256`.
- The v10 base `INIT_KEYS` set was not supplied, so I cannot confirm the draft has exactly the right keys. A mismatch would make init refuse, which fails closed.

**N5. Some provenance is not self-identified.**
- `v0r01_validation_result.json` does not record the validator's own SHA (validator v2 `1b03e82e…`).
- It cites a `builder_sha256` (`a7b1614f…`) that is not pinned in the request.

**N6. Gate commands and gate-time facts are not fully pinned.**
- Gate init/open/close/record-result commands are not given verbatim in §5. Only the two runner commands are given.
- The occupancy window ID and the five coexistence fields do not appear in any bound artifact. They are presumably supplied at gate open, which was not supplied for review.
- The midnight next-mainline time is baked into `worker_request.json` and the plan. If the user's reconfirmation differs, the bundle must be rebuilt, not merely re-approved. The stop rule "stale … unknown state stops" covers this implicitly.

## Evidence

### Q1. Parent, preserved failure, retry decision, ledger revision 266 and tools

**Parent and preserved failure (ledger revision 266):**
- The row for `2021.07.22.17.54.22_veh-17` has `state: FAILED_PRESERVED` and `active_attempt: null`.
- It has one history attempt, `v0b04-2021.07.22.17.54.22_veh-17`, whose `terminal_record.kind` is `failure_record` (SHA `efb8b734…`).
- The ledger has `revision: 266` and `updated_at_utc 2026-11-04T02:24:50Z`. This is before the bundle's creation at `06:03:47Z`.
- `validation_result.latest_ledger_revision` is 266.

**Revision 266 binding:**
- `plan.json.role_ledger` and `v0r01_canonical_batch_spec.json.role_ledger` both bind `ledger_revision_000266.json` with SHA `309e9c4c…`.

**One parent only:**
- `plan.jobs` has length 1 and covers this parent.
- `validation_result.parent_count` is 1, and `worker_checks[0].ledger_state` is `FAILED_PRESERVED`.

**Retry decision (sidecar):**
- `previous_attempt_id = v0b04-…_veh-17` matches the ledger's latest attempt.
- `new_attempt_id = v0r01-…_veh-17` matches `plan.jobs[0].attempt_id` and `worker_request.attempt_id`.
- `decision = AUTHORIZE_ONE_RETRY`.
- The sidecar's key set exactly equals `RETRY_KEYS` in `formal_extraction_ledger_v2.py` (11 keys) and is in sorted canonical order.

**Reviewed tools (SHAs match across request §2, init draft, validation result and pins):**

| Tool | SHA | Matches |
|---|---|---|
| gate v11 | `d22f1c5f` | init `approved_gate_sha256` |
| runner v7 | `d505de40` | init `approved_runner_sha256` |
| driver v16 | `4b948272` | init; `runner_v7.DRIVER_V16_SHA256`; `validation_result.driver_sha256` |
| preparer v2 | `00078da1` | `validation_result.preparer_sha256` |

- Driver and preparer are now the *final* reviewed bytes. This resolves review205's N2 concern (pre-final drafts) for this bundle.
- The review205 response SHA `518e8e4c…` cited in request §2 matches the supplied response.

### Q2. Sidecar bindings and gate preservation

**Request and policy bindings:**
- Sidecar `request_sha256 = 6ab0ad23…` matches `extraction_request.json`, `plan.jobs[0].request_sha256`, `worker_request.control_sha256.request` and `control_policy.request_sha256`.
- Sidecar `policy_sha256 = e69925a0…` matches `control_policy.json`, `plan.jobs[0].policy_sha256` and `worker_request.control_sha256.policy`.

**No change to data or role scope:**
- The retry request SHA `6ab0ad23…` is byte-identical to the failed v0b04 attempt's `request_sha256` in revision 266. The extraction data, role, shard and map scope are therefore unchanged.
- Only the policy changed (`118bb49d…` → `e69925a0…`), consistent with the new `expires_at` of `2026-11-04T17:45:00+08:00`.

**Role and data gates:**
- `control_policy.roles = ["V0"]`.
- It carries `db_identity_mode: approved_path_size_mtime_and_log_identity`.
- Its tool SHAs equal `extraction_request.code_sha256`.
- `freeze`, `parents` and `contract` match `batch_sources_v5.json`.

**Resource gates (`worker_request`):**
- `rchar_limit` 30,182,113,280; `read_bytes_limit` 5,642,174,464; `output_cap` 222,298,112.
- `prlimit --as=8589934592 --fsize=159383552`.
- These match request §3.

**Hard gates:**
- Load1 24.0, MemAvailable 8,388,608 KiB, I/O some 10 and full 5, gate wait 1,800 s, parent timeout 1,080 s. These are unchanged across `plan.gates`, `worker_request.gates` and the `control_upload.sh` function `hard_gate_passes`.

**CPU only:**
- `CUDA_VISIBLE_DEVICES=` appears exactly once in the `extraction_argv` of `worker_request`.
- My spot decode of the embedded base64 in `control_upload.sh` shows `CUDA_VISIBLE_DEVICES=","OMP_NUM_THREADS=1"` and `"clock_safety_margin_seconds":300`. This is consistent with the plaintext.

**Remote tools:**
- Worker `37c3bef5`, supervisor `2060496a`, receipt tool `03d37853` and extractor `32895ddf` match `batch_sources_v5.remote_tools`.

### Q3. Fail-closed behaviour, one parent/one attempt, and control-upload before extraction

**Upload script (`control_upload.sh`):**
- Uses `set -eu`.
- `read_pressure` times out at 1,800 s and returns 1.
- Requires `test ! -e "$TARGET"`, so the new `requests/v0r01` directory cannot pre-exist.
- `receive_one` refuses any existing partial or final file and any symlink. It checks SHA before and after `mv -n`, and checks mode 400 and nlink 1.
- The three files equal those in `upload_list.json` and `control_upload_manifest.json`.

**Driver v16 (`validate_plan`):**
- Requires role V0 and exactly one job.
- Requires the sidecar to exist and not be a symlink.
- `validate_policy` requires the policy entry `approved_retry_approval_sha256` to equal the actual sidecar SHA.

**Runner v7 (`batch_extract`):**
- Requires `approved_driver_sha256 == v16` and a well-formed retry pin.

**Ledger v2 (`transition`):**
- Permits `FAILED_PRESERVED → RUNNING` only with a new attempt ID and a valid sidecar.
- Appends to history rather than replacing the failed attempt, which preserves it.

**Request rules:**
- §5 runs control-upload first. Batch-extract runs only after close, engineering acceptance and local `record-result PASS`. Each runner command receives network permission once.
- §6 forbids retry, cleanup, reconnect or threshold relaxation, and any failure preserves the hold.

### Q4. Timing

| Item | Value | Check |
|---|---|---|
| Clock measured | `2026-11-03T11:14:41Z` (= 19:14:41+08:00) | Valid until about `2026-11-04T19:14:41+08:00` |
| Server clock offset | −243 s | Within the 300 s safety margin |
| Driver cutoff | 16:55+08:00 | Equals `validation_result.start_cutoff_utc` `08:55:00Z`; 5 min before the 17:00 start deadline |
| Latest finish | 16:55 + 1,080 s parent timeout = 17:13 | Before the 17:45 policy/control expiry |
| Extraction start | Cannot start after 17:00 | Holds even if gate waiting is consumed |
| Next mainline | `2026-11-05T00:00+08:00` | With `stop_before_mainline_seconds` 2,880, stop is 23:12, well after expiry |

- The ordering is internally consistent: deadline < expiry < clock validity < mainline stop.
- The same values appear in `v0r01_spec.json`, the canonical spec, `plan.json`, `worker_request.json` and `control_policy.expires_at`.

### Q5. Exclusion of v0r02

- Every v0r01 artifact binds only `2021.07.22.17.54.22_veh-17` and `batch_id v0r01`. The init draft is `batch_id v0r01`.
- The second `FAILED_PRESERVED` parent, `2021.07.23.00.10.00_veh-47` (v0b05), appears nowhere in the bundle.
- A successful v0r01 run would advance the ledger past 266. A v0r02 preview bound to 266 would then be stale.
- Request §1 correctly requires v0r02 to be rebuilt from the new authoritative ledger and separately reviewed and approved.

## Limits

- **Reviewer:** Anthropic, Claude Opus 5.5 (Claude family). This was a fresh, single-turn, read-only session and is cross-family relative to Codex.
- **No execution:** I ran no code. Supplied SHA-256 labels were accepted and cross-checked only for consistency between documents.
- **Unverified items:**
  - The full byte equality of the base64 payloads (spot-decoded only).
  - The `verbatim-sha256:05c5e8bc…` user-decision hash.
  - The size of the prior rchar overrun (the failure record `efb8b734…` was not supplied).
  - The rchar ×1.1 formula (`8c18be8a…`).
  - The v10 base-gate `INIT_KEYS` and the coexistence and occupancy semantics.
  - The v0r02 preview contents.
- **Not authorization:** this PASS is a review of the exact bundle and request only. It authorizes no policy initialization or mutation, no gate open, no server or VPN access, no control-upload, no batch-extract, no retry, no data read, and no GPU use. Execution still requires the fresh user facts in §4 and a separate final user approval, which per N1 should explicitly ratify the sidecar SHA.