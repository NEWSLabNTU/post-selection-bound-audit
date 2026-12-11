# Codex binding review attempt 8 (readback; `RESPONSE_TEXT.md` `6883e82f…`): VERDICT BLOCK, checked by Claude (2026-11-08)

Reviewer: Codex (OpenAI GPT family), a known cross-family review run in an existing session (not fresh). The author does
not change the verdict. Nothing was executed on the server; the training is still running; live policy `c4427dbf…`.

Codex confirmed four things: the readback binding (only status and the target pin changed), the clock binding, the
occupancy precheck with the normal reconcile path, and the probe's ability to stop while task processes are visible.

- **B1 (true).** `execute_delegated_action_v8.py` line 438 creates `EXECUTION_V8/<entry>` exclusively before any check.
  A probe refusal while the raw task still runs therefore blocks the same entry point for good: after the task ends, a new
  clear probe and VPN check still hit `FileExistsError`. This matters for the readback in particular, because "is it done
  yet" is exactly the situation the probe exists to catch. Safety does not need the exclusive directory: one-shot
  execution is enforced by the gate (entry present, attempts) and by the probe and VPN claims.
- **B2 (true).** On a failed or non-chaining reconcile (line 686) the executor writes "target occupancy unresolved" from the
  exit status, and `report()` and `observe()` read only the readback entry. The policy writer replaces the policy after
  writing the audit, so a reconcile can commit and then fail. In that case the method record contradicts the policy
  (RELEASED with COMPLETE) and has no `target_state`. This is the same rule as for close: decide from the policy, not from
  exit codes. It was applied to the actor's own entry but not to the target entry that reconcile writes.

Why the self-review missed them: the "decide from the policy" rule was applied only to the entry the action owns, and the
"second invocation stops" rule was written for the case after init, not for a refusal before any gate step.

Per the ARIS rule, preparation stops here and the user decides. Training continues; nothing on the server is affected.
