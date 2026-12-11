VERDICT: PASS
REVIEWED_REQUEST_SHA256: 97a31460b3362f00a8c3b137a764ade443769a467f707d0b5270622d8108b594

Both round-1 blockers are closed on the evidence supplied. I ran nothing and recomputed no SHA. The executor, gate v24, runner v24, common v7, `original_certification_v1.py`, `batch_call_v1.py` and `amended_state_v1.py` were not supplied, so for those I rely on the walk results.

## BLOCKING

None.

**How B1 closed (wrong file reviewed)**
- The supplied common v24 is labelled `8e31bcd5…`, the SHA that the spec and plans pin.
- Its `chain_pins()` hashes the wire from `HERE`, and `REVIEWED_REPLACEMENTS` gives that wire as `b1286507…`. That matches the spec and both plans, so the round-1 wire contradiction is gone.
- `certified_view` in this file matches the addendum. It changes only the original task's row, only when that row is in `ACTIVE` and `light_check(policy)` holds, and it returns a copy; otherwise it returns the policy itself.
- `conflict` is `v23.conflict(certified_view(policy), plan)`. With v23 now supplied, I can confirm it passes the same view on to `previous.conflict` (v7).
- From other rows, `v23.conflict` reads only `remote_occupancy`, plus `status` for the legacy raw entry. Changing only the occupancy in the view is therefore sufficient for v23's own loop.
- The last swap in `derive_executor_v14.py` asserts a single occurrence and changes only how `active` is built.
- `ledger_view`, `check_reservation`, `check_readback_sequence`, `readback_target` and `dependencies` still read the real policy.

**How B2 closed (fix not shown on the failing ledger state)**
- Upload, launch and readback1 on copies of the live policy each passed `policy_precheck` and reached the runner with exactly one action SSH.
- The runner needs the entry in `OPEN_ONCE`, so gate init and open must have succeeded on that ledger state.
- The launch walk reaching the runner also suggests the role-store and codec-1 records pass through `site_rebase`. This assumes the gate or runner calls `dependencies`.
- A wrong call signature for `conflict` in gate or runner would have stopped the walks before the SSH (round-1 note 2).
- Negative case: `conflict` refuses without the certification and accepts with it. The precheck active set is `["a4_diagb_task_1109"]` without it and `[]` with it.

The generic checklist items on loss, data split, metrics and seeds do not apply to this change. The limits and W logic in this file are consistent with what round 1 checked.

## NON-BLOCKING

1. **Success path after SSH is not walked on the live-ledger state.** The stub exits 255 in all three walks, so the PASS / LAUNCHED / READBACK_PASS writes, `reconcile`, and a passing `final_check` ran only on synthetic fixtures. I have no evidence that these steps read other rows' occupancy. A refusal there would be costly, though, because `a4_dr_bundle` has only `ATTEMPT1`. I recommend rerunning the three walks with the success stub from `walk_rerun_v3` before item 1 goes live.

2. **The walk summaries do not show gate exit codes.** Every child step appears as `EXITED`, and `final_check` is `REFUSED` as expected after a 255. Init and open are covered by the inference above; close and record-result are not. Please confirm from the execution records that both exited 0 and that the copies' entries ended in a recorded failure state, not `OPEN_ONCE` or `CLOSED_PENDING_RESULT`.

3. **The executor's negative run stopped at `batch_calls`, before the precheck.** I accept the active-set evidence, since a non-empty set is exactly what refused the live attempt. A rerun with slots present would show the refusal at `policy_precheck` itself.

4. **The injected original classification.** Please state how it was fed to the executor, gate child and runner, and confirm that channel is refused when the policy is the live one. On the live path the executor's launch precheck must call the real classifier.

5. **Live slot state.** The two used slots were archived by hand, and the code change list does not touch `batch_call_v1`. Before starting, confirm that the live `BATCH_CALLS` ledger shows item 1's upload probe and clock slots as unused. A refusal there costs no SSH, only a round.

6. **Timing and draft (carried from round 1).**
   - If the approval rests on v5.3, `requested_at_utc` must be no later than 2026-11-12T16:13:00Z.
   - The draft needs this response's SHA, the request-record SHA and the single "批准方式：" instruction.
   - The launch walk presumably passed the window check at walk time. If so, recheck just before going live that the window still covers a full-length launch.

7. **Inventory (carried from round 1).** The inventory test on the final tree is still not shown. In particular, if the original-site classifier process imports `RERUN_V1`'s common v24 (`532eae8f…`), that file is not in `BATCH_DEPENDENCIES`.

8. **Cosmetic.** The `expected_bundle_shas` docstring names two replacements, but `REPLACED` now has three, with the wire replaced under the same name. The count of 43 is unaffected.