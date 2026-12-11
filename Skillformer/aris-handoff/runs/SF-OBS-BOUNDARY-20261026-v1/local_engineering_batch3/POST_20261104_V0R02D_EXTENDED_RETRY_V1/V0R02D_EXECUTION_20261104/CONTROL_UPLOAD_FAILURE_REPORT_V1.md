# V0R02D control-upload failure report

Status: `FAILED_CLOSED_BEFORE_FIRST_WRITE`

## Execution

- action: `control-upload`
- attempt: `1`
- runner invocation count: `1`
- local interval: `2026-11-04T17:54:55.185053+08:00` to `2026-11-04T18:24:56.681921+08:00`
- elapsed: `1801.5 s`
- runner return code: `1`
- retry: none
- cleanup: none
- automatic reconnect: none
- stream complete: yes
- transport error: null

## Fixed gate result

- samples: `60`
- hard-pass samples: `0`
- timeout: `PREFLIGHT_TIMEOUT samples=60 elapsed_seconds=1800`
- load1 range: `2.07–5.45` (threshold `<=24`, passed)
- MemAvailable range: `43,507,992–49,493,804 KiB` (threshold `>=8,388,608`, passed)
- I/O PSI some avg60 range: `48.45–60.94` (threshold `<=10`, failed)
- I/O PSI full avg60 range: `46.31–58.05` (threshold `<=5`, failed)

## Write boundary

- stdout contains `CONTROL_UPLOAD_PREPARED`: no
- the fixed script executes the preflight before its first `mkdir`/server write
- conclusion: no control file was uploaded by this attempt

## Evidence

- summary status: `CONTROL_UPLOAD_FAILED_PARTIAL_PRESERVED_NO_RETRY`
- stdout SHA-256: `ab51be316fbfe7f7d0cab72e1f8b24f3168d2e25558bd2416bd0e8ca37d75a4a`
- stderr SHA-256: `ed4bce0f029dfc45edc1eb760928d800a3c1d8dd5c841b534f69379d53790dfe`
- batch-extract was not opened or started
- occupancy window `v0r02d-hold` remains active pending a user decision
