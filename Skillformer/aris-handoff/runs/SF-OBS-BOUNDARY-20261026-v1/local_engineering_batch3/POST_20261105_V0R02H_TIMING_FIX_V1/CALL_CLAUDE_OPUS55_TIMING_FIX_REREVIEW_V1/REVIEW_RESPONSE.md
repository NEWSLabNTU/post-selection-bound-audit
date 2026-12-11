VERDICT: BLOCK
SCOPE_COMPLETE: yes
BLOCKING_COUNT: 1

## Scope Read

This is a fresh, single-turn, read-only review under `POST_20261105_V0R02H_TIMING_FIX_V1/CLAUDE_V0R02H_TIMING_FIX_REREVIEW_REQUEST_V1.md` (`d23ff51c…`). Prior non-blocking findings N1–N8 are treated as disclosed (request check 6). Science, data and tool-chain scope are not reopened.

I read every supplied document in full:

- **Prior BLOCK:** `…/POST_20261105_V0R02G_RESTART_PREP_V1/CALL_CLAUDE_OPUS55_EXACT_REVIEW_V1/REVIEW_RESPONSE.md` (`c496827f`).
- **User decision:** `POST_20261105_V0R02H_TIMING_FIX_V1/USER_TIMING_DECISION_V1.md` (`e1b8d64a`).
- **Bundle under `SCALEOUT_BATCHES_20261031/v0r02h/`:**
  - `control_upload.sh` (`0d6dcada`);
  - `control_upload_manifest.json` (`9ef164f4`);
  - `bundle/plan.json` (`665f26a9`);
  - `bundle/upload_list.json` (`bc84f8f9`);
  - `bundle/…veh-47/worker_request.json` (`0c0b1023`), `extraction_request.json` (`37d0bbe4`) and `control_policy.json` (`7f999210`).
- **Sidecar:** `ledgers/V0/retry_approvals/v0r02h-…veh-47.json` (`6d8df675`).
- **Prep documents under `POST_20261105_V0R02H_TIMING_FIX_V1/`:**
  - `V0R02H_RETRY_EXECUTION_REQUEST_V1.md` (`efe406a1`);
  - `V0R02H_RUNTIME_POLICY_INIT_DRAFT_V1.json` (`4632fcc1`);
  - `v0r02h_retry_authorization.json` (`14dfd253`);
  - `v0r02h_canonical_batch_spec.json` (`53f3044f`);
  - `v0r02h_validation_spec.json` (`8ab6f9ef`);
  - `v0r02h_validation_result.json` (`7f1c65ab`);
  - `v0r02h_spec.json` (`d59340de`).

## Blocking Findings

**B1 (carried, not closed). The worker start deadline still allows an extraction start whose worst case breaks the stop-before-mainline bound.** (Required checks 1 and 6.)

The prior B1 was stated against the worker deadline: "An extraction starting at the deadline has a worst-case end of 20:05 + 1080 s = 20:23." That arithmetic still fails for V0R02H.

The bound that must be met:
- `worker_request.json` and `plan.json` → `true_next_mainline_action_utc` = `2026-11-05T21:06:00+08:00`.
- `gates.stop_before_mainline_seconds` = 2880.
- Required latest end: 21:06 − 48 min = **20:18**.

What the bundle still permits:
- `true_start_deadline_utc` = `2026-11-05T20:05:00+08:00` is unchanged in:
  - `plan.json`;
  - `worker_request.json`, both as JSON and in the base64 payload, which I hand-decoded (`…"true_next_mainline_action_utc":"2026-11-05T21:06:00+08:00","true_start_deadline_utc":"2026-11-05T20:05:00+08:00"…`);
  - `v0r02h_canonical_batch_spec.json`, `v0r02h_spec.json` and request §3.
- With `gates.parent_timeout_seconds` = 1080, a start at the worker deadline ends at 20:05 + 18 min = **20:23**. That is 5 minutes inside the 48-minute protection window.

