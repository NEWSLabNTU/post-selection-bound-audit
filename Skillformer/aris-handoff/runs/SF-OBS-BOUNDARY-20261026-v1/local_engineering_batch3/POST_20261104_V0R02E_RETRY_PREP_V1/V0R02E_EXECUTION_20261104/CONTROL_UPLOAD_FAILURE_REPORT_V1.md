# V0R02E control-upload failure report V1

- action: `control-upload`
- attempt: `1` (only attempt; no retry)
- runner local interval: `2026-11-04T21:47:42.669616+08:00` to `2026-11-04T22:17:44.318931+08:00`
- elapsed: `1801.641 s`
- runner return code: `1`
- stream complete: `true`
- transport error: `null`
- summary status: `CONTROL_UPLOAD_FAILED_PARTIAL_PRESERVED_NO_RETRY`
- stderr: `PREFLIGHT_TIMEOUT samples=60 elapsed_seconds=1800`

All 60 samples had `hard_pass=false`:

- load1: `2.09–8.33`, passed the unchanged `<=24` condition;
- MemAvailable: `31,515,216–45,721,636 KiB`, passed the unchanged `>=8 GiB` condition;
- I/O PSI some avg60: `12.67–63.07`, never reached the unchanged `<=10` condition;
- I/O PSI full avg60: `11.36–59.70`, never reached the unchanged `<=5` condition.

The stdout contains zero `CONTROL_UPLOAD_PREPARED` markers. The fixed script samples `/proc` before checking or creating the remote request directory, so the timeout occurred before the first server write or upload. No extraction or real-data read began. `batch-extract` was not opened and remains at zero attempts.

The runner returned nonzero and the gate was closed before this evidence was read. The real policy is locked again. No retry, cleanup, automatic reconnect, threshold relaxation, array access, loader, GPU, K, A4, or training occurred. `v0r02e-hold` remains active pending an explicit user decision.
