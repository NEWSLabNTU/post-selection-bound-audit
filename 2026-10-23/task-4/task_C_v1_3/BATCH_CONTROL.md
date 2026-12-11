# Batch-control reservation evidence v1.3

`admit_next` requires these reservation fields in addition to the existing
fresh df and zero-in-flight evidence:

- `reservation_sizing_version`: `task-c-logical-reservation-v1`
- `next_logical_limit_bytes`: integer logical upper bound
- `allocation_quantum_bytes`: integer bytes; production value 4096
- `artifact_margin_bytes`: integer bytes; production value 65536
- `next_reservation_bytes`: independently recorded ledger reservation

The controller computes the last field from the preceding four. It never uses
`next_reservation_bytes` as a logical input. Missing fields, a version mismatch
or a byte mismatch fail closed. The disk rule uses the recomputed reservation.

All prior v1.2 rules remain: one batch-control writer, exact hash binding,
separate commit/gate state, one charge per batch, no replay except identical
`COMMITTED/PASS`, zero in-flight at a batch boundary, fresh df, and one-use PASS.
