# First D0 metadata receipt execution method

- Occupancy window: `first-d0-metadata-hold-20261104`.
- Only the runner command below may receive host network permission.
- Local policy init/open/close/record-result do not receive network permission.
- One runner start only; no retry, cleanup, or automatic reconnect.
- Runner command, written before execution:

```text
C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\first_d0_metadata_receipt_runner_v4.py metadata-receipt
```

- Runner start: `2026-11-04T13:05:19.0202444+08:00`.
- Runner finish: `2026-11-04T13:05:22.1539575+08:00`.
- Time-source limitation: the two values above are local creation/write timestamps of the fixed command and summary evidence files. They are not claimed as server-clock timestamps.
- Host permission result: `APPROVED_ONCE`; runner exit code `0`.
- SSH executions: `1`; retries, cleanup and automatic reconnect: `0`.
- Close status: `PASS`; close audit SHA-256 `81708d2a83c55a847e253c763809294158bdc0b172e552f60cf710066aa23c6d`.
- Policy after close SHA-256: `f20e9869d3870bcd764a3e900cd926d6123b84fcf8dd1d9e40616f72b5302270`.
- Policy after close: all five action switches `false`, `execution_forbidden=true`, result remains `EVIDENCE_PENDING_INTERPRETATION`.
- Final record-result was not run; occupancy hold remains active pending cross-model evidence review.
