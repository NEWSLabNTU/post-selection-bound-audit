# v0r01 occupancy release record

- Occupancy window: `v0-retry-v0r01-hold`.
- Actual release / other-mainline approval-line restoration time: `2026-11-04T14:40:22.5213499+08:00`.
- Release basis: the sole control-upload and sole batch-extract runners returned normally; control upload and the one planned parent passed engineering acceptance; batch-extract result was recorded PASS; the policy was fully locked before release.
- Policy SHA after `record-result PASS`: `c707e5c467b4a1d6223f69e62c0a4c4e9585212654e4e411d35cd96bf60d343b`.
- All authorization switches were false, `execution_forbidden=true`, and there was no active action.
- No retry, cleanup, automatic reconnect, GPU process, loader run, numeric-array inspection, or scientific conclusion occurred.
- The next preserved-failure parent was not executed; its old preview remains stale and must be rebuilt and separately reviewed/approved.

