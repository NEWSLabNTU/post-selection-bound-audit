# Binding review 2 fixes and the author's self-review before review 3 (2026-11-08, Claude Opus 5.5)

User instruction verbatim (2026-11-08 ~09:25 local): "进行第三次复审，通过后再执行。不过送审之前请你自己先检查一遍，避免重复修补".
Only `execute_delegated_action_v3.py` with `BINDINGS_V2/` is used for execution; `execute_delegated_action_v1/v2.py` and
`TONIGHT_BINDINGS_V1/` are superseded and kept unchanged as history.

## Review 2 findings (`API_BINDING_REVIEW_ATTEMPT2/RESPONSE_TEXT.md`, `1ce2aea3…`): both real, fixed by class

- **B1 (close / record-result results ignored, success not tied to steps).** Every subprocess step's result is checked.
  After the runner is invoked, gate close is always attempted (whatever the runner did); record-result runs only if close
  succeeded; a failed close or record-result stops the sequence with a recorded refusal. Exit 0 requires every recorded
  step to exit 0 and a final check: status equal to the expected one (PASS for the upload, LAUNCHED for the launch), for
  the launch `remote_occupancy == LAUNCHED`, and the policy's `result_summary_sha256` equal to the attempt's SUMMARY.json.
  The runner and the gate's recorded remote outcome are never edited by the wrapper; a runner timeout is not treated as
  "did not launch" (close records `--execution-started` from the record directory, and record-result without a summary
  yields `UNKNOWN_NO_RETRY`, keeping launch occupancy `LAUNCH_UNKNOWN`).
- **B2 (VPN failure details lost; precheck refusals unrecorded).** One recording path for everything: each subprocess
  step is written to STEPS.json when it ends, with outcome EXITED / TIMEOUT (partial stdout/stderr kept) /
  STARTUP_ERROR / LOCAL_ERROR; every refusal (review, probe, policy precheck, VPN, approval precheck, gate steps) is a
  recorded REFUSED row followed by METHOD_RECORD_V1.json.
- **Suggested check 2 (separate real probe per action, human inspection).** The probe is claimed by `USED_BY.json`
  (exclusive create) for one action. The executor reads the probe output itself (below) and also requires Claude's
  recorded `INSPECTION.json` for those exact stdout bytes with verdict CLEAR.

## Defects the author found in the unreviewed v2 (self-review), all fixed in v3

1. **Hard-coded approval expiry and clock values** (`APPROVAL_EXPIRES_LOCAL`, `OFFSET`, margin `+2`) would have failed
   after the night window. v3 derives them: offset and round trip from the pinned clock record; for the launch the
   approval's server expiry is exactly `auth.expires_at + margin` (the gate's `cutoff >= auth.expires_at` boundary); for
   the upload it is now + action window + margin + 300 s.
2. **Launch binding window passed** (auth expiry 09:45Z server needed a start by ~07:30 local). `BINDINGS_V2` rebuilds the
   launch from the reviewed draft with `expires_at = 2026-11-08T15:30:00+00:00` only (asserted: the V2 task policy differs
   from V1 only at `/calibration_pilot/expires_at`; training request bytes are the draft's). Upload plan bytes unchanged.
3. **Fabricated test probes were accepted on the live policy.** v2's tests wrote synthetic COMPLETED records into
   `SERVER_PROBES/TEST_*`, and v2 checked only `outcome`/age. v3: the live policy accepts only `SERVER_PROBES` and no
   `TEST*` label, and the record must be a completed v2 probe of the exact SSH argv, with matching stdout SHA. v3 tests
   keep their probes under `test-evidence/`.
4. **Probe content was never read by code.** v3 parses it conservatively: exactly one same-account sshd (the probe's own)
   and the probe's exact process chain under it; every other same-account process must be in an allow-list (the user's
   systemd session rows as seen on the server, and CL98 serve per the user's 2026-11-06 judgement) or the action stops
   for a human decision; no same-account PID among GPU compute apps; for the launch, GPU free >= cap + 2048 MiB (the
   remote start rule), so a busy card stops before the one-shot attempt is spent.
5. **Pre-written R1 sentence** in the approval text (review 1, suggested check 2). The fixed approval text no longer
   claims a check; the executor appends the R1 sentence filled from the action's own probe record and inspection SHA.
6. **Policy before-SHA re-read at each step.** v3 chains each gate step's `--before-sha256` to the previous audit's
   after-SHA and checks every audit (`mode`, `target_entry`, before, after equal to the policy bytes).
7. **Open succeeded but its audit did not chain** would have left the gate open. v3 then attempts close with
   `--execution-started no` (the gate's own checks decide) and stops without invoking the runner.
8. **Argument-building errors around close** (e.g. hashing the open audit) could escape before close was attempted. v3
   builds each gate argv inside the recorded step; unexpected exceptions after the runner still go to a recorded path.
9. **No local approval precheck.** v3 runs the chain's own `validate_approval(at_open=True)` and `conflict` /
   `dependencies` before gate init, so a stale clock, expiry error or missing bundle PASS is refused before any policy
   write.
10. **Re-running the same action** could overwrite records. The output directory is created exclusively first; a second
    invocation stops before any process or policy access.

## Evidence (all local, no network)

- `test_execute_delegated_action_v3.py` → `BINDINGS_V2/EXECUTOR_V3_TEST_RESULT.json.txt`: 48 cases PASS (runner exit 2 /
  timeout / startup error / exit 0 without summary; init, open, close, record-result failures and audit mismatches; VPN
  timeout / startup / disconnected / nonzero; active occupancy; entry present; launch without bundle PASS; review not
  PASS; stale clock; 16 probe refusals; upload not bound by the GPU rule; probe claimed; live policy refuses a test probe;
  second invocation; the real 02:18 probe output refused as a v1 command and accepted with the v2 command).
- `dry_walk_executor_v3.py` → `BINDINGS_V2/DRY_WALK_EXECUTOR_V3_RESULT.json.txt`: the executor itself with the real
  BINDINGS_V2 bytes, real clock record, real rasdial, real gate child processes and the real runner (only SSH Popen
  injected) on live-policy copies: upload PASS then raw launch LAUNCHED (approval server expiry 15:35:32Z, QUIET 616
  min); transport failure after open → close and record-result still run, status and occupancy `LAUNCH_UNKNOWN`, wrapper
  exit 2; unknown-process and GPU-below-rule probes stop with no process and no policy change; live policy unchanged
  (`d9d389b3…`).

## Timing for execution

The clock record is valid until 2026-11-08T07:29Z (15:29 local); the launch must start by ~05:20Z server time under the
V2 authorization. Each action gets its own fresh probe (< 15 min) and Claude's inspection.
