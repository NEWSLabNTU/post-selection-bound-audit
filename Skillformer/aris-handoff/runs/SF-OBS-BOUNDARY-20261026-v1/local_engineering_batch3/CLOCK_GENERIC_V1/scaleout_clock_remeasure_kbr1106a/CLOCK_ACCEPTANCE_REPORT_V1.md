# Server clock measurement acceptance report V1

Result: `PASS`

- Entry: `scaleout_clock_remeasure_kbr1106a`.
- Action: one reviewed `clock-measure`; remote command was exactly
  `/usr/bin/date -u +%s.%N`.
- SSH connections: 1; retry: false; cleanup: false; server write: false.
- Runner status: `CLOCK_MEASURE_PASS_PENDING_ACCEPTANCE`.
- SSH return code: 0; timeout: false; transport error: null.
- Local measurement interval (UTC):
  `2026-11-05T16:39:31.352700+00:00` to approximately
  `2026-11-05T16:39:32.258700+00:00` (round trip 0.906 s).
- Server raw UTC epoch output: `1793896613.309528039`.
- Calculated server clock offset: `-159` seconds.
- Driver safety formula:
  `offset - ceil(round_trip) - 30 = -190 >= -300`: PASS.
- `formal_scaleout_driver_v13.validate_clock_measurement` was run on the exact
  record and returned PASS.
- stdout: 21 bytes; stderr: 0 bytes.
- Clock record SHA-256:
  `f3ba4c033f9c8aae3b229f1c2ec3b3effb5e67858d684a0569b77494e7119835`.
- Runner summary SHA-256:
  `a7eafedf0024f2c5addf71a9c1f8caa9987513296ed97ad2fe8a56a5ae5d1f6c`.

The runner returned before evidence was interpreted; the gate was closed first.
All authorization switches were false after close. This report is engineering
acceptance of the clock record only; it does not authorize K upload/read and
does not freeze K.
