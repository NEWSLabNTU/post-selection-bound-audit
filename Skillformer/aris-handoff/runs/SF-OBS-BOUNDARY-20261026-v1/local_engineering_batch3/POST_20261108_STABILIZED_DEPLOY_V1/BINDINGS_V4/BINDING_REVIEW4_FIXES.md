# Binding review 4 fixes (executor v5, BINDINGS_V4), 2026-11-08, Claude Opus 5.5

User instruction verbatim (2026-11-08 ~10:15 local): "继续修补，修补完之后交给codex复审".
Review 4: `API_BINDING_REVIEW_ATTEMPT4/RESPONSE_TEXT.md` (`ea8c2341…`), VERDICT BLOCK. Both blocking findings and the
non-blocking finding were verified as real (`BINDINGS_V3/BINDING_REVIEW4_VERIFICATION.md`). Executor v5
`execute_delegated_action_v5.py` (`04c0daaf…`) is v4 plus the changes below. The bindings change only in request
documents and texts.

Every claim below names the test case that shows it. Case names are the keys in
`BINDINGS_V4/EXECUTOR_V5_TEST_RESULT.json.txt`: 101 cases, PASS. Dry-walk cases are the keys in
`BINDINGS_V4/DRY_WALK_EXECUTOR_V5_RESULT.json.txt`: A–G, PASS.

## B1: an interrupt bypasses finalization

The class is any exception outside `Exception`: `BaseException`, including `KeyboardInterrupt` and `SystemExit`.

**Rule.** Whatever is raised while preparing, opening or running is recorded, then finalization runs. A `BaseException`
is re-raised only after finalization and the method record. Once open has been attempted, finalization decides from the
policy entry, as in v4.

Implementation:
- `Executor.step()` records an `INTERRUPTED` step for a `BaseException`, then re-raises it.
- `main()` catches `BaseException` around prepare, open and runner, notes `interrupted`, runs finalization (or `finish()`
  if open was never attempted), and then re-raises the interrupt.
- A second interrupt during finalization, for example one landing on the close subprocess itself, is recorded as
  `interrupted_finalization` and the method record is written. No step is retried, and the original interrupt is
  re-raised.
- The method record has `interrupted` and a new `gate_left_open` flag, true when the observed entry is still `OPEN_ONCE`.

Decision for the reviewer: when the interrupt lands on close itself, close is not retried. Retrying on an interrupt
would ignore the operator's Ctrl+C and break the no-retry rule. The state is recorded plainly
(`gate_left_open: true`, cases `gate_close_interrupt`, `gate_close_timeout`, `gate_close_2` and `gate_close_startup`), so
the user can decide.
If the reviewer judges that close must be attempted again in this one case, that is a design question for the user.

Tests:
- Gate fault matrix: every step (init, open, close, record-result) times 8 faults, 32 cases `gate_<step>_<fault>`.
  - Faults before the write: `2`, `timeout`, `startup`, `interrupt`.
  - Faults after the write: `commit_fail`, `commit_timeout`, `bad_audit`, `commit_interrupt`.
  - For each case the test asserts:
    - the exact subprocess call list;
    - the observed gate state: init absent or `LOCKED_NOT_STARTED`; open `LOCKED_NOT_STARTED` with no close, or re-locked
      to `NOT_RUN_NO_RETRY`; close `OPEN_ONCE` or `CLOSED_PENDING_RESULT`; record-result `CLOSED_PENDING_RESULT` or the
      committed `PASS`;
    - `gate_left_open` true only for close faults before its write;
    - for the interrupt faults, an `INTERRUPTED` step and the re-raised `KeyboardInterrupt`.
- Runner:
  - `runner_interrupt_then_close_and_result`: before its record directory, so close with execution not started and
    `NOT_RUN_NO_RETRY`.
  - `runner_interrupt_after_record_then_close_and_result`: close with execution started and `UNKNOWN_NO_RETRY`.
  - `runner_system_exit_after_record_then_close_and_result`: SystemExit re-raised.
  - `launch_runner_interrupt_occupancy_kept_unknown`.
- `rasdial_interrupt_no_gate`: an interrupt before any gate step.
- Real gate (dry walk):
  - F `F_interrupt_after_open_commit`: the real open commits, then KeyboardInterrupt. The real close records
    `NOT_RUN_NO_RETRY`, all authorizations are off, and the interrupt is re-raised.
  - G `G_interrupt_inside_runner_after_record_dir`: the real runner is interrupted at SSH Popen after creating its record
    directory. The real close records execution started and `UNKNOWN_NO_RETRY`, occupancy stays `LAUNCH_UNKNOWN`, and the
    interrupt is re-raised.

## B2: success is decided before the last record write

**Rule.** The success value is decided after every write, and the reported value always equals the exit status.

Implementation in `finish()`:
1. Write the last STEPS.json first.
2. Compute success, including any record write error.
3. Write the method record (`_write_method`).
4. If that write fails, set both the returned status and the printed `wrapper_success` to failure.

Tests:
- Every test run asserts `method["wrapper_success"] is (exit == 0)`, in the `run()` helper and in the dry walk.
- `only_finish_last_steps_write_fails_exit2`: only `finish()`'s own last STEPS.json write fails, after every earlier
  write succeeded. Result: exit 2 and `wrapper_success: false`, with one record write error.
- `method_record_write_failure_printed_false_exit2`: the method-record write fails. Result: exit 2, the printed record
  says `"wrapper_success": false` and never true, and no method record file exists.

## Non-blocking: the claimed fault matrix was larger than what was tested

The matrix above is now complete for all four gate steps: 32 cases, each a key in the result file. The v4 record's
overstatement is acknowledged. Unchanged from v4 and still tested: review checks (12 synthetic refusals, including a
`PASS。…` Chinese suffix; 3 real response files refused, namely attempts 3 and 4 and the Codex fix4 PASS that has no
request record; 4 accepted forms), probe checks (16), freshness at init, open and runner, VPN (4), policy prechecks
(3), stale clock, final checks (2), and a second invocation.

## Bindings V4

The plans are V3's byte for byte: upload `808e9b90…`; raw launch `8d6c25c3…` with `expires_at 2026-11-08T17:00:00Z`.
The launch must start by about 06:50Z server time; the clock record expires at 07:29Z. The request documents and fixed
approval texts name executor v5 and "the cross-family binding review", and add the user's 10:15 instruction verbatim.

## Known conservative outcome (v20 gate, unchanged)

After a launch is re-locked without running (C, D, F) or with an unknown result (B, G), the reviewed gate keeps
`remote_occupancy = LAUNCH_UNKNOWN`. That blocks further A4 launches until a separate user decision. The executor never
edits the policy.
