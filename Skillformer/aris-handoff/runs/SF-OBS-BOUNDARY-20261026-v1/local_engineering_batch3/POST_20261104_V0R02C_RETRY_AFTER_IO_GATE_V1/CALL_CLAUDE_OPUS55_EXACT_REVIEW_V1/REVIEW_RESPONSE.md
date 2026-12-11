VERDICT: BLOCK
SCOPE_COMPLETE: no
BLOCKING_COUNT: 1

## Scope Read

This is a fresh, read-only review of the exact `v0r02c` bundle under `CLAUDE_V0R02C_EXACT_BUNDLE_REVIEW_REQUEST_V1.md` (`7b9192a7…`). I read only the supplied text.

**Prior reviews**
- review205 response (`518e8e4c…`)
- review213 response `011-v0r02b-exact-bundle-review.response.md` (`6815501d…`)

**Request and preparation files (`POST_20261104_V0R02C_RETRY_AFTER_IO_GATE_V1/`)**
- `USER_DECISION_CONTEXT_V1.md`
- `LOCAL_PREPARATION_REPORT_V1.md`
- `V0R02C_RETRY_EXECUTION_REQUEST_V1.md` (`cca40429…`)
- `V0R02C_RUNTIME_POLICY_INIT_DRAFT_V1.json`
- `v0r02c_retry_authorization.json`
- `v0r02c_spec.json`
- `v0r02c_canonical_batch_spec.json` (`dfad6fd6…`)
- `v0r02c_validation_spec.json`
- `v0r02c_validation_result.json` (`248404c1…`)

**V0R02B failure evidence**
- `CONTROL_UPLOAD_FAILURE_REPORT_V1.md`
- `CONTROL_UPLOAD_ATTEMPT1/SUMMARY.json` (`d8450c2c…`)
- `CONTROL_UPLOAD_ATTEMPT1/001_control_upload.outcome.json` (`aca58b51…`)
- **Not supplied:** `001_control_upload.stdout.bin` and `001_control_upload.stderr.bin` (see B1).

**Bundle files (`SCALEOUT_BATCHES_20261031/v0r02c/`)**
- `control_upload.sh` (`9ef1b413…`)
- `control_upload_manifest.json` (`f05314cf…`)
- `bundle/plan.json` (`d9672788…`)
- `bundle/upload_list.json` (`9fb20f61…`)
- Per-parent `worker_request.json` (`372bde24…`), `extraction_request.json` (`37d0bbe4…`) and `control_policy.json` (`f8d6ed10…`)

**Ledger and supporting evidence**
- Retry sidecar `ledgers/V0/retry_approvals/v0r02c-2021.07.23.00.10.00_veh-47.json` (`151c0122…`)
- `ledger_revision_000268.json` (`431b0baa…`)
- v0b05 `failure_record.json` (`850c70dd…`)
- `clock_measurement.json` (`31cc7acf…`)
- `batch_sources_v5.json` (`716fcbc7…`)

**Tools (read only to check bindings)**
- gate v11, runner v7, driver v16, preparer v2, validator v2, ledger v2

Prior review205 and review213 tool findings were not reopened.

## Blocking Findings

**B1. Two of the requested v0r02b failure files were not supplied, so Q1 cannot be fully verified.**

- Request item 10 lists the V0R02B "failure report, SUMMARY, stdout, stderr and outcome". Only the report, `SUMMARY.json` and `outcome.json` were supplied.
- Two claims rest on the missing bytes. The first is the claim that "all 60 I/O PSI samples exceeded the unchanged 10/5 gates", with observed ranges of some 48.03–55.38 and full 45.87–52.94. These values exist only in stdout.
- The second is the claim that the script "did not enter its first-write/upload phase". A first write would emit `CONTROL_UPLOAD_PREPARED` on stdout. Its absence cannot be checked.
- Circumstantial evidence is consistent with the report:
  - `stderr_bytes: 50` equals the length of `PREFLIGHT_TIMEOUT samples=60 elapsed_seconds=1800\n`.
  - `returncode: 1` and the 1,801 s elapsed time fit `read_pressure` returning 1 under `set -eu` before `mkdir`.
  - `stdout_bytes: 8412` is plausible for 60 sample lines.
- This is still inference about a different script (the v0r02b `control_upload.sh` was not supplied), not primary evidence.
- No `v0r02c` artifact pins any v0r02b evidence digest. Request §6 makes "preservation of … the v0r02b preflight failure evidence" an acceptance condition, but nothing binds which bytes must be preserved. The only digests are inside the unpinned failure report.
- **Required fix:**
  - Resupply `001_control_upload.stdout.bin` (`a84fa94c…`) and `001_control_upload.stderr.bin` (`ed4bce0f…`) in a rereview.
  - Recommended but not required: bind the v0r02b failure-report/SUMMARY/stdout/stderr/outcome SHAs in a future request revision.
- No other blocker was found. All other questions pass on the supplied text.

## Non-Blocking Findings

