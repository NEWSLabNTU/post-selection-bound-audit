# V0R02B control-upload engineering failure report

Verdict: **FAILED — resource preflight timeout; partial preserved; no retry**.

## Scope and ordering

- Batch/action: `v0r02b` / `control-upload`.
- Exactly one approved runner invocation was made.
- Local interval: `2026-11-04T15:24:28.335220+08:00` to `2026-11-04T15:54:29.402716+08:00`.
- Runner return code: 1.
- Gate close succeeded before any execution evidence was read; all authorization switches are false and `execution_forbidden=true`.
- No batch-extract gate was opened; batch-extract attempts remain 0.
- No retry, cleanup, automatic reconnect, threshold relaxation, GPU use, array access, or loader use occurred.

## Resource-gate evidence

The remote control script recorded 60 samples at approximately 30-second intervals and then returned:

`PREFLIGHT_TIMEOUT samples=60 elapsed_seconds=1800`

Fixed gates and observed ranges:

- load1 gate `<=24`: observed `1.71–2.90` — passed in every sample;
- MemAvailable gate `>=8,388,608 KiB`: observed `49,303,724–50,006,648 KiB` — passed in every sample;
- I/O PSI some avg60 gate `<=10`: observed `48.03–55.38` — failed in every sample;
- I/O PSI full avg60 gate `<=5`: observed `45.87–52.94` — failed in every sample.

Thus the failure was caused solely by sustained I/O PSI exceeding both fixed thresholds. The thresholds were not changed.

## Upload disposition

- Summary status: `CONTROL_UPLOAD_FAILED_PARTIAL_PRESERVED_NO_RETRY`.
- Summary result: null.
- Transport error: null; stream complete: true.
- stderr is exactly `PREFLIGHT_TIMEOUT samples=60 elapsed_seconds=1800` followed by a newline.
- Because no sample passed the hard gate, the control script did not enter its first-write/upload phase. No extraction or real-data read was authorized or started.
- The occupancy hold `v0-retry-v0r02b-hold` remains in force pending a new user decision.

## Evidence hashes

- `SUMMARY.json`: `d8450c2c2e5157c42291c014a4eda7ac274dbbe2c18a532018d1e145b235f62d`.
- `001_control_upload.stderr.bin`: `ed4bce0f029dfc45edc1eb760928d800a3c1d8dd5c841b534f69379d53790dfe`.
- `001_control_upload.stdout.bin`: `a84fa94cba6c9ebc4917f141ec3ae11334b5111038c9c8018b76bcf835cf05c7`.
- `001_control_upload.outcome.json`: `aca58b51294dc8e122b99cfa6bf60e4dc01004af05cb03dede04e09a5a5b3060`.

This is an engineering failure record, not a scientific result.