Why the 20:00 cutoff does not close this:
- Request §3 proves the bound only for the *driver* cutoff (`v0r02h_validation_result.json` → `start_cutoff_utc` `2026-11-05T12:00:00+00:00` = 20:00+08:00).
- The worker-side start is gated after the driver launches it:
  - `gates.consecutive_start_samples` = 2;
  - `sample_interval_seconds` = 30;
  - SSH/handshake latency.
- So extraction cannot begin at exactly 20:00 even when the driver starts at 20:00. With zero slack, any later start lies past the bound.
- Whether worker v14 (`37c3bef5`) refuses such a start, force-stops mid-run, or lets it run to about 20:23 is not stated. The prior review explicitly required this: "State the actual worker semantics from the pinned source". The worker source is not supplied.
- The `mainline_time_clock_basis:"local"` field and the server offset of −159 s make an exact-equality bound fragile in either direction.

Consequences, as before:
- **(a) Completion-bound enforcement:** a forced stop could create another failed or partial attempt on an already preserved-failure parent.
- **(b) Start-only enforcement:** the run could intrude up to about 5 minutes into the protected margin.

The prior B1 resolution asked for a parent-timeout margin against the "deadline/cutoff". It is met for the cutoff only, not for the deadline that is still bound in the worker.

Required resolution, without relaxing any gate. Any one of the following:

1. Cite the pinned worker v14 behaviour showing it refuses any start where corrected now + `parent_timeout_seconds` > mainline − `stop_before_mainline_seconds`, including gate-sample latency. Bind that disclosure in the request.
2. Obtain the user's confirmation of a later mainline that covers the deadline, for example ≥ 21:11 plus any start-gate latency. Then rebuild.
3. Lower `true_start_deadline_utc` so that deadline + 1080 s ≤ mainline − 2880 s. This affects the 20:00 cutoff if the cutoff is derived as deadline − 300 s, so it needs user confirmation. Then rebuild.

After any of these, a fresh re-review is needed.

## Non-Blocking Findings

**N9. Hold release is asserted but not evidenced.**
- Request §1 says `v0r02f-hold` "was released at the recorded time", but no release record is supplied.
- The text correctly leaves `v0r02g-clock-hold` active and requires final approval to name the exact hold. This is disclosure only.

**N10. `v0r02h_retry_authorization.json` records `AUTHORIZE_ONE_RETRY` against a timing-only user statement.** This is the same pattern as prior N5, which is already disclosed. The request still requires separate final approval.

**N11. `v0r02h_validation_result.json` does not bind the validation-spec SHA (`8ab6f9ef`).** This is a traceability gap only.

## Evidence

**Check 2 — Agreement across the package**

*Next-mainline value 21:06*
- Present in plan, worker JSON and worker base64, canonical batch spec, `v0r02h_spec.json` and request §3 ✓.

*Batch and attempt ID*
- `v0r02h-2021.07.23.00.10.00_veh-47` appears in:
  - the plan job;
  - the worker `attempt_id` (base64 decodes to `{"attempt_id":"v0r02h-20…`);
  - the sidecar `new_attempt_id`;
  - the request;
  - the init draft `batch_id`.
- All remote paths use `requests/v0r02h` and `runs/v0r02h` ✓.

*Manifest (`9ef164f4`)*
- `script_sha256` `0d6dcada` ✓ and `plan.sha256` `665f26a9` ✓.
- Its `files[]` list `37d0bbe4`, `7f999210` and `0c0b1023`, which equal the three `receive_one` expected hashes in `control_upload.sh` ✓.