**N1. Fields named `_utc` carry `+08:00` values.**
- Affected fields: `created_at_utc`, `approved_at_utc`, `true_start_deadline_utc` and `true_next_mainline_action_utc`.
- The validator normalises correctly (`start_cutoff_utc 2026-11-04T10:25:00+00:00` equals 18:25+08:00). This is a labelling issue only.
- review213 N1 is resolved for this bundle. `17:10:40+08:00` (09:10Z) is after rev268 `updated_at_utc 06:32:28Z` and after the v0r02b failure finished at `07:54:29Z`.

**N2. The v0r02b occupancy hold is not explicitly dispositioned.**
- The failure report says `v0-retry-v0r02b-hold` "remains in force pending a new user decision".
- `USER_DECISION_CONTEXT_V1.md` does not say whether that hold is released or superseded.
- Request §4 requires a new occupancy window id and hold guarantee, which fails closed. However, the old hold's disposition should be stated at final approval.
- As in review213 N4, occupancy and coexistence facts remain unbound in any artifact.

**N3. The practical timing window is very tight.**
- Control-upload can consume up to 1,800 s of gate wait. Batch-extract then has its own gate wait of up to 1,800 s, and needs two consecutive start samples at I/O ≤2/1.
- All of this must finish before the 18:25 cutoff.
- Given the observed I/O PSI of about 50, a fail-closed outcome is likely. The request states this, and no threshold is relaxed.

**N4. Clock validity margin is small.**
- Expiry at 19:05 is about 9.7 minutes before the approximately 19:14:41 clock-validity horizon.
- That horizon is an assumed 24 h validity, which is not encoded in the supplied tool text.

**N5. `builder_sha256 a7b1614f…` in `v0r02c_validation_result.json` is unexplained.**
- It is not pinned or identified in any other supplied artifact.

**N6. Some values could not be verified from the supplied text:**
- `user_decision_reference verbatim-sha256:205648ac…`
- the 21,803-byte script size
- the retention of the v0r02b sidecar (`45e0dd33…`)

## Evidence

### Q1. Failure preservation (v0b05 verified; v0r02b only partly verified, see B1)

**v0b05 failure in revision 268:**
- Parent `2021.07.23.00.10.00_veh-47` has `state: FAILED_PRESERVED` and `active_attempt: null`.
- Its single history entry is `v0b05-…`, with `terminal_record.kind failure_record` and SHA `850c70dd…`.
- That SHA equals the supplied failure record. Its `attempt_id`, `parent_log`, `role` and `schema` all match.

**Revision 268 is unchanged:**
- `updated_at_utc 06:32:28Z` and `previous_ledger_sha256 128d6fbc…`.
- No v0r02b entry appears, which is consistent with no transition having occurred.
- `plan.role_ledger`, the canonical spec and `validation_result.latest_ledger_revision` all pin revision 268 / `431b0baa…`.

**v0r02b failure (from the report, SUMMARY and outcome):**
- `SUMMARY.json` (`d8450c2c`) and `outcome.json` (`aca58b51`) match the hashes listed in the failure report.
- Status is `CONTROL_UPLOAD_FAILED_PARTIAL_PRESERVED_NO_RETRY`, with `retry_performed false`, `automatic_cleanup_performed false` and `transport_error null`.
- The interval `07:24:28Z`–`07:54:29Z` matches the report's 15:24–15:54+08:00.

**Isolation from v0r02b:**
- The sidecar's `previous_attempt_id` is `v0b05-…`, the latest ledger attempt, as `ledger_v2.validate_retry_approval` requires. Nothing references v0r02b ids or paths.

### Q2. Sidecar bindings

- The sidecar's 11 keys equal `RETRY_KEYS` in `formal_extraction_ledger_v2.py`, in sorted canonical order.
- `schema` is `skillformer_parent_retry_approval_v1` and `decision` is `AUTHORIZE_ONE_RETRY`.
- `new_attempt_id v0r02c-2021.07.23.00.10.00_veh-47` matches `plan.jobs[0].attempt_id` and `worker_request.attempt_id`.
- `request_sha256 37d0bbe4…` matches:
  - `extraction_request.json`;
  - `plan.jobs[0]`;
  - `worker_request.control_sha256.request` and the `--request-sha256` argv;
  - `control_policy.request_sha256`;
  - v0b05's ledger `request_sha256`.
- Because the request is identical to v0b05's, data, shards, map and role scope are unchanged.
- `policy_sha256 f8d6ed10…` matches:
  - `control_policy.json`;
  - `plan.jobs[0]`;
  - `worker_request.control_sha256.policy` and the `--policy-sha256` argv;
  - the manifest and upload list.
- The policy `expires_at` is `2026-11-04T19:05:00+08:00`, confirmed both in plaintext and in the decoded base64.
- `approved_at_utc 17:10:40+08:00` matches `v0r02c_retry_authorization.json`. The authorization records the new verbatim decision, and the reference hash differs from v0r02b's `05c5e8bc…`, consistent with new text.
- `USER_DECISION_CONTEXT_V1.md` states the decision authorizes only the rebuild and this review.

