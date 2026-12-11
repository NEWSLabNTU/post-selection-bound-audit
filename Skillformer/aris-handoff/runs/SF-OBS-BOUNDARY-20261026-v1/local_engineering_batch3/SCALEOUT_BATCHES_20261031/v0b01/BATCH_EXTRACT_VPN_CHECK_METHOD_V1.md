# v0b01 batch-extract VPN check

- Checked at (local): `2026-11-03T14:18:10.8033139+08:00`
- Command: `rasdial` (no arguments)
- Execution: the exact command alone was run with `sandbox_permissions=require_escalated`.
- Exit code: `0`
- Complete stdout:

```text
Connected to
NEWSLAB442
Command completed successfully.
```

- Decision: PASS; `NEWSLAB442` was present. No SSH connection or port 22 probe was used for this check.
