# Codex binding review 9 fixes (readback; executor v10, BINDINGS_V9), 2026-11-08, Claude Opus 5.5

User decision verbatim (2026-11-08 ~11:55 local): "修补后交 Codex".

**Review 9.** `CODEX_BINDING_REVIEW_ATTEMPT9/RESPONSE_TEXT.md` (`5c916e03…`): VERDICT BLOCK, 1 item, verified
(`CODEX_BINDING_REVIEW_ATTEMPT9/CLAUDE_VERIFICATION.md`).

**Executor v10.** `execute_delegated_action_v10.py` (`8228d17d…`) is v9 plus the fix below. Nothing else in v9 changed.

**Bindings.** `BINDINGS_V9/`: the plans equal the V7/V8 bytes; the texts name executor v10 and add the user's 11:55
instruction verbatim.

**Evidence.** Case names are keys in `BINDINGS_V9/EXECUTOR_V10_TEST_RESULT.json.txt` (174 cases, PASS) and
`BINDINGS_V9/DRY_WALK_EXECUTOR_V10_RESULT.json.txt` (A–H, R1–R6, PASS).

## B1: two runs could each reach init; an init that failed before committing could be tried again

### Rule

One init per entry, ever. The executor itself claims the entry exclusively, after every precheck and before the first init,
and keeps the claim whatever init does.

### Claim mechanics

- **Location:** `INIT_CLAIM.json` in the entry's attempt parent directory, `record_path(plan).parent`. For live use that is
  `A4_ACTIONS/<entry>/INIT_CLAIM.json`. The path is fixed by the v20 chain, so it does not depend on this executor's
  version or output root. It is the parent of the attempt directory, so the gate's own `ATTEMPT1` checks are unaffected.
- **When it is created:** exclusively (`new_file`, `xb`), after the final freshness check and immediately before init.
- **What it records:** entry, plan SHA, the run directory, the time and the policy SHA.
- **Early check:** an existing claim refuses a run right after the review check, before it claims any probe or VPN input
  and before any gate step.
- **Concurrent runs:** the exclusive create also refuses a run that passed the early check at the same moment as another.
- **Refusals before the claim** (probe, VPN, policy, approval, freshness) still leave nothing behind, so review 8's B1
  stays fixed.

### Tests

- `interleaved_second_run_never_reaches_gate_raw_readback` and `_upload`: run B starts inside run A's init, before A's
  init writes anything. B is refused at the claim with no gate call. A completes its whole chain (for the readback: init,
  open, runner, close, record-result, reconcile), and A's registered result stays (READBACK_PASS, target RELEASED).
- `exclusive_claim_create_refuses_concurrent_run`: the early check is passed (simulated) while another run's claim
  exists. The exclusive create refuses (`FileExistsError`) before any gate step.
- `failed_init_2_no_second_init`, `failed_init_timeout_…`, `failed_init_interrupt_…`, `failed_init_commit_fail_…`: after an
  init that did not commit (or committed and then failed), a later run with new inputs is refused at the claim, with no
  gate call.
- `second_invocation_refused_by_init_claim_first_untouched`: the case is renamed. A second run after a completed one is now
  refused at the claim (before, it was refused at the policy precheck). The first run's records are byte-identical.
- `busy_then_clear_raw_readback_one_gate_chain` and `_upload` still pass, and now also assert that the probe refusal left
  no claim.

### Dry walk with the real gate and runner

- **R5:** run B starts while run A is about to call the real init. B is refused at the claim with no gate step. A
  completes READBACK_PASS and the reconcile, and the target is RELEASED with COMPLETE; nothing overwrites it.
- **R6:** the init is reported failed before the real init runs, so nothing is committed. A later run with new inputs is
  refused at the claim. The readback entry stays absent and the occupancy stays LAUNCHED.

## Path lengths (correction)

My v9 record said the test paths were "about 228 characters". That number was the production path; Codex measured 243–244
in the test trees. Measured now over every file, with absolute paths and the 260-character limit:

| Where | Longest path |
| --- | --- |
| Test tree | 243 |
| Dry-walk tree | 244 |
| Production run record (`EXECUTION_V10\a4_raw_readback_20261108_v1\R…\POLICY_RECORD_RESULT_AUDIT_V1.json`) | 228 |
| Claim | 181 |
| Returned prefix curve (`A4_ACTIONS\…\ATTEMPT1\RETURNED\training\prefix\prefix_curve.json`) | 217 |

## Unchanged and still tested

- The reconcile state matrix (10 cases) and `target_state`.
- Readback outcomes (4).
- The occupancy precheck (3).
- Clock input (8).
- Everything from v7: gate matrix (32), interrupts, VPN binding, labels, review binding, probes, record writes, final
  checks.
- Dry walks A–H and R1–R4.

The live policy is unchanged (`c4427dbf…`).
