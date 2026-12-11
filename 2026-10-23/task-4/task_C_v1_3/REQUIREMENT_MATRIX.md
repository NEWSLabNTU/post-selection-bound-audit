# v1.3 requirement matrix

| Requirement | Implementation | Isolated evidence |
|---|---|---|
| One shared function | `code/reservation_semantics_v1.py` | case 01 and case 02 PASS |
| Integer 4 KiB rounding plus 64 KiB | `reservation_for_logical_limit` | aligned, unaligned, 1 GiB and 2 GiB assertions |
| No recursive margin | structured result rejection and separate named fields | recursive input and old-bug reproduction rejected |
| Main-controller integration | `thin_batch_control.next_reservation_sizing` | 2 GiB correct evidence passes; mismatch rejects |
| H5 adapter integration | `LedgerBackedWriterSession.reservation_sizing` | synthetic ledger call chain passes |
| Gate-only recovery interface | `production_entry.reserve_h5_logical` and CLI `reserve-logical` | 1 GiB logical reserves 1,073,807,360 bytes |
| Over-limit remains fail closed | unchanged ledger semantics | erroneous reservation-as-logical call rejected by 65,536 bytes |
| No production operation | test harness flags | ledger/server/H5 touched all false |

The future full H5 runner is not implemented or production-validated in this
task. D remains the only production operator.
