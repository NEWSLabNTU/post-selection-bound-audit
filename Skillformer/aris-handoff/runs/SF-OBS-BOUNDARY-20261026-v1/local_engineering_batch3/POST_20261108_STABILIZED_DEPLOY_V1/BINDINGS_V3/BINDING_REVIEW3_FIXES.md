# Binding review 3 fixes (executor v4, BINDINGS_V3), 2026-11-08, Claude Opus 5.5

User instruction verbatim (2026-11-08 ~10:00 local): "继续修补，然后送审。请你修补的时候务必细致负责，尽量一次过".
Review 3: `API_BINDING_REVIEW_ATTEMPT3/RESPONSE_TEXT.md` (`8a10b740…`), VERDICT BLOCK. All three blocking findings and the
non-blocking stub finding were verified as real (`BINDINGS_V2/BINDING_REVIEW3_VERIFICATION.md`). Each one is fixed as a
class, with a stated rule, not only for the cited example. Only `execute_delegated_action_v4.py` with `BINDINGS_V3/` is used
for execution; v1–v3 and the earlier bindings are superseded and kept unchanged as history.

## B1: the gate may be left open

**Rule.** Once gate open has been attempted, finalization always runs, whatever follows: a failed or uncertain open, a
refusal before the runner, any runner outcome, a local exception, or a record write failure. Finalization decides from the
policy entry, never from exit codes:
- If the entry is `OPEN_ONCE` (open committed), it attempts the gate's close. Close takes `--execution-started` from the
  attempt's record directory and the current policy SHA as before-SHA. The gate's close itself checks that the open audit's
  after-SHA equals that SHA. If close succeeds, record-result follows.
- If the entry is `LOCKED_NOT_STARTED` (open did not commit), nothing is closed.
- Any other state, or a policy that cannot be read, is recorded as unresolved.
- Nothing is fabricated or edited directly.

Implementation:
- `main()` sets `open_attempted` just before open and calls `finalize()` from outside the `try` that holds open and runner.
- `Executor.persist()` and `Executor.step()` never raise: a failed STEPS.json write is kept in memory, written into the
  method record, and fails the wrapper. A failed METHOD_RECORD write returns exit 2.
- The record path is computed before any action, and every gate argv is built inside the recorded step, so finalization has
  no unguarded local computation before close.
- After any failed gate step, the policy entry's observed state is recorded.

Tests:
- With the stub, which follows the real gate's state machine and write order (audit, then policy):
  - open: refused before writing, timeout before writing, commit then exit 2, commit then timeout, commit with a
    non-chaining audit;
  - the same faults for init, close and record-result;
  - a local exception after open;
  - a STEPS.json write failure right after the runner returns;
  - a METHOD_RECORD write failure.
- In the dry walk with the real gate:
  - case C: the real open commits and the wrapper is told exit 2;
  - case D: the probe expires between open and runner.
  In both, the real close records `NOT_RUN_NO_RETRY`, all authorizations are off, and the runner is never invoked.

**Known conservative outcome (v20 gate, unchanged).** After a launch is re-locked without running, the reviewed gate keeps
`remote_occupancy = LAUNCH_UNKNOWN`: open sets it, and record-result of `NOT_RUN_NO_RETRY` does not release it. That blocks
further A4 launches until a separate user decision. The executor never edits the policy, so this stays as the gate leaves it.

## B2: a quoted PASS can be accepted

**Rule.** A review counts only if all three hold:
- its first non-empty line, ignoring surrounding `*`, is exactly `VERDICT: PASS`;
- no other line states a verdict, meaning a line that starts (after spaces or markdown marks) with `verdict` followed by
  a colon, in any case;
- the `REQUEST_RECORD.json` written by the sender next to it lists this executor and this action's request document with
  their current SHA-256.

The last condition reuses the sender's existing file manifest; it is not a new scheme. It turns away any other PASS. For
example, Codex fix4's response starts with exactly `VERDICT: PASS` but is a chain review that does not unlock server
actions, and it has no such record. The gate then reads the same pinned bytes.

Tests:
- refused: BLOCK; BLOCK followed by an indented PASS; BLOCK followed by a fenced PASS; `PASS/BLOCK`; conditional PASS;
  PASS with a second `- Verdict:` line; lowercase; PASS not on the first line; a request record without the executor,
  with an older executor SHA, or without the request document; the real attempt 2 and 3 responses; the real Codex fix4
  response;
- accepted: bold PASS; leading blank lines; a `## Verdict rationale` heading with no colon; an inline mention such as
  "review 3's VERDICT: BLOCK is resolved".

## B3: freshness is checked only at the start

**Rule.** A time-limited precondition the gate does not enforce is rechecked immediately before each action it guards. The
only such precondition is the probe's 15-minute life. It must have more than 180 s left before the claim and before init,
more than 120 s before open, and must still be valid before the runner. The margins mean that the normal seconds between
steps never spend an opened attempt. A refusal after open goes through finalization: the gate is re-locked, the runner is
not invoked, and nothing is retried or re-probed. Approval expiry, VPN age (300 s at open, 900 s at the runner) and clock
age are already enforced by the gate at open and by the runner just before SSH.

Tests:
- the probe has 179 s left at the claim;
- the clock is advanced after init so that 105 s are left before open;
- the clock is advanced after open: the gate is re-locked and the runner is not invoked (both with the stub and in the
  real-gate dry walk).

## Non-blocking: the stub models the wrong close transition

The stub gate now follows the real gate:
- init only on an absent entry;
- open only from `LOCKED_NOT_STARTED`;
- close only from `OPEN_ONCE`. It binds the open audit's after-SHA and `--execution-started` to the record directory, and
  gives `CLOSED_PENDING_RESULT` or `NOT_RUN_NO_RETRY`;
- record-result only once, from a closed state;
- any before-SHA mismatch is refused.

## Bindings V3

The upload plan bytes are unchanged (`808e9b90…`). The raw launch is rebuilt from the reviewed draft with
`expires_at = 2026-11-08T17:00:00+00:00` only. The builder asserts that the task policy differs from V1 and V2 only in that
field, and that the training request bytes are the draft's. With 36,575 s, the launch must start by about 06:50Z server
time, which is before the clock record expires at 07:29Z. Request documents and fixed approval texts name executor v4; the
user's 10:00 instruction is added verbatim.

## Evidence (local only, no network beyond rasdial's local query)

- `test_execute_delegated_action_v4.py`: 78 cases PASS (`BINDINGS_V3/EXECUTOR_V4_TEST_RESULT.json.txt`).
- `dry_walk_executor_v4.py`: cases A–E PASS (`BINDINGS_V3/DRY_WALK_EXECUTOR_V4_RESULT.json.txt`). A: upload PASS then
  launch LAUNCHED, approval server expiry 17:05:32Z, QUIET 616 min. B: transport fails after open, `LAUNCH_UNKNOWN`. C and
  D: re-locked as above. E: probe refusals with no process and no policy change. Live policy unchanged (`d9d389b3…`).
- Both ran on the final executor bytes (LF line endings).
