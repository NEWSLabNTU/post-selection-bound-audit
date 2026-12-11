VERDICT: PASS
SCOPE_COMPLETE: yes
BLOCKING_COUNT: 0

## Scope Read

This is a fresh, single-turn, read-only review under `POST_20261105_V0R02I_TIMING_FIX_V1/CLAUDE_V0R02I_TIMING_FIX_REREVIEW_REQUEST_V1.md` (`0d80d229…`). Prior non-blocking findings N1–N11 are treated as disclosed (request check 7). Science, data and tool-chain scope are not reopened.

I read all supplied documents in full:

- **Prior BLOCK:** the V0R02H review response (`f3dcb703`).
- **User decision:** `USER_TIMING_DECISION_V1.md` (`5dc65727`).
- **Bundle under `SCALEOUT_BATCHES_20261031/v0r02i/`:**
  - `control_upload.sh` (`2366f718`);
  - `control_upload_manifest.json` (`8dfb4c5d`);
  - `bundle/plan.json` (`136dfd3e`);
  - `bundle/upload_list.json` (`410f13b5`);
  - `bundle/…veh-47/worker_request.json` (`648b2097`), `extraction_request.json` (`37d0bbe4`) and `control_policy.json` (`7f999210`).
- **Sidecar:** `ledgers/V0/retry_approvals/v0r02i-…veh-47.json` (`8704c9ce`).
- **Prep documents under `POST_20261105_V0R02I_TIMING_FIX_V1/`:**
  - `V0R02I_RETRY_EXECUTION_REQUEST_V1.md` (`461b8276`);
  - `V0R02I_RUNTIME_POLICY_INIT_DRAFT_V1.json` (`b9671a5f`);
  - `v0r02i_retry_authorization.json` (`e933c6df`);
  - `v0r02i_canonical_batch_spec.json` (`2ca6d412`);
  - `v0r02i_validation_spec.json` (`6165edef`);
  - `v0r02i_validation_result.json` (`b0d15569`);
  - `v0r02i_spec.json` (`515bf29d`).
- **Worker source chain under `tools/`:**
  - `formal_scaleout_remote_worker_v11.py` (`f59a2208`);
  - `v12` (`e385043c`);
  - `v13` (`0d3bed79`);
  - `v14` (`37c3bef5`).

## Blocking Findings

None. The carried B1 is closed. Evidence is under checks 1 and 2 below.

## Non-Blocking Findings

**N12. The request's worst-case end omits the stop path and post-run work. The margin still holds.**

- Request §"Time and resources" gives the worst case as `20:05 + 18 min = 20:23`.
- In v11 `bounded_process`, the 1,080 s `process.wait` timeout is followed by:
  - SIGTERM and up to `SUPERVISOR_STOP_WAIT_SECONDS` = 30 s;
  - then SIGKILL and up to `SUPERVISOR_KILL_WAIT_SECONDS` = 5 s.
- That makes the true process bound start + 1,115 s.
- After a successful exit, the following run without a time bound, but they are small fixed-size operations:
  - stderr validation;
  - evidence hashing;
  - the receipt tool v6.
- Even measured from 20:05, the end is 20:23:35, which is before the 20:27 boundary.
- As check 2 shows, the actual start bound is earlier, so the slack is about 6 minutes.
- Disclosure only.

**N13. Init draft field `approved_ledger_v2_sha256` (`e5ef502f`) is not cross-referenced by any other supplied document.**

- The draft differs from the ledger revision-268 SHA `431b0baa`.
- It is probably a ledger-schema or tool pin, but I cannot confirm that here.
- This is a traceability gap only.

**N14. The worker enforces the mainline only at start time.**

- No mid-run mainline stop exists in v11–v14.
- The bound therefore depends on the start cutoff plus the timeout arithmetic. That arithmetic holds; see check 1.
- Disclosure only.

## Evidence

### Check 1 — Timing arithmetic

The figures agree across documents:
- `true_next_mainline_action_utc` = `2026-11-05T21:15:00+08:00`;
- `true_start_deadline_utc` = `20:05+08:00`;
- `stop_before_mainline_seconds` = 2880;
- `parent_timeout_seconds` = 1080.

