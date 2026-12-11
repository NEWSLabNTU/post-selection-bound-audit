# Task C shared reservation semantics v1.3

This version fixes the H5 byte-domain mix-up without changing the ledger's
fail-closed write authorization. It was implemented and tested locally only.

## One sizing rule

`code/reservation_semantics_v1.py` is the only logical-limit to reservation
implementation:

`reservation_bytes = ceil(logical_limit_bytes / 4096) * 4096 + 65536`

Every value is an integer number of bytes. The result keeps
`logical_limit_bytes` and `reservation_bytes` in separate named fields. The
structured result is rejected if passed recursively as a logical limit.

D's gate-only recovery entry can either import
`reservation_for_logical_limit()` or execute:

```text
python code/reservation_semantics_v1.py --logical-limit-bytes 1073741824
```

The production entry exposes the same operation as `reserve-logical` for H5
stages. Raw `reserve --bytes` is rejected for H5 stages. The returned
`sizing.logical_limit_bytes` is passed to `LedgerBackedWriterSession.before_chunk()`;
the returned `sizing.reservation_bytes` is used only as the ledger reservation.

## Controller binding

`thin_batch_control.py` now requires live evidence to carry the sizing version,
logical limit, quantum, margin and claimed reservation. It recomputes the
reservation with the shared function and rejects a mismatch before its fresh
disk check. D must bind the v1.3 code and machine-plan hashes before batch 2.
A running older Python controller does not hot-reload this change.

No gate-only recovery, HELD close, production scheduler start, second batch,
full H5 conversion or training was run by Task C.

## Validation boundary

The existing `LedgerBackedWriterSession` integration and the controller sizing
path were exercised with an isolated synthetic ledger. The 1 GiB and 2 GiB
known values, aligned and unaligned rounding, the separated call chain and the
unchanged over-limit rejection all passed. A future formal H5 runner has an
explicit interface here but is not claimed as production-validated.