*Upload list (`bc84f8f9`)*
- Same three remote paths and SHAs; local paths are under `v0r02h\bundle\` ✓.

*Plan (`665f26a9`)*
- Worker request `0c0b1023`, policy `7f999210` and request `37d0bbe4` ✓.
- Ledger is revision 268, `431b0baa` ✓.
- `remote_worker` `37c3bef5` equals validation `worker_sha256` ✓.

*Init draft (`4632fcc1`)*
- plan `665f26a9`, manifest `9ef164f4`, sidecar `6d8df675` and request `efe406a1` ✓.
- driver `4b948272`, gate `d22f1c5f` and runner `d505de40` equal request §2 ✓.

*Validation spec and result*
- The validation spec binds:
  - batch spec `53f3044f`;
  - script `0d6dcada`;
  - manifest `9ef164f4`;
  - upload list `bc84f8f9`;
  - plan `665f26a9` ✓.
- The validation result binds:
  - plan `665f26a9`;
  - both retry-approval fields `6d8df675`;
  - worker check `request_sha256` `0c0b1023` ✓.

*Unchanged artifacts*
- Policy `7f999210` keeps `expires_at` 20:50 and `request_sha256` `37d0bbe4`.
- Neither file carries the batch ID, so leaving them unchanged is consistent ✓.

*Sidecar (`6d8df675`)*
- Policy and request SHAs match ✓.

*Worker `created_at_utc`*
- `19:20:14.8840962+08:00` decodes identically from the base64 ✓.

**Check 3 — Fresh path and preservation**
- The script guards `test ! -e "$TARGET"; test ! -L "$TARGET"` for `$ROOT/v0r02h`, uses per-file `.partial` and final absence checks, and moves with `mv -n` ✓.
- Request §1 preserves `v0b05`, `v0r02b`, `v0r02d` and `v0r02e`; preserves `v0r02f` as unknown-partial; and records `v0r02g` as never initialized or executed ✓.
- Validation records `ledger_state FAILED_PRESERVED` and `latest_ledger_revision 268` ✓.

**Check 4 — Unchanged boundaries**
- `hard_gate_passes()` evaluates `l <= 24.0 && m >= 8388608 && s <= 10.0 && f <= 5.0` ✓.
- `read_pressure` stops at `-ge 1800` before any `mkdir` or `receive_one` ✓.
- The plan and worker `gates` are unchanged: start 2.0/1.0, 2 samples, 30 s interval, wait 1800, timeout 1080, stop 2880 ✓.
- `expected_limits` are unchanged:
  - `read_bytes_limit` 6,855,798,784;
  - `rchar_limit` 37,999,635,661;
  - `output_cap_bytes` 261,095,424;
  - `--as=8589934592`;
  - `--fsize=186646528` ✓.
- Clock binding is `6318b746` with offset −159 ✓.
- `"CUDA_VISIBLE_DEVICES="` appears once in the `env -i` segment, and validation records `cuda_visible_devices_empty_exactly_once:true` ✓.
- Scope is a single parent with role V0 throughout ✓.
- Longest local path is 234 < 240, with `v0r02h` the same length as `v0r02g` ✓.
- The script is 21,803 B. That is plausible: the changed values are width-preserving (`g`→`h`, 20:53→21:06, timestamps of the same width) ✓.

**Check 5 — Local only**
- Request status is `NOT_APPROVED_FOR_SERVER_EXECUTION`.
- Validation records `execution_authorized:false` and `server_connected:false`, with status `STRICT_BUNDLE_VALIDATED_LOCAL_ONLY_NOT_AUTHORIZED`.
- The user decision file disclaims authorization.
- Request §4 requires full final-approval bindings, and §6 forbids retry, cleanup and automatic release ✓.

**Check 1 — Timing**
- Cutoff arithmetic (20:00 + 18 = 20:18 = 21:06 − 48) is correct ✓.
- The deadline arithmetic (20:05 + 18 = 20:23 > 20:18) is unresolved ✗. This is B1.

## Limits

- **Reviewer:** Anthropic, Claude Opus 5.5 (Claude family). Fresh, single-turn, read-only session, cross-family relative to Codex.
- **No execution:** no code was run and no hashes were computed. SHA labels were taken as given and checked only for consistency between documents.
- **Partial decoding:** the base64 payloads were spot-decoded by hand, not fully decoded.
- **Not supplied:** worker v14 source (needed to settle the deadline and stop semantics), driver, gate, validator and builder sources, the ledger revision-268 file, the hold-release record, and the referent of `user_decision_reference aa9aa962`.
- **Not authorization:** this verdict authorizes no policy init or mutation, VPN or server access, upload, extraction, retry, cleanup, data/array/loader access, GPU use or hold release.