VERDICT: BLOCK
SCOPE_COMPLETE: yes
BLOCKING_COUNT: 1

## Scope Read

This is a fresh, single-turn, read-only review under `POST_20261105_V0R02G_RESTART_PREP_V1/CLAUDE_V0R02G_EXACT_BUNDLE_REVIEW_REQUEST_V1.md` (`42b5236d…`). The scientific and data scope and the retry tool chain are taken as closed by the V0R02F PASS (`8c81713f…`). I do not reopen its findings unless a changed binding makes them relevant.

I read every supplied document in full:

- **Prior PASS:** `…/V0R02F_MORNING_RETRY_PREP_V1/CALL_CLAUDE_OPUS55_EXACT_REVIEW_V1/REVIEW_RESPONSE.md` (`8c81713f`).
- **V0R02F failure evidence:** `V0R02F_EXECUTION_20261105/CONTROL_UPLOAD_FAILURE_REPORT_V1.md` (`b6fd951a`) and `EXECUTION_STATUS_REPORT_V1.md` (`dc4b9768`).
- **Clock evidence:** `CLOCK_GENERIC_V1/scaleout_clock_remeasure_v0r02g/CLOCK_EXECUTION_20261105/CLOCK_ACCEPTANCE_REPORT_V1.md` (`21f6d583`) and `CLOCK_MEASURE_ATTEMPT1/clock_measurement.json` (`6318b746`).
- **Bundle under `SCALEOUT_BATCHES_20261031/v0r02g/`:**
  - `control_upload.sh` (`08c7e2cd`);
  - `control_upload_manifest.json` (`1e53bd75`);
  - `bundle/plan.json` (`564319a7`);
  - `bundle/upload_list.json` (`a87a8326`);
  - `bundle/…veh-47/worker_request.json` (`d31488e4`), `extraction_request.json` (`37d0bbe4`) and `control_policy.json` (`7f999210`).
- **Sidecar:** `ledgers/V0/retry_approvals/v0r02g-…veh-47.json` (`c8187c14`).
- **Prep documents under `POST_20261105_V0R02G_RESTART_PREP_V1/`:**
  - `V0R02G_RETRY_EXECUTION_REQUEST_V1.md` (`8712af99`);
  - `V0R02G_RUNTIME_POLICY_INIT_DRAFT_V1.json` (`965c04a0`);
  - `v0r02g_retry_authorization.json` (`eb0867ec`);
  - `v0r02g_canonical_batch_spec.json` (`cc6a3132`);
  - `v0r02g_validation_spec.json` (`d6af69eb`);
  - `v0r02g_validation_result.json` (`8056fc2c`);
  - `v0r02g_spec.json` (`7721d4f9`).

All 20 SHAs pinned in the review request match the supplied document labels: the prior PASS, 2 failure reports, 2 clock artifacts and 15 package artifacts.

## Blocking Findings

**B1. The start deadline coincides exactly with the stop-before-mainline boundary, so the worst-case run no longer fits.** (Required check 3.)

The values involved:
- `plan.json` and `worker_request.json` → `true_next_mainline_action_utc` = `2026-11-05T20:53:00+08:00`.
- `gates.stop_before_mainline_seconds` = `2880` (48 min).
- `gates.parent_timeout_seconds` = `1080` (18 min).
- `true_start_deadline_utc` = `2026-11-05T20:05:00+08:00`.

The arithmetic:
- 20:53 − 2880 s = **20:05**, which is exactly the start deadline.
- An extraction starting at the deadline has a worst-case end of 20:05 + 1080 s = **20:23**.
- That end time falls inside the 48-minute stop-before-mainline window. The latest start that fits is 19:47.

Comparison with V0R02F:
- In V0R02F the spacing was 12:05 → 14:00 (115 min).
- The prior PASS (Check 3, "Worst-case run fits the window") explicitly relied on the end time being before mainline − 2880 (12:23 < 13:12).
- That property is false for this bundle at any start after about 19:47. That includes the whole cutoff band 19:47–20:00 that the request presents as usable.

Possible consequences, depending on how worker v14 (`37c3bef5`, not supplied) applies `stop_before_mainline_seconds`:
- **(a) Completion bound:** a late start would be refused or force-stopped mid-extraction. A forced stop could create another failed or partial attempt.
- **(b) Start-only gate:** the run may continue to about 20:23, i.e. 30 minutes before mainline, inside the margin the gate is named to protect.

Other observations:
- `mainline_time_clock_basis:"local"` combined with server offset −159 s makes an exact-equality boundary fragile.
- Request §3 discloses neither this relationship nor the effective start limit.
- I therefore cannot confirm the internal timing consistency that check 3 requires.

Required resolution, without relaxing any gate:
- State the actual worker semantics from the pinned source, and either restore a margin of at least `parent_timeout` between the deadline/cutoff and mainline − 2880, or disclose and bind an earlier effective cutoff.
- Any change to the user-chosen 20:00 cutoff needs the user's confirmation.
- Then rebuild and re-review.

