# Ledger byte fields

- `logical_limit_bytes`: caller's conservative logical upper bound for one H5
  artifact/write operation. It excludes filesystem allocation rounding and the
  safety margin.
- `rounded_logical_limit_bytes`: logical limit rounded upward to the allocation
  quantum.
- `artifact_margin_bytes`: exactly one safety margin for this sizing operation.
- `reservation_bytes`: ledger capacity, equal to rounded logical limit plus the
  margin.
- `actual_written_bytes`: live allocated bytes measured from the controlled
  output tree.

Only `reservation_bytes` is sent to `reserve(bytes_requested=...)`. Only
`logical_limit_bytes` is sent to `before_chunk(...)`. The writer independently
uses the shared sizing function before `authorize_write`; a reservation value
must never be fed back as a logical limit.