The arithmetic:
- Protected boundary: 21:15 − 48 min = 20:27.
- Deadline worst case: 20:05 + 18 min = 20:23. That leaves 4 min of slack, or about 3.4 min including N12's 35 s.
- Cutoff: v11 `compute_start_cutoff` with basis `local` gives min(20:05, 21:15 − 2880 s) − 300 s = min(20:05, 20:27) − 5 min = 20:00+08:00.
- This equals validation result `start_cutoff_utc` `2026-11-05T12:00:00+00:00` ✓.

The user's decision (keep the 20:00 cutoff; mainline not earlier than 21:15) is honoured. No gate value changed.

### Check 2 — Worker deadline semantics, from source

**Module chain.**
- Entry `v14` (`37c3bef5`, matching plan `remote_worker.sha256` and validation `worker_sha256`) pins `v13` `0d3bed79` ✓.
- `v13` pins `v12` `e385043c` ✓.
- `v12` pins `v11` `f59a2208` ✓.
- `run` resolves to `_v11.run` in every layer.
- `v13` replaces only `wait_for_gate`.
- `v14` replaces `validate_request` and `expected_extraction_argv`, and both delegate to the v11 originals.
- None of the overrides touches the cutoff logic.

**The driver cannot widen the cutoff.**
- `validate_request` computes `cutoff` from the pinned request's deadline, mainline, basis and offset.
- It refuses unless that cutoff equals the driver-supplied `--start-cutoff-utc`.
- It also refuses unless the clock binding SHA matches.
- Both checks happen before any attempt directory exists.

**The server wall clock is checked repeatedly.**
- `check_start` refuses unless `now_fn() < cutoff`, where `now_fn` is the server clock.
- It is called:
  - before each gate sample (`wait_for_gate`);
  - after gate sampling;
  - after the disk gate;
  - before extraction;
  - inside `final_cutoff_check`, before the stdio handshake;
  - again after the handshake.
- That last call is the `before_start` callback that `bounded_process` invokes immediately before `subprocess.Popen`.
- The gate sleep is `min(30, gate_deadline − now, cutoff − sample_time)`, so it cannot oversleep the cutoff.

Consequently, gate-sampling, SSH and handshake latency consume the start window and cannot extend it.

**Effect of the clock offset.**
- Offset is server minus local = −159, so the server-side check `server_now < 20:00` is equivalent to local time < 20:02:39.
- `validate_clock_fields` requires offset ≥ −300, which is the margin.
- The latest possible `Popen` is therefore about 20:02:39 local, before the 20:05 deadline.
- Worst-case end is about 20:02:39 + 1,115 s ≈ 20:21:14, before 20:27.

**Handshake.**
- `stdio_handshake` additionally requires GO within 10 s and re-checks the monotonic deadline after receipt.

### Check 3 — Agreement across the package

**Base64 payload in `control_upload.sh` (hand-decoded spot checks).**
- Head: `{"attempt_id":"v0r02i-20…` ✓.
- `created_at_utc`: `2026-11-05T19:27:24.8402317+08:00` ✓.
- Tail: `"true_next_mainline_action_utc":"2026-11-05T21:15:00+08:00","true_start_deadline_utc":"2026-11-05T20:05:00+08:00"` ✓.
- Remote paths use `requests/v0r02i` and `runs/v0r02i` ✓.
- `receive_one` expected hashes are `37d0bbe4`, `7f999210` and `648b2097` ✓.

**Timing values.**
- 21:15 / 20:05 appear in:
  - plan;
  - worker JSON;
  - canonical batch spec;
  - `v0r02i_spec.json`;
  - request.
- 20:00 appears in the validation result and request ✓.

**Bundle files.**
- Manifest:
  - `script_sha256` `2366f718` ✓;
  - `plan.sha256` `136dfd3e` ✓;
  - three files with the same SHAs as the script ✓.
