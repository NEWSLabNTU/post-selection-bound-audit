VERDICT: PASS

The code implements amendment v5.4 as written and the attached outputs are consistent with it. There are no blocking items. The main caveat is that both replaced proofs rest on a probe file that is not attached and whose shape the code does not check.

## BLOCKING

None.

## What is correct

- **`certified_acceptance` matches the v14 COMPLETE path.** I compared it line by line with `accept_readback` and `detached_terminal`. The following are identical, with `target_plan` in the acceptor's `plan` position:
  - evidence decode and batch controls;
  - launch binding;
  - `validate_state`, the state and terminal SHAs, and the supervisor's own clearance census;
  - the task envelope, interval and bundle evidence;
  - the COMPLETE envelope and the two batch-file digests;
  - `accept_runs` and the selection.
- **Only watchdog lines and the census-emptiness line are dropped.** Using `state["watchdog"]` in place of the watchdog identity in the supervisor clearance is the natural substitute, since `same_instance` cannot be checked without the watchdog record.
- **Checks that ran before the UNRESOLVED return still run.** These are the census structure, cleanup-scan validation, `ssh_exit`, wire identity and the launch-SHA pin; they run in `reverify` through the runner.
- **The classifier change is correct.** The certified path triggers only for the original readback with a non-COMPLETE outcome and an existing record. Any failure raises before the per-run loop, so it cannot degrade into class 四. The fix for the earlier error is present: `ctx["verified"]` and the per-run artifacts are replaced.
- **The attached outputs agree with the amendment.**
  - The record SHA in the classification is `a84c8379…1d47`, and the summary SHA matches the record.
  - There are 18 runs. lraw1003 and lout1003 are DEFINITE_FAIL, so L is out. qraw1001 is PASS and the other Q runs are 一 or 三.
  - Under `amended_state`'s order this gives NEXT_ATTEMPT(qraw1002, 1).

## NON-BLOCKING

1. **`probe_ok` can pass vacuously.** Both replaced proofs are absence checks on free text, and nothing confirms the text is a process listing from the original server.
   - The docstring's condition 3 says "the 243 probe command", but the code never looks at the probe's command or host.
   - It does not require the `===GPU` marker, a non-empty table, or a first column that is the PID.
   - With a `ps aux` or `ps -ef` layout the PID check never matches, and an empty or truncated listing passes the substring check.
   - This is not blocking because run evidence integrity does not depend on the probe; it is pinned by the terminal SHAs. The record is also write-once and already names `s243p_cert1`.
   - It needs a one-time look at that probe (see checks below).

2. **The probe-after-readback test compares timestamps as strings.** `probe["started_at_utc"] > summary["local_finished_at"]` is only correct if both use the same format and offset. Here the gap is days, and a +08:00 local string would err on the side of refusing, so the result stands. Parse both as timezone-aware datetimes, as `when()` does in the classifier.

3. **The record's timestamp precedes the stated authorization.** `created_at_utc` is 00:08:53 UTC, which is 08:08:53 Taipei. The amendment says the user authorized at about 08:30 Taipei. Either correct the time in the amendment or state the actual order.

4. **"Exactly two proofs replaced" is slightly overstated.**
   - `target["marker"] is not None` was dropped along with the watchdog line it shared a `require` with. It is harmless here, but adding it back makes the docstring true.
   - The classifier's `terminal_by_readback`/RELEASED registration check does not run on this path. That follows from "occupancy stays as recorded", but the docstring should say so.

5. **A certification failure crashes `amended_state` instead of returning REPORT_USER.** The original-readback `classify.classify` call in `decide` is not wrapped, unlike the rerun call. A missing probe folder, for example, gives a traceback and no output file. This is fail-closed, just ungraceful.

6. **Minor wording.**
   - `certified_by` is a hard-coded string, so it does not record who actually ran `create`.
   - The REPORT_USER reason "has not completed with COMPLETE" is now stale.

## Not verifiable from the attachments

- The `dependencies()` line in `a4_action_common_v24.py`.
- `STATE1.json` and `STATE1_BEFORE_FIX.json`.
- The byte-equal copy in RERUN_V1_241.
- The probe files.
- The claim that the full check always runs before a launch. `dependencies()` uses only `light_check`, so this holds only if every launch goes through `amended_state`.

## Suggested checks and patches

- **Check the probe once.** Open `SERVER_PROBES/s243p_cert1` and confirm:
  - it ran on 243;
  - the listing covers all processes with full command lines;
  - the first column is the PID;
  - the `===GPU` marker is present.
- **Patch `probe_ok` for shape** (adapt the header test to the real probe format):
  ```python
  table, sep, _ = text.partition("===GPU")
  lines = [l for l in table.splitlines() if l.strip()]
  require(sep and len(lines) > 1 and lines[0].split()[0] == "PID",
          "the probe has no process table with a leading PID column")
  ```
- **Patch the time comparison:** `datetime.fromisoformat` on both values, require tzinfo, then compare.
- **Wrap the original classification in `decide`** in the same `try` → `REPORT_USER` used for rerun readbacks.
- **Confirm the launch path** calls `amended_state` (or the classifier) before `dependencies()` is relied on.