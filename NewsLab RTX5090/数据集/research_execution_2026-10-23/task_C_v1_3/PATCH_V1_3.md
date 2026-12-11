# v1.3 patch: shared H5 reservation sizing

Root cause confirmed from D's diagnosis and frozen call chain: a ledger
reservation of 1 GiB was passed as the writer's logical next-write limit. The
writer correctly added its 64 KiB margin and the ledger correctly rejected the
resulting 64 KiB excess.

Changes:

1. Added `reservation_semantics_v1.py`, the sole sizing implementation.
2. Replaced the private writer arithmetic with the shared function.
3. Added `production_entry.py reserve-logical` and rejected raw H5 reservations.
4. Added `reserve_h5_logical()` for D's gate-only recovery entry.
5. Made `thin_batch_control.py` recompute and verify logical/reserved evidence.
6. Updated the machine-plan template/schema so D must rebind v1.3 hashes.
7. Added two isolated local synthetic tests; no production or server state was used.

The ledger's `authorize_write` inequality and extension-required behavior were
not weakened. Recovery orchestration and future formal H5 runner execution
remain owned by D and are not claimed as validated here.
