# Task C pre-write HELD close v1.4

v1.4 retains the complete v1.3 shared reservation sizing fix and adds one
explicit close path for this state only:

- reservation state is `HELD`;
- ledger `actual_written_bytes` is exactly zero;
- the registered output root is absent twice, two seconds apart;
- the exact registered worker PID/start-ticks identity has exited;
- two process-reference scans are empty;
- the token has exactly one `reservation_created` and one `reservation_held`
  event, in order, and no `write_authorized` or other token event;
- no artifact record exists for the task or registered path.

The new close state is `CLOSED_UNCREATED`. Its event kind is
`held_uncreated_reservation_closed`. No artifact is created because there is no
residual tree. The full unused reservation is released.

The event records all evidence and explicitly states that absence of a ledger
authorization event does not prove that an external writer never wrote. This
is bounded engineering evidence under the single-writer ledger contract.

`close-held-uncreated` is the explicit CLI. Ordinary `close-held` behavior for
an existing residual directory is unchanged and remains `CLOSED_RESIDUAL`.
The ordinary command still rejects a missing directory.

Task C performed local isolated tests only. It did not open or copy the
production database, restart a scheduler, close the production HELD token, or
run any gate, conversion, H5 generation or training.
