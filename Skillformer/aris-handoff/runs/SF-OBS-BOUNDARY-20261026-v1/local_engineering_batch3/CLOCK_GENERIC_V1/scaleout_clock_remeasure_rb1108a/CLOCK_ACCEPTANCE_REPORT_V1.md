# Clock measurement acceptance

PASS for entry scaleout_clock_remeasure_rb1108a, ATTEMPT1, checked by Claude Opus 5.5 on 2026-11-08 at about 17:38 local.

The gate was closed before the evidence was inspected. There was one SSH connection: exit 0, no timeout, stderr empty.
The only remote command was `/usr/bin/date -u +%s.%N`.

- **Offset:** server minus local is -161 s. Round trip 1.0 s. Safety check (offset - ceil(round_trip) - 30 >= -300):
  -192 >= -300, pass.
- **Measurement SHA-256:** `812391d9ae858081670ee2a1a7407910cf7091d4a2b9b4e3e544b676c0361532`.
- **Summary SHA-256:** `c90018821088c1c36801251bd56b09a839cae79ace95786f2035fd4fcf92ea3a`.
- **Coexistence:** the other mainline's CL107 ran on the GPU throughout. The user decided to run in parallel. The
  other-mainline reply was relayed by the user (`COEXISTENCE_DECISION_V1.json` `02971533…`, `OTHER_MAINLINE_REPLY_V1.md`
  `ba390d26…`).
- **Safety:** retry, cleanup, automatic reconnect and remote writes were all disabled. read2-final-20261105-hold remains in
  effect.
