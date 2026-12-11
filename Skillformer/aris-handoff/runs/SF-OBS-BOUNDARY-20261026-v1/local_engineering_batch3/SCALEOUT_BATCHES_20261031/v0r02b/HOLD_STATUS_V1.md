# V0R02B occupancy hold status

- Occupancy window: `v0-retry-v0r02b-hold`.
- Status: **ACTIVE / NOT RELEASED**.
- Reason: the only approved control-upload attempt failed closed after the full 1,800-second resource-gate wait; batch-extract was not started.
- Control-upload attempts started: 1; result: FAILED.
- Batch-extract attempts started: 0; result: NOT_STARTED.
- All policy authorization switches are false and `execution_forbidden=true`.
- No retry, cleanup, automatic reconnect, or threshold relaxation is authorized.
- A new user decision is required before any retry or hold release.
