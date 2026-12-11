# Clock measurement acceptance

PASS for entry scaleout_clock_remeasure_rb1112a, ATTEMPT1, checked by Claude Opus 5.5 on 2026-11-12 at about 08:00 台北时间 (READBACK_CHECKLIST_V7 step 2, under USER_DELEGATION_READBACK_V1).

The gate was closed before the evidence was inspected. There was one SSH connection: exit 0, no timeout, stderr empty (0 bytes), no retry. The only remote command was `/usr/bin/date -u +%s.%N`.

- **Offset:** server minus local is -165 s. Round trip 0.562 s. Safety check (offset - ceil(round_trip) - 30 >= -300): -196 >= -300, pass.
- **Measurement SHA-256:** `4d0b4d53006c2751942d1d334b70e1986d3c711b043247da1ce90f0289c13b10`.
- **Summary SHA-256:** `3e066f32f8c71b2a48dafac68d77733d39359f86787d181c509440c928698bdc` (status CLOCK_MEASURE_PASS_PENDING_ACCEPTANCE).
- **Coexistence:** the other mainline's seed1 job (3510470/3510478) and CL98 ledger were running; decision and reply carried over from rb1108a (`02971533…`, `ba390d26…`). Probe before: SERVER_PROBES/clock_20261112T0758 (CLEAR).
- **Safety:** retry, cleanup, automatic reconnect and remote writes were all disabled. read2-final-20261105-hold remains in effect.