## Non-Blocking Findings

**N1. The V0R02F unknown-partial state is under-disclosed.**
- The failure report states the attempt is "preserved as failed/unknown-partial" and that it "cannot support a claim that no server-side partial state exists".
- Request §1 says only that the connection closed "before a complete evidence stream was obtained".
- The request should state the unknown-partial status explicitly.
- V0R02G writes only to a fresh `requests/v0r02g` path, guarded by `test ! -e "$TARGET"`, so no collision with any `requests/v0r02f` residue is possible.

**N2. The hold identity is ambiguous (prior N2, now with two holds).**
- The failure and status reports say `v0r02f-hold` remains active.
- Request §4 names only `v0r02g-clock-hold`.
- The final approval should state the disposition of both holds explicitly.

**N3. `created_at_utc` / `approved_at_utc` predates the clock evidence these artifacts bind.**
- `2026-11-05T11:40:48.6985678+08:00` appears in the plan, worker request, specs, validation result, sidecar and authorization.
- The clock was measured at 19:03:51+08:00.
- The plan and validation result bind `6318b746`, so they must have been built after 19:03.
- The field therefore records the authorization time, not the build time. Provenance timing is misleading but logically consistent.

**N4. The timeline is very tight.**
- The clock was measured at 19:03.
- Before 19:47 (or the 20:00 cutoff) the following must all fit:
  - this review;
  - final approval;
  - up to 1,800 s of control-upload gate wait;
  - the batch-extract gate;
  - two consecutive quiet samples.
- I/O PSI caused the V0R02E timeout. This is disclosed risk only.

**N5. The sidecar decision runs ahead of the user's words (prior N1).**
- The verbatim text "先做一个新的重启包，cutoff设置为今天20：00" asks only to build a package with a 20:00 cutoff.
- The sidecar records `AUTHORIZE_ONE_RETRY`.
- Request §1 and §4 correctly require a separate final approval.

**N6. Traceability gaps (carried from earlier reviews).**
- The validation result records no validator SHA.
- A new `builder_sha256 a7b1614f` appears that is not in the request's pinned-tool list.
- These values are unverifiable from the supplied text:
  - `approved_ledger_v2_sha256 e5ef502f`;
  - `rchar_formula_sha256`;
  - `batch_sources_v5 716fcbc7`;
  - the revision-268 contents;
  - `user_decision_reference 7765a41e`.

**N7. Clock report end-time arithmetic.**
- "本机动作结束近似时刻 19:03:52.083877" (approximate local finish) implies an elapsed time of 0.906 s, against a round trip of 0.891 s.
- The report says this is computed from elapsed time. It is immaterial.

**N8. The `_utc`-named fields carry `+08:00` values.** This is labelling only.

## Evidence

**Check 1 — Bindings**

*Init draft (`965c04a0`)*
- plan `564319a7`, manifest `1e53bd75`, sidecar `c8187c14` and request `8712af99` ✓.
- driver `4b948272`, gate `d22f1c5f` and runner `d505de40` equal request §2 ✓.

*Manifest (`1e53bd75`)*
- `script_sha256` `08c7e2cd` ✓ and `plan.sha256` `564319a7` ✓.
- The three `files[]` (`37d0bbe4`, `7f999210`, `d31488e4`) equal the three `receive_one` calls in `control_upload.sh` ✓.

