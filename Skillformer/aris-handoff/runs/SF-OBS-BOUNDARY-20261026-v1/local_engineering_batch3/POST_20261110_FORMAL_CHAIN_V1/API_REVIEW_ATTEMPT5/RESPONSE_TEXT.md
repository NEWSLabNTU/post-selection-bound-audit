VERDICT: BLOCK
REVIEWED_REQUEST_SHA256: 97a31460b3362f00a8c3b137a764ade443769a467f707d0b5270622d8108b594

The `certified_view` logic and the BATCH_LIVE2 spec are correct as far as the supplied files show. I am blocking on two gaps in the evidence around them, both of which should be quick to close. I ran nothing and recomputed no SHA; the pinned executor, gate v24, runner v24, common v23, `original_certification_v1.py`, the readback plans, the manifest and the task files were not supplied.

## BLOCKING

**1. The common v24 I was given is not the file the spec pins.**
- The supplied `a4_action_common_v24.py` has SHA `532eae8f…`. The spec's `code` and `chain_sha256`, and the `chain_sha256` of both supplied plans, pin `8e31bcd5…`.
- The difference looks material, not cosmetic. In the supplied text, `chain_pins()` hashes `a4_action_wire_v3.py` from v23's `SHARED` folder. That folder is `POST_20261106_SHARED_GPU_V1` (the v7 chain pins match its inventory entries), and its wire is `c793d9f3…` in the spec's own inventory.
- The spec and both plans pin `b1286507…` for the wire, which is the `RERUN_V1_241` copy. The supplied code cannot produce that pin.
- If v23 defines `SHARED` differently from what I infer, the wire point falls away, but the SHA difference remains.
- So either the on-disk file is not `8e31bcd5…`, and `check_batch_spec` and `validate_plan` refuse everything, or I reviewed another variant and the `certified_view` in the pinned file is unreviewed.
- To close: send the `RERUN_V1_241` file whose SHA is `8e31bcd5…`, or a diff of the supplied text against it, and say where `532eae8f…` lives.

**2. Nothing shows the fix working on the ledger state that failed.**
- The evidence given is 13/13 and 7/7, the same counts reported before the live refusal. The package does not say that any case now uses a policy with the original task LAUNCHED and certified.
- The live attempt stopped at the first failing check. The rest of `policy_precheck`, gate init, gate open and the runner have never run against the live ledger.
- `v23.conflict` and `policy_precheck` were not supplied, so I cannot confirm by reading that the original task's occupancy is the only thing they take from the original rows. `certified_view` leaves the original readback row untouched.
- This addendum is already the second patch for the same kind of miss, so the remaining checks need to be shown passing, not assumed.
- To close: run item 1's upload on a copy of the live policy (not the synthetic PASS fixture) through executor prepare, gate init, gate open and runner to the injected SSH Popen. Then run launch and readback1 on that copy with the upload's PASS written in.
- Also run the negative case: with the certification removed from the same copy, both the executor precheck and `conflict` must still refuse.
- Why it matters: another precheck refusal costs two more slots and another user authorization. A refusal after gate open could be worse, because in the supplied common v24 I see only `ATTEMPT1` for `a4_dr_bundle` and no retry path, and the launch needs that entry's PASS.

## What I checked and found correct

- **`certified_view`.** It matches the addendum: it changes only the original task's row, only when that row is in ACTIVE and `light_check(policy)` holds, and returns a copy. Otherwise it returns the policy itself, and the real policy is never mutated.
- **`conflict`.** It is `v23.conflict(certified_view(policy), plan)`, as stated.
- **Real-policy reads are preserved.** `ledger_view`, `check_reservation`, `check_readback_sequence`, `readback_target` and `dependencies` still read the real policy. The manifest's view SHA therefore stays valid, and a rerun's own occupancy is unaffected.
- **Executor swap.** The last swap in `derive_executor_v14.py` asserts a single occurrence and changes only how the `active` set is built.
- **Roster.** Items and exclusions match STATE1, and the first item equals NEXT_ATTEMPT(qraw1002, 1).
- **Limits and fixed fields.** 72660 = 57600 + 660 + 14400. W, limits, expiry, window pin, records and validity are internally consistent and match the draft.
- **Plans.** The request record's six SHAs equal the supplied file SHAs and the draft. Both plans carry the spec's `chain_sha256`, and the launch plan's entry, root, stage and limits agree with the spec.
- **Draft.** The item lines, exclusion lines, validity sentence, five scope strings and storage line match the strings the code requires.

## NON-BLOCKING

1. **Bundle count.** I count 43 entries in `bundle_files`, which matches the code's rule (43 originals with two replaced). The earlier review said 44; confirm that was a miscount and not a dropped file.
2. **Wrapper signature.** `conflict` now takes exactly `(policy, plan)`. Confirm no gate or runner call site passes anything else to it.
3. **Pre-approval deadline.** If the approval rests on v5.3, `requested_at_utc` must be no later than 2026-11-12T16:13:00Z, or `check_batch_approval` refuses.
4. **Draft finalization.** The draft still lacks the two review SHAs and the single reply instruction ("批准方式：").
5. **Timing.** The earlier rules still apply: no launch start after about 2026-11-12T19:30Z local, and the GPU1 28 h question. After the lost time the window probably fits one full-length item; the draft should say so.
6. **Earlier checks not shown as closed.** These are the inventory test on the final tree, the v17r and v15 imports against the 43 bundled files, and the role stores and codec task on 241.