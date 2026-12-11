# v1.4 requirement matrix

| Requirement | Implementation | Test evidence |
|---|---|---|
| Never create a fake empty root | uncreated branch only observes `exists/is_symlink` | success root remains absent |
| Token/task/path exact binding | existing checks precede branch | wrong task and wrong path reject |
| Exact worker identity exited | required PID plus `/proc/<pid>/stat` field 22 | missing identity and live identity reject |
| Two absence/reference checks | two observations with 2-second sleeper | count and interval assertions pass |
| Reject any authorization | exact token event history permits only created+held | `write_authorized` counterexample rejects |
| Reject nonzero actual | ledger row and held-event checks | actual=1 counterexample rejects |
| Distinct close evidence | `CLOSED_UNCREATED` and `held_uncreated_reservation_closed` | event payload inspected |
| Existing-root path unchanged | `expect_uncreated` branches before old code | special path rejects; ordinary path returns `CLOSED_RESIDUAL` |
| No schema migration | existing state/event columns | isolated SQLite initializes at schema v1 |
| Preserve v1.3 sizing | sizing module/adapter copied unchanged | hashes recorded in version manifest |
