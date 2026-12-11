VERDICT: BLOCK

This is a design-only review against the three frozen sources shown. I could not see common v26c, runner, accept v17, the policy writer v8, prepare v2c or supervisor v17, so points that depend on them are marked as such. The generic checks on loss, data split, metric and seeds do not apply to this package.

## What is correct

- **D1 is real.** `batch_controls` subtracts only `task_spec.json` and `continuation.json`, so `gates.json` fails the regex and raises "step-2 batch control names differ" before `base.write_files`. This matches the incident's stdout.
- **D2 is real.** `run()` maps every exception from `launch()` to LAUNCH_UNKNOWN with exit 0. Only the `proc.supported()` failure gives LAUNCH_REFUSED.
- **D3 is real.** The gate's LAUNCH_REFUSED-plus-proof branch sets RELEASED_NEVER_STARTED but queues "withdraw" only when `transport_started is False`. `launch_withdrawn` requires `launch_ssh_calls == 0`.
- **D4 follows.** Reconcile refuses any outcome outside RELEASE_OUTCOMES, and record-result cannot be repeated once `completed_action` is set.
- **The 2.1 exemption set is correct and minimal.** The pairing check on the remaining names is unchanged, and `readback` already collects every name in `config["files"]`.
- **The pre-write split is sound.** Nothing before `base.write_files` writes the root or spawns a process, and `preflight_nonstart` gives no proof when the root exists.
- **The recovery tool's three error strings are right.** In v18 each is raised only at the `batch_controls` call or the size check directly after it, both before `write_files`.
- **The recovery evidence is sufficient in principle.** A pre-write error plus a `task_root_absent` readback proves non-start; the probe is redundant but harmless.
- **The withdrawal rule is narrow as stated.** It goes through `_write`, so the Q-lock freeze still applies.

## BLOCKING

**B1. Ledger v2f does not say how it coexists with the existing ledger folder and the frozen v2 readers.** Three facts in `attempt_ledger_v2.py` force a decision the design does not make:

- **Owner record.** `_check_owner` requires LEDGER_OWNER.json to equal the bytes naming `"attempt_ledger_v2"`. If v2f renames LEDGER_VERSION, it refuses `LEDGER_S2/b99548f5`. If it keeps the name, say so.
- **Frozen readers.** `_check_transition` refuses any event outside EVENTS. After the first `launch_refused_withdrawn`, every module still importing `attempt_ledger_v2` fails on `state()` for those six rows.
  - The cascade in 2.3 lists common, gate, runner, accept, accept_evidence, executor and bindings.
  - It does not list prepare_step2_v2c (which test 1 and section 3 use) or the other history readers the v2 docstring names (build_u_inputs/compute_u, the q-lock registry, continuation records).
  - Enumerate every importer on the batch-E path and state which move to v2f.
- **Where the proof SHA lives.** `TRANSITION_KEYS` is an exact-set check, and the existing t0/t1 files have no proof key. The simplest option is to put the summary SHA, which already contains the proof, in `action_record_sha256` and add no key.

**B2. The recovery tool's policy write and the "row is launchable again" result are unspecified and untested end to end.**

- **Writer mode.** "Through the reviewed policy writer path" names no mode. None of the gate's five modes can make this change: record-result is closed by `completed_action`, and reconcile refuses UNRESOLVED.
- **Post-recovery entry.** State the exact entry after recovery. Status LAUNCH_UNKNOWN with occupancy RELEASED_NEVER_STARTED is a combination no current code produces. Confirm writer v8 permits it and that `c.conflict`, `c.dependencies` and `check_readback_sequence` read it as released.
- **Attempt id.** Section 2.2 says the id is never reused. The gate docstring says admission requires "attempt id = next". A withdrawn attempt leaves no history entry, and `register_launch` checks only `history["attempts"]`, so b2 may be required to reuse `s2_k1_<row>`. State which holds.
- **Missing test.** On copies, run the recovery and then the gate v26f refused-withdraw path. A generated b2-shaped launch must then pass init and open (conflict plus `check_ledger_admission`) and `register_launch`. Tests 3 to 5 stop before this, and it is the purpose of D3/D4.

**B3. Test 1 stubs the whole supervisor, repeating the gap that hid D1.** The incident's own diagnosis is that real code ran on a synthetic control set and stopped at a boundary. Supervisor v17 is unchanged, and nothing here shows it has ever read a task root containing `gates.json`. A failure there happens after the write: the root exists, no proof is possible, and the attempt is consumed. Either cite an existing record where the real supervisor v17 consumed a batch-E control set, or extend test 1 so it runs on CPU through its control validation and writes RUNNING itself.

## NON-BLOCKING

1. **Section 6 scope.** The delegation pre-approves freezing 2e only, and gate v26f applies the new rule automatically to every later launch. Ask the user one question covering the 2f freeze, the rule and the b1 run. Nothing can proceed before then anyway.
2. **Resumability.** If a ledger step fails after the policy write, neither the gate nor the tool can finish the remaining rows. Let the tool accept an already-released entry with the same recovery record and withdraw what is still pending.
3. **Recovery refusals to add.**
   - A readback whose target is not this launch.
   - Any recorded readback of this launch with a different outcome; check all of them, not one.
   - A policy entry not at LAUNCH_UNKNOWN / `terminal_by_readback` None.
   - A launch whose bundle is not frozen remote v18, since the string list is v18-specific.
4. **Record verification.** Re-verify the launch and readback records with the chain's own `runner.record_result`, as reconcile does, not a new parser.
5. **Test 2 addition.** Add a pre-write refusal with the task root already present: LAUNCH_REFUSED, no proof, no release.
6. **Test 1 addition.** Add a payload with all four EXTRA controls, to cover the Q2 shape and META_CAP.
7. **Proof label.** The reused proof says phase "PIDFD_PREFLIGHT" although `launch()` was entered. Either accept the label knowingly or note that a new phase makes accept v17f more than a name swap.
8. **Gate condition.** The new gate branch should also require `ledger_launch_registered is True`.
9. **Uncovered pre-write refusal.** `run()`'s "transport authorization window insufficient" check sits outside all handlers and is not covered by 2.1.
10. **Probe.** State that the tool takes a probe record as input and makes no SSH call itself.
11. **Line numbers.** The design says line 170 and the incident says 171.

The model name below is the one the requester supplied; the API response's model field is the authoritative record of what served this review.

REVIEWER_MODEL: claude-fable-5-2