# V0R02I control-upload engineering acceptance

- result: `PASS`
- runner return code: `0`
- stream complete: `true`
- transport error: `null`
- stderr bytes: `0`
- local/UTC SSH interval: `2026-11-05T11:44:18.716561+00:00` to `2026-11-05T11:44:19.628513+00:00` (`2026-11-05 19:44:18.716561` to `19:44:19.628513` UTC+08:00)
- preflight: first sample passed; load1 `0.06`, MemAvailable `60,300,456 KiB`, I/O PSI some/full avg60 `0.00/0.00`
- preflight wait: `0 s`
- `CONTROL_UPLOAD_PREPARED`: present
- `CONTROL_UPLOAD_COMPLETE files=3`: present
- all three fixed remote paths: exact match
- all three read-back SHA-256 values: exact match
- all modes: `400`
- all hard-link counts: `1`
- retry performed: `false`
- cleanup performed: `false`

This is engineering acceptance of the control upload only. It does not authorize or assert extraction success, array access, loader execution, GPU use, scientific analysis, cleanup, retry, or hold release.
