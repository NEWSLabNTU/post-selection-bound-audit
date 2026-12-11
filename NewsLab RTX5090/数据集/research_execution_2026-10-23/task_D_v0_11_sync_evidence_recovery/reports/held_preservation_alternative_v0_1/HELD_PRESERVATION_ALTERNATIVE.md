# First-batch gate-only recovery while preserving the old HELD reservation

## Decision summary

The existing ledger can accept new, independent reservations while token
`973eb53b534e4845af2ae608751484f2` remains `HELD`. The old reservation must
remain exactly `HELD`, `actual_written_bytes=0`, and
`reserved_bytes=1073741824`; it continues to consume the full 1 GiB in both the
AutoBot stage budget and the disk in-flight calculation.

This alternative does **not** require a server schema or server-code upgrade.
It does require:

- restarting the previously validated C v1.2 scheduler unchanged on the same
  production config/ledger;
- a narrowly modified D gate-only controller and a new bound plan/approval;
  and
- explicit user approval to proceed without closing the old HELD token.

Nothing was executed as part of this assessment.

## 1. Can the ledger reserve alongside an existing HELD?

Yes. `reserve()` has no global "no unsettled reservation" condition. It checks
only the requested stage cap and disk reserve, then inserts a new `ACTIVE`
reservation with a new random token.

Both `ACTIVE` and `HELD` are counted:

- stage accounting sums `reserved_bytes` for states `ACTIVE` and `HELD`;
- disk accounting sums `max(reserved_bytes-actual_written_bytes, 0)` for the
  same two states.

Therefore the old 1 GiB is not forgiven or misreported as written. A new
AutoBot reservation of 1,073,807,360 bytes would be evaluated *in addition* to
the old 1,073,741,824-byte HELD. Based on the last recorded status, the AutoBot
stage projection would be approximately 7,586,050,048 bytes including
committed bytes and fixed overhead, far below the 1.1 TB cap. Disk admission
must still use fresh `df` at execution time.

## 2. What currently blocks this path?

### Ledger scheduler

The scheduler does not block it. New independent `reserve` calls remain legal
if budget and disk gates pass.

### Original first-batch controller

`run_first_batch.py` line 53-54 rejects any reservation in its unsettled set.
Its literal state name is `RESERVED`, while the ledger uses `ACTIVE`; however it
also rejects `HELD`, so the existing token blocks that original controller.
That controller is not suitable for recovery in any event because it starts at
scene conversion and refuses the already-existing scene output.

### Current gate-only recovery controller

`run_gate_only_recovery.py` deliberately allows exactly the known HELD and
rejects any other unsettled reservation, but then unconditionally calls
`client.close_held(...)` before creating new model reservations. That explicit
close step is the immediate blocker. It is D-controller logic, not a server
restriction.

## 3. Minimal first-batch-only path

Use a new D gate-only recovery version with no scene conversion and no later
batch continuation:

1. Restart the exact previously validated C v1.2 scheduler against the current
   production config and ledger; verify DB/WAL/SHM/socket have that one writer
   and the canonical business rows are unchanged. This is a restart, not an
   upgrade.
2. Bind a one-token read-only exception in the new plan and approval containing
   the exact old token, task ID, stage, component, output root, state `HELD`,
   actual 0, reserved 1 GiB, and the already recorded event-chain evidence.
3. At controller start, fetch status and require:
   - that exact row matches every bound field;
   - the old output root remains absent;
   - no other pre-existing `ACTIVE` or `HELD` reservation exists; and
   - the committed 1,416-scene artifact, batch index, production manifest,
     frozen 8-anchor/292-target sample, and their hashes still match.
4. Do not call `close_held`, `extend`, `authorize_write`, `commit`, or `hold` on
   the old token.
5. For each model, serially create a new task, token, and absent output root.
   Suggested identities are versioned recovery IDs, not reuse of either the old
   task or output path.
6. Use the already reviewed shared client-side capacity function:
   - AutoBot logical limit 1 GiB -> reservation 1,073,807,360 bytes;
   - Wayformer logical limit 2 GiB -> reservation 2,147,549,184 bytes.
   Pass only the logical limit to the writer adapter.
7. Run AutoBot first. Reserve Wayformer only after AutoBot commits and passes,
   limiting additional HELD exposure if AutoBot fails. Reuse the 1,416 scenes;
   check the frozen 8 anchors, 292 target triples/model, and 8 ego mappings.
8. Write the final gate result and exit with continuation false. Do not start
   batch 0002, full H5 generation, or training.

The controller change is limited to replacing its mandatory close step with
the exact read-only exception assertion and changing recovery IDs/output roots.
The existing v1.2 RPCs and schema are sufficient. C v1.3's shared reservation
module can remain a client-side dependency because it ultimately calls the
ordinary v1.2 `reserve` RPC.

## 4. Can the old HELD token write again?

Not through the existing ledger API. `extend`, `authorize_write`, `commit`, and
`hold` all call `_reservation(token, active_only=True)`. `_reservation` rejects
every non-`ACTIVE` state with `STATE_REJECTED: reservation is not ACTIVE:
HELD`. There is no reactivation transition.

The close RPC remains a separate operation for HELD records, so the new
controller must not call it. As before, ledger state cannot prevent a process
from bypassing the ledger and writing directly to the filesystem; preserving
the token does not strengthen that external boundary.

## 5. Required authorization and risks

### New authorization required

The prior approval required closing the zero-write HELD before gate recovery.
Proceeding while it remains HELD changes that ordered safety condition. The
user must explicitly approve:

- preserving this exact old HELD indefinitely at actual 0 and full 1 GiB
  budget charge;
- restarting unchanged C v1.2 rather than upgrading the server;
- deploying the new D gate-only plan/controller with the single-token
  read-only exception; and
- creating only the two new first-batch sample-gate reservations/outputs.

### Residual risks

- The 1 GiB remains stranded and reduces AutoBot and disk headroom.
- Any future generic controller that rejects all HELD reservations will still
  fail until it gains an equally explicit policy or the token is safely closed.
  This proposal does not solve later-batch governance.
- A new gate failure can create another HELD. Serial reservation minimizes the
  blast radius but cannot eliminate it.
- The ledger prevents reuse of the HELD token for normal writes, but does not
  prove that no direct filesystem writer exists.
- New output-root uniqueness is enforced by D's preflight, not by `reserve()`;
  therefore exact absent-path checks and versioned roots are mandatory.

## Recommendation

For the already authorized first-batch gate only, this is materially smaller
than another close-interface revision: use unchanged v1.2 server code, retain
the old 1 GiB HELD as a fully counted tombstone-like state, and modify only D's
bound recovery controller. Do not generalize the exception to later batches.

