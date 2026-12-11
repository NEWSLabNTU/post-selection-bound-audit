# Binding review 1 (API, `API_BINDING_REVIEW_ATTEMPT1/RESPONSE_TEXT.md`, `d0e6586e…`): verification and fixes

Both blocking findings are real (verified by Claude against the code); fixed by class.

- **B1 (probe exit status masked by `;`)** — `readonly_server_probe_v2.py`: the remote shell is `/bin/sh -ec`, so the
  first failing command (ps, first or second nvidia-smi) ends the probe with its nonzero status.
- **B2 (no record on SSH timeout/startup error)** — the probe catches `TimeoutExpired` and `OSError`, keeps any partial
  output, writes the normal record with outcome `TIMEOUT` / `STARTUP_ERROR` / `NONZERO_EXIT` / `COMPLETED`, and
  returns nonzero unless `COMPLETED`. One connection, no retry.
- **Same class, generalized** — `execute_delegated_action_v1.py`: every subprocess step (gate, runner, rasdial) records a
  timeout or startup error as a failed step and stops, instead of raising without a record; it accepts only a v2 probe
  with outcome `COMPLETED` finished less than 15 minutes earlier (a fresh probe per action, review suggestion 2).
- **Tests** — `test_readonly_probe_v2.py` (`TONIGHT_BINDINGS_V1/PROBE_V2_TEST_RESULT.json.txt`): the exact remote command
  string run by WSL `/bin/sh` with PATH shims (ps fails → exit 3 before GPU; first nvidia-smi fails → exit 4 before apps;
  second fails → exit 5; none fails → exit 0); Python handling of SSH nonzero, timeout with partial output, startup
  error and success: each writes a complete record, returns nonzero except success, one runner call.
- **Review suggestion 3/4** — the historical raw task is RELEASED (ATTEMPT2 readback, terminal FAILED); the dry walk's
  returned statuses were `PASS` (upload) and `LAUNCHED` (raw launch), and a launch approval without the storage scope was
  refused (`dry_walk_tonight_v1.py`, run `test-evidence/Wb9a`).
- N1/N2 stay NON-BLOCKING under the user's rule, offline only.