### Q3. Bindings and fail-closed behaviour

**Init draft:**

| Field | Value | Matches |
|---|---|---|
| `approved_plan_sha256` | `d9672788` | plan |
| `approved_retry_approval_sha256` | `151c0122` | sidecar |
| `approved_upload_manifest_sha256` | `f05314cf` | manifest |
| `request_document_sha256` | `cca40429` | request document |
| gate | `d22f1c5f` | supplied tool |
| runner | `d505de40` | supplied tool |
| driver | `4b948272` | supplied tool |
| ledger tool | `e5ef502f` | supplied tool |

- `batch_id` is `v0r02c` and `role` is `V0`.

**Manifest and upload list:**
- `script_sha256 9ef1b413` matches `control_upload.sh`.
- The three file SHAs match the upload list and `receive_one` arguments, and the plan pin is `d9672788`.

**Plan:**
- `jobs` has length 1, with `role: V0`.

**Tool gates:**
- Gate v11 `validate_entry` requires `EXTRA_KEY`.
- Runner v7 `batch_extract` requires the driver to be v16 and the retry pin to be well-formed.
- Driver v16:
  - `validate_plan` requires a single V0 job and a non-symlink sidecar;
  - `validate_policy` requires the policy entry's pin to equal the actual sidecar SHA.
- Validator v2 derives the sidecar path `role_ledger.parent/retry_approvals/<attempt_id>.json`, which equals the supplied sidecar path.

**Control script:**
- It requires `test ! -e "$TARGET"` for `requests/v0r02c`.
- `receive_one` refuses existing or symlinked files, checks SHA before and after `mv -n`, and checks mode 400 and nlink 1.

**Request rules:**
- §5 requires control-upload first. Batch-extract runs only after close, engineering acceptance and `record-result PASS`.
- §6 forbids retry and cleanup.

### Q4. Timing

| Item | Value | Check |
|---|---|---|
| Driver cutoff | 18:25+08:00 | Equals `start_cutoff_utc 10:25Z`; before the 18:30 deadline |
| Latest finish | 18:25 + 1,080 s = 18:43 | Before the 19:05 expiry |
| Clock measured | `2026-11-03T11:14:41Z` | Valid to about 19:14:41+08:00 on 11-04; after expiry |
| Server clock offset | −243 s | Within the 300 s safety margin |
| Mainline stop | 00:00 − 2,880 s = 23:12 | After expiry |

- These values are identical across the spec, canonical spec, plan, worker request, policy and request §3.

### Q5. Disclosure without relaxation

- The disclosure appears in all three documents:
  - `USER_DECISION_CONTEXT_V1.md`;
  - `LOCAL_PREPARATION_REPORT_V1.md` ("Disclosed risk");
  - request §1 ("not permission to relax a threshold") and §4 (an acknowledgement is required).
- `control_upload.sh:hard_gate_passes` checks `l <= 24.0 && m >= 8388608 && s <= 10.0 && f <= 5.0` with a 1,800 s wait.
- `plan.gates` and `worker_request.gates` are unchanged from review213:
  - hard limits 24 / 8,388,608 / 10 / 5;
  - start I/O 2.0 / 1.0, with 2 consecutive samples;
  - parent timeout 1,080 s.
- The scientific request is byte-identical to v0b05's (`37d0bbe4`).

### Q6. Strict validation

- `status` is `STRICT_BUNDLE_VALIDATED_LOCAL_ONLY_NOT_AUTHORIZED`.
- `execution_authorized`, `server_connected` and `numeric_arrays_opened` are all false.
- `latest_ledger_revision` is 268, and the validator code runs `validate_ledger_chain` and requires `FAILED_PRESERVED`.
- I counted the longest path segment by segment and got 234, against the `<240` limit.
- `CUDA_VISIBLE_DEVICES=` appears exactly once in the plaintext `worker_request.extraction_argv` and in the decoded base64.
- `retry_approval_sha256` and `approved_retry_approval_sha256` are both `151c0122`.
- The validation spec pins match the plan, manifest, script, upload list, canonical spec and batch sources.

## Limits

- **Reviewer:** Anthropic, Claude Opus 5.5 (Claude family). This was a fresh, single-turn, read-only session, and it is cross-family relative to Codex.
- **No execution:** I ran no code. Supplied SHA labels were accepted and cross-checked only for consistency between documents. Base64 payloads were spot-decoded, not fully decoded.
- **Unverified items:**
  - ledger revisions 0–267;
  - the gate v10, runner v5 and driver v15 internals;
  - the v0r02b `control_upload.sh`;
  - the v0r02b stdout and stderr (B1);
  - the verbatim-decision hash and the script byte size.
- **Not authorization:** this verdict authorizes no policy initialization or mutation, no gate open, no VPN or server action, no control-upload, no batch-extract, no retry, no data/array/loader access, no GPU use and no hold release.
- **Path to PASS:** a rereview that supplies the two missing v0r02b files could close B1. It must finish in time for any final approval to precede the 18:25 cutoff, or the bundle is not used.