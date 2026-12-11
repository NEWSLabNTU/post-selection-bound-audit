# Codex binding review 8 fixes (readback; executor v9, BINDINGS_V8), 2026-11-08, Claude Opus 5.5

User decision verbatim (2026-11-08 ~11:45 local): "修补后交 Codex".

Review 8 is `CODEX_BINDING_REVIEW_ATTEMPT8/RESPONSE_TEXT.md` (`6883e82f…`): VERDICT BLOCK, 2 items, both verified
(`CODEX_BINDING_REVIEW_ATTEMPT8/CLAUDE_VERIFICATION.md`).

Executor v9 `execute_delegated_action_v9.py` (`2cabc953…`) is v8 plus the two fixes below; everything else in v8 is
unchanged.

Bindings `BINDINGS_V8/`: the plans equal the V7 bytes. The texts name executor v9 and add the user's 11:45 instruction
verbatim.

Case names refer to keys in `BINDINGS_V8/EXECUTOR_V9_TEST_RESULT.json.txt` (167 cases, PASS) and in
`BINDINGS_V8/DRY_WALK_EXECUTOR_V9_RESULT.json.txt` (A–H, R1–R4, PASS).

## B1: a refusal before any gate step blocked later runs

**Rule.** Only gate state and exclusive input claims gate re-execution. Records never do.

Each invocation writes to a new exclusive run directory `<out>/<entry>/R<UTC to ms>_<4 hex>/`. Earlier runs' records are
never touched. One-shot execution is unchanged:
- An entry already in the policy is refused before init, and the gate refuses a second init.
- Probe and VPN checks are claimed exclusively by one run.

Tests:
- `busy_then_clear_raw_readback_one_gate_chain` and `busy_then_clear_upload_one_gate_chain`: a probe that sees a
  watchdog process is refused with no gate call and no policy change. A later run with a new clear probe and VPN check goes
  through exactly one gate chain (for the readback: init, open, runner, close, record-result, reconcile).
- `second_invocation_refused_by_policy_first_untouched`: after a completed run, a second run gets a new directory, is
  refused before any process ("entry already present"), and the first run's records are byte-identical.
- Dry walk R4 does the same with the real gate and runner.

The directory name is kept short because Windows paths here are limited to 260 characters, and a first, longer name
failed an audit write in the test tree. The longest test path is now about 228 characters; production paths are shorter.

## B2: after reconcile committed, the method record contradicted the policy

**Rule.** After any gate step, the state reported is read from the policy for every entry that step writes, never from
its exit status. For the readback that includes the target entry.

- Every method record of a readback carries `target_state`, read from the policy: occupancy, status, lock and
  `terminal_by_readback`.
- Once reconcile was invoked, every method record carries `reconcile_state`, decided from the reconcile audit and the
  current policy bytes:
  - `NOT_COMMITTED`: no audit whose after-SHA equals the policy, the policy still equals the last chained SHA, and the
    target is untouched and active;
  - `COMMITTED_RELEASED`: the audit's after-SHA equals the policy, the target is RELEASED, and `terminal_by_readback`
    names this readback;
  - `COMMITTED_RUNNING_BY_READBACK`;
  - `UNVERIFIABLE`: anything else, including an unreadable policy.
- `reconcile_invoked` is set before the subprocess starts, and reconcile is never invoked a second time.
- The refusal message states the observed state.

Tests (`readback_reconcile_<fault>_<outcome>`):
- before any write — `2`, `timeout`, `startup`, `interrupt`: `NOT_COMMITTED`;
- `unreadable` (policy corrupted): `UNVERIFIABLE`, `target_state` unreadable;
- after the write — `commit_fail`, `commit_timeout`, `bad_audit`, `commit_interrupt`: `COMMITTED_RELEASED`;
- `commit_fail` with a running outcome: `COMMITTED_RUNNING_BY_READBACK`.

Each case also asserts:
- `target_state` equals the policy's target entry;
- the wrapper failed;
- reconcile was called once;
- interrupts are re-raised.

Dry walk R3, with the real gate: the real reconcile commits, the wrapper is told exit 2, and the method record reads
`COMMITTED_RELEASED` with target RELEASED / COMPLETE, equal to the policy.

## Unchanged and still tested

- **Readback cases:** COMPLETE, FAILED, RUNNING_BY_READBACK, READBACK_FAILED, the occupancy precheck (3 cases), approval
  scopes.
- **Clock input:** 8 cases.
- **Everything from v7:** the 32-case gate matrix, interrupts, VPN binding, labels, review binding, probes, record writes,
  final checks.
- **Dry walks A–H, R1 and R2.**

The live policy is unchanged (`c4427dbf…`).
