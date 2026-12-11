# v1.4 patch summary

The v1.3 residual close called `_tree_state()` and therefore correctly rejected
the missing output root reported by D attempt 1. Creating an empty directory
would alter the evidence and remains forbidden.

The v1.4 patch adds:

1. strict Linux PID/start-ticks identity reading for the new path;
2. complete per-token event-history validation;
3. zero-byte and no-artifact checks;
4. two absent-root and process-reference observations separated by two seconds;
5. atomic transition to `CLOSED_UNCREATED`;
6. the distinct `held_uncreated_reservation_closed` event with bounded-evidence
   language;
7. the explicit `close-held-uncreated` production-entry command.

No database schema migration is used. The existing reservation `state` and
events table carry the distinction. Existing present-residual close behavior
is unchanged.
