# Raw replay after-the-fact cleanup reconciliation

Status **design and policy-copy preview only**. Real application requires Claude PASS on the exact candidate and separate user approval.

## Case and evidence

| Record | Value |
| --- | --- |
| Target | `a4_raw_replay_task_20261107_v2` ATTEMPT1 |
| Registered marker | `a4_raw_replay_task_20261107_v2:1:92024cd4a67cd86ad1415afd19201556` |
| Launch acceptance SHA-256 | `c2abd92f1ff1f91657ce32b13b72ac31d3fb343efcea6544a74a1bd6844fd551` |
| ATTEMPT2 final plan SHA-256 | `1adae4582bdec51666835a392066b9c80b5a3044d62869ce4c6e7de12c26303f` |
| ATTEMPT2 acceptance SHA-256 | `bb112ea9442a5b3863fc7601c1b846b27b07e98fdd5d5f26c677998f6d6b3591` |
| ATTEMPT2 wire SHA-256 | `620a9e9efac2ca004fc77865a5f07af5ff3c75fa7c5fc52e4481f0bd7678b35b` |
| Wire findings | Transport `READBACK_PASS`, task `UNRESOLVED`, supervisor `CLEANUP_UNVERIFIED`, terminal receipt absent |
| Worker stdout SHA-256 | `77bac8d4a958762414a9e8b5d87f75e0dfca3b63ee4f972609fffd2bf08753b0` |
| `replay/diag.json` SHA-256 | `31ee0fe781e556168a4f5651a5259700ef5cd3628c07463d890438949a68fc80` |
| `replay/steps.jsonl` SHA-256 | `274b0f4517b2467fb2f0ea42cd4d537801ff14cbe4311da7089bdaf0c46adde4` |

The supervisor stored six censuses with unknown counts 25, 28, 79, 20, 28 and 42, then wrote `CLEANUP_UNVERIFIED`. Its existing evidence does not identify those processes individually. The watchdog later recorded `CLEARED` at 13:05:11 Taipei. The ATTEMPT2 independent scan occurred after that and recorded zero matches, unreadable and unknown.

## Exact decision rule

Start from the locked registered launch with `remote_occupancy=LAUNCHED` and the locked ATTEMPT2 `READBACK_PASS` registration. Authenticate the pinned launch and readback acceptances, original readback plan, close/result audits, runner summary, wire bytes and saved returned bytes using the existing v13 validator. The raw worker output and both replay files must come from that one saved readback. Require all three conditions:

1. The bound watchdog receipt says `CLEARED` and was written within the original hard budget and before ATTEMPT2. Its final scan has no matching instance except the bound watchdog itself and no unreadable or unknown processes.
2. ATTEMPT2's separate scan has exactly zero matches, zero unreadable and zero unknown. Use the census in the authenticated wire.
3. The returned worker stdout says `REPLAY_COMPLETE`. Its exact two replay SHA entries must equal the SHA-256 of the returned files and the saved acceptance pins. Byte caps and allowed names are rechecked by v13.

If any condition fails, preserve the registration and occupancy. If all hold, the proposed two-field policy diff changes the target's `remote_occupancy` from `LAUNCHED` to `RELEASED` and adds `cleanup_reconciled_by_evidence`. The added field carries exact proof pins, the preserved outcome `UNRESOLVED`, and false values for hold release, U eligibility and output_only unlock. Leave the target's registered launch status, the readback row, original supervisor/watchdog records, and all other policy rows intact. Do not synthesize `terminal_by_readback`, `result.json` or a training-success outcome. `read2-final-20261105-hold` stays in force.

## Application boundary

`a4_raw_replay_cleanup_reconcile_v1.py` can only apply the two-field edit to a policy copy under this delivery's `test-evidence`. It refuses the actual policy path. After Claude reviews the implementation and the copied-policy diff, obtain a separate user approval naming the target, proof and proposed fields. A subsequent local execution must bind that approval and review SHA and the exact current policy SHA, serialize with the live policy writers, create an exclusive before snapshot and audit, revalidate the evidence, and verify the two-field diff and full lock after an atomic replace. Any unexpected change stops application. There is no network step.