*Upload list (`a87a8326`)*
- Same three remote paths and SHAs; local paths are under `v0r02g\bundle\` ✓.

*Plan (`564319a7`)*
- `clock_offset_measurement` is `6318b746`, at the `scaleout_clock_remeasure_v0r02g` path ✓.
- `server_clock_offset_seconds` is −159 ✓.
- One job, `v0r02g-…veh-47`, with policy `7f999210`, request `37d0bbe4` and worker `d31488e4` ✓.
- Ledger is revision 268, `431b0baa` ✓.
- `remote_worker` `37c3bef5` equals validation `worker_sha256` ✓.

*Worker request (`d31488e4`)*
- `control_sha256.policy` `7f999210`, which is identical in argv `--policy-sha256` and in `extraction_controls.policy` ✓.
- request, freeze, parents and contract SHAs are unchanged ✓.
- All paths use `v0r02g` ✓.

*Script base64, spot-decoded by hand*
- Worker payload decodes to:
  - `{"attempt_id":"v0r02g-20…`;
  - `"policy":"7f999210d…`;
  - `"server_clock_offset_seconds":-159`;
  - `"true_start_deadline_utc":"2026-11-05T20:05:00+08:00"`.
- Policy payload contains `"expires_at":"2026-11-05T20:50:00+08:00"` ✓.

*Policy (`7f999210`)*
- `request_sha256` `37d0bbe4`, `roles:["V0"]`.
- `candidate_status PROPOSED_CONTROL_ONLY_NOT_CURRENT_EXECUTION_AUTHORIZATION` ✓.

*Sidecar (`c8187c14`)*
- Attempt `v0r02g-…`, previous attempt `v0b05-…`, policy and request SHAs match ✓.

*Validation spec and result*
- The validation spec binds batch spec `cc6a3132`, script, manifest, upload list and plan ✓.
- The validation result binds plan, both retry-approval fields `c8187c14`, driver, preparer, and worker check `request_sha256 d31488e4` ✓.

*Clock record*
- `server_output 1793876473.42` equals 2026-11-05T11:01:13Z (recomputed from the 2026-01-01 epoch 1767225600 + 308 days + 39673 s) ✓.
- `measured_at` equals `local_before` + RTT/2 ✓.
- The offset of about −158.2 s, rounded to −159, is consistent ✓.
- Formula: −159 − 1 − 30 = −190 ≥ −300 ✓.

**Check 2 — Scope and preservation**
- One parent, `2021.07.23.00.10.00_veh-47`, in the plan, both specs, the extraction request `parent_logs` and `db_files[]`, and validation `parent_count:1`. Role V0 throughout ✓.
- Validation records `ledger_state FAILED_PRESERVED` and `latest_ledger_revision 268` ✓.
- Request §1 preserves `v0b05`, `v0r02b`, `v0r02d`, `v0r02e` and `v0r02f` ✓.
- The script uses `test ! -e/-L "$TARGET"`, partial and final absence checks, and `mv -n` ✓.
- The two V0R02F reports agree: rc 255, `stream_complete=false`, the stderr text, empty stdout (status report stdout SHA `e3b0c442…` is the empty-string SHA), and batch-extract `NOT_STARTED` ✓.
- Close-audit policy `d4f976a9` → final policy after record-result `5090a10b` is a consistent sequence ✓.

**Check 3 — Timing**
- Deadline 20:05 appears in plan, worker (JSON and base64), both specs and request ✓.
- Cutoff: validation `start_cutoff_utc 2026-11-05T12:00:00+00:00` = 20:00+08:00 = 20:05 − 300 s ✓. This honours the user's 20:00.
- Expiry 20:50 appears in policy, both specs and request ✓.
- Mainline 20:53 ✓ and offset −159 ✓.
- Request §3 and §4 require a fresh quiet-window confirmation through 20:53 ✓.
- **Not confirmed:** worst-case fit against `stop_before_mainline_seconds` (see B1).

**Check 4 — Thresholds and fail-closed behaviour**
- `hard_gate_passes()` evaluates `l <= 24.0 && m >= 8388608 && s <= 10.0 && f <= 5.0`, unchanged ✓.
- The plan and worker `gates` are unchanged: start 2.0/1.0, 2 consecutive samples, 30 s interval, wait 1800, timeout 1080, cooldown 60 ✓.
- `read_pressure` returns 1 at `-ge 1800`. Under `set -eu` this aborts before `test -d "$ROOT"`, `mkdir` or any `receive_one`. It reads only `/proc` ✓.

**Check 5 — CUDA token and access limits**
- `"CUDA_VISIBLE_DEVICES="` appears exactly once, in the `env -i` segment of `extraction_argv` ✓.
- Validation records `cuda_visible_devices_empty_exactly_once:true` ✓.
- Only role V0 is present, with no B or mini role and no other parent ✓.
- `numeric_arrays_opened:false`; request §3 says "CPU only; no GPU process"; request §6 keeps arrays unopened and the loader unused ✓.

**Check 6 — Path length and script size**
- Longest local evidence path is 234 < 240 ✓.
- Script is 21,803 B < 1 MiB ✓.
- That size equals V0R02F's, which is plausible: every changed value is length-preserving (`f`→`g`, −244→−159, same-width timestamps, 64-hex policy hash).

**Check 7 — Local only, no authorization**
- Request status is `NOT_APPROVED_FOR_SERVER_EXECUTION`.
- Validation records `execution_authorized:false` and `server_connected:false`.
- The init draft has no authorization field.
- Request §4 requires the full final-approval fact binding; §6 forbids retry, cleanup and automatic hold release ✓.

**Check 8 — New inconsistencies**
- B1 is the only blocking item. All other changed bindings propagate consistently.

## Limits

- **Reviewer:** Anthropic, Claude Opus 5.5 (Claude family). Fresh, single-turn, read-only session, cross-family relative to Codex.
- **No execution:** no code was run and no hashes were computed. SHA labels were taken as given and checked only for consistency between documents.
- **Partial decoding:** the base64 payloads were spot-decoded by hand, not fully decoded.
- **Not supplied:** worker v14 source (needed to settle the `stop_before_mainline_seconds` semantics in B1), driver, gate and validator sources, and the ledger revision-268 file.
- **Not authorization:** this verdict authorizes no policy init, gate open, VPN or server access, upload, extraction, retry, cleanup, data/array/loader access, GPU use or hold release.