- Upload list: same three remote paths and SHAs, with local paths under `v0r02i\bundle\` ✓.
- Plan:
  - job `attempt_id` `v0r02i-…`;
  - worker `648b2097`, policy `7f999210`, request `37d0bbe4`;
  - ledger revision 268, `431b0baa` ✓.

**Prep files.**
- Sidecar: `new_attempt_id` `v0r02i-…`, with policy and request SHAs ✓.
- Init draft:
  - plan `136dfd3e`, manifest `8dfb4c5d`, retry `8704c9ce`, request `461b8276` ✓;
  - driver `4b948272`, gate `d22f1c5f`, runner `d505de40`, all equal to the request ✓.
- Validation spec binds:
  - batch spec `2ca6d412`;
  - script;
  - manifest;
  - upload list;
  - plan ✓.
- Validation result binds:
  - plan;
  - both retry fields `8704c9ce`;
  - worker `request_sha256` `648b2097`;
  - `rchar_formula_sha256` `8c18be8a`, which equals the v14 `FORMULA_V5_SHA256` ✓.

**Worker-acceptance checks against v11.**
- Worker request key set equals v11 `REQUEST_KEYS` (26 keys) ✓.
- `gates` equals v11 `GATES` exactly ✓.
- `read_bytes_limit` = 4,184,547,328 + 523,767,808 + 2 GiB = 6,855,798,784 ✓.
- `extraction_argv` order matches the v11, v12 and v14 construction: `…--map-bytes 523767808 --role V0 --max-records 1206 --output-bytes-limit 261095424…` ✓.

### Check 4 — Fresh path and preservation

- `control_upload.sh` guards `test ! -e "$TARGET"; test ! -L "$TARGET"` for `requests/v0r02i`, and uses `.partial` files with `mv -n`.
- Worker v11 refuses if `attempt_root` already exists.
- Request §Scope states:
  - `v0r02g` and `v0r02h` were never initialized or executed;
  - earlier attempts remain preserved;
  - pre-run state is `FAILED_PRESERVED` at revision 268.
- Validation result records `ledger_state FAILED_PRESERVED` ✓.

### Check 5 — Unchanged boundaries

**Gates.**
- Script `hard_gate_passes` evaluates `l <= 24.0 && m >= 8388608 && s <= 10.0 && f <= 5.0`, and the wait limit is 1800 ✓.
- Plan and worker gates are 2.0/1.0, 2 samples, 30 s interval, wait 1800, timeout 1080, stop 2880 ✓.

**Limits.**
- read 6,855,798,784;
- rchar 37,999,635,661;
- output 261,095,424;
- `--as=8589934592`;
- `--fsize=186646528` ✓.

**Clock binding.** `6318b746`, offset −159, margin 300, basis `local` ✓.

**CPU only.** `CUDA_VISIBLE_DEVICES=` appears exactly once in the worker argv, and validation records `true` ✓.

**Scope and size.**
- Single V0 parent ✓.
- Longest path 234 < 240 ✓.
- Script is 21,803 B. That is plausible because the edits (h→i, 21:06→21:15) are width-preserving ✓.

### Check 6 — Local only

- Request status is `NOT_APPROVED_FOR_SERVER_EXECUTION`.
- Validation records `execution_authorized:false`, `server_connected:false` and `STRICT_BUNDLE_VALIDATED_LOCAL_ONLY_NOT_AUTHORIZED`.
- The user decision file disclaims authorization.
- Final approval must bind the hold, request SHA, sidecar SHA, attempt ID and a fresh PASS SHA ✓.

## Limits

- **Reviewer:** Anthropic, Claude Opus 5.5 (Claude family). Fresh, single-turn, read-only session, cross-family relative to Codex.
- **No execution:** no code was run and no hashes were computed. SHA labels were taken as given and checked only for consistency between documents.
- **Partial decoding:** base64 payloads were spot-decoded by hand, at the head, `created_at_utc` and the timing tail.
- **Not supplied, and not needed for the B1 closure:**
  - driver, gate, runner, validator and builder sources (the worker enforces the cutoff independently);
  - `formal_rchar_formula_v4.py` and `v5.py`;
  - receipt tool v6;
  - ledger revision 268;
  - the hold-release record;
  - the referent of `user_decision_reference 30a27e73`;
  - the referent of `approved_ledger_v2_sha256`.
- **Not authorization:** this verdict authorizes no policy init or mutation, VPN or server access, upload, extraction, retry, cleanup, data/array/loader access, GPU use or hold release.