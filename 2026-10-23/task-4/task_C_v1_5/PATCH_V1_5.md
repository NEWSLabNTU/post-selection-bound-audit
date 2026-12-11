# v1.5 patch summary

1. Adds `SYNCHRONOUS_CALLER_EXIT_NO_PID` alongside the existing PID identity mode.
2. Binds exact reviewed D controller and gate hashes.
3. Reads a schema-bound manifest and rehashes every referenced server file.
4. Parses the fail-closed state plus controller and gate traceback endings.
5. Requires two complete scans of all visible same-EUID process command lines,
   working directories and open file descriptors.
6. Rejects permission gaps, incomplete scans and any output-root reference.
7. Records the proof truthfully as no-PID synchronous caller evidence.

No existing close condition or ledger state transition was relaxed. SQLite
schema remains version 1 and the successful state/event remain
`CLOSED_UNCREATED` / `held_uncreated_reservation_closed`.
