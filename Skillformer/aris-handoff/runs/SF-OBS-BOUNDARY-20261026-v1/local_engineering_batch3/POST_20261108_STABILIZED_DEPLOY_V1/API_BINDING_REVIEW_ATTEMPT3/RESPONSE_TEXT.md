VERDICT: BLOCK

The main review-2 fixes are present: ordinary runner failures proceed to finalization, failed close prevents record-result, and wrapper success requires successful steps plus the expected policy/summary state. I found no new mismatch in the visible training configuration.

Three execution-control gaps remain. The fixes can stay in the executor; none requires changing the deployed training bundle.

## BLOCKING

### B1 — An exception while recording the runner result can bypass mandatory close

**Location:** `execute_delegated_action_v3.py`, `main()`, `Executor.step()`

The runner call is outside the exception-handling region for finalization:

```python
ex.step("runner", ..., timeout=...)
try:
    return finalize(ex, ctx)
```

Although `step()` catches subprocess exceptions, its subsequent `self.persist()` is outside that catch. If writing `STEPS.json` raises an `OSError` after the runner returns, execution escapes without:

- attempting gate close;
- invoking finalization;
- writing `METHOD_RECORD_V1.json`.

The policy can therefore remain `OPEN_ONCE`, with authorization switches enabled, after a remote action has occurred. This contradicts the stated “close is always attempted after runner invocation” invariant. It is not merely an optional evidence-label failure.

A related gap exists for an uncertain **open** outcome: only `AUDIT_MISMATCH` triggers a close attempt. An open subprocess that commits its policy change and subsequently fails or times out returns `FAILED`, and the wrapper stops without examining whether it left the entry open.

**Suggested patch/checks:**
- Establish an exception-safe finalization region **before** invoking the runner. A logging exception must not prevent the local close attempt or turn the wrapper result into success.
- For a failed open, inspect the existing local policy/audit evidence. If it establishes that this attempt opened, attempt the existing gate close without invoking the runner. If closure cannot be established, record that unresolved state; do not fabricate an audit or edit the policy directly.
- Add tests for:
  - a one-time `STEPS.json` write failure immediately after runner return;
  - open writing its policy/audit and then returning nonzero or raising a timeout.

The current gate-failure stub returns failures **before** performing its policy writes, so those tests do not cover uncertain post-write outcomes.

### B2 — Review parsing can accept a review whose actual verdict is BLOCK

**Location:** `execute_delegated_action_v3.py`, `REVIEW_PASS` and `prepare()`

The executor searches the entire response for any matching PASS line:

```python
REVIEW_PASS.search(response_bytes)
```

Consequently, a response equivalent to:

```python
b"VERDICT: BLOCK\n\nPrevious review:\n    VERDICT: PASS\n"
```

is accepted. A fenced or indented quotation of an earlier PASS is sufficient. This does not require a malicious operator: the correct current review file can contain historical verdicts or examples.

The downstream check in `c.validate_approval()` uses the same search pattern, so it does not correct the false acceptance. The executor would then generate approval text asserting that the third review passed.

**Suggested patch/checks:**
- Enforce the requested response format: the first verdict line must be exactly `VERDICT: PASS`, rather than searching the body for PASS.
- Test a leading BLOCK followed by a quoted PASS, and reject `VERDICT: PASS/BLOCK`.
- Use the actual third binding-review response for these actions—not the supplied earlier Codex fix4 PASS, which explicitly says it does not unlock server actions.

This needs only a stricter local verdict check, not a new binding scheme.

### B3 — Probe freshness is checked before potentially lengthy preparation, not at remote-action start

**Location:** `execute_delegated_action_v3.py`, `check_probe()`, `prepare()`, `main()`

Probe age is checked once, before rasdial, approval preparation, gate init, and gate open. Those steps can take substantial time. There is no freshness check immediately before the runner, and the gate/runner do not enforce probe age.

For example, a probe aged 14 minutes passes. Another 90 seconds of successful local preparation still permits the remote action, now using a probe older than the required 15-minute limit. This is a minute-scale gap, not a millisecond race.

**Suggested patch/checks:**
- Recheck the saved probe completion time locally immediately before open and before runner invocation.
- If it expires after open, close with execution not started and record the refusal. Do not automatically obtain another probe or retry.
- Add a test that advances time during otherwise successful preparation and verifies that no runner invocation occurs.

## NON-BLOCKING

### Previously accepted N1 and N2 remain deferred

Nothing here changes their classification:

- **N1:** Optional failure-prefix validation permits one excess progress increment in the validation-commit failure branch.
- **N2:** Failure-record-only validation omits the stated log-reference format and trailing-byte constraints.

Keep the agreed offline rejudgment; do not modify the deployed bundle for these findings.

### The test stub misrepresents one close/result path

The stub always sets `CLOSED_PENDING_RESULT` on close. The real gate sets `NOT_RUN_NO_RETRY` when no runner record directory exists. Thus, some injected runner startup/early-failure assertions exercise a different state transition from production.

Align the stub with the real gate, especially when adding the lifecycle tests above.

## What is correct

- Close and record-result outcomes are checked on the normal recorded paths. A failed close prevents record-result.
- `finish()` does not allow a failed runner step to disappear behind a successful policy status.
- Final checks cover expected status, summary correspondence, launch occupancy, and the locked/hold-preserving state.
- Probe contents are actually parsed. Unknown same-account processes and same-account GPU activity are refused; launch requires **7,168 + 2,048 = 9,216 MiB** free.
- Exclusive probe claiming prevents ordinary reuse between the two actions.
- The dry-walk code now explicitly asserts upload PASS, launch LAUNCHED, unresolved occupancy after transport failure, and unchanged live-policy bytes.
- Visible configuration matches the request: `raw_waypoint`, **19,200 updates**, seed **1001**, learning rate **0.0003**, `q="full"`, `cuda:0`, a **7,168 MiB** cap, and `resume=false`.
- Task policy/request limits agree on **36,000 seconds** and **46,137,344 bytes**. The separate **110,100,480-byte** prefix-storage scope is explicitly approved.
- D0/V0 inputs and target manifests, disabled B access, task-specific result paths, and the provisional/non-confirmatory designation are retained.

## Review limitation

This was a static review; I did not run the supplied tests. The trainer and evaluator implementations are not included here. The bindings reference V0 target manifests, and the earlier review reports V0 ADE against V0 ground truth, but I cannot independently verify actual loss computation, evaluation cadence, target use, leakage prevention, or initialization of every RNG from this material alone.