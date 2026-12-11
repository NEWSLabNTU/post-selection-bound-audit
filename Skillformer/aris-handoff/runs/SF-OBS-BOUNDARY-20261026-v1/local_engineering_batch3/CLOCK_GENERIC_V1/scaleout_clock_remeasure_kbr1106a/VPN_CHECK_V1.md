# VPN check V1

- Method: host `C:\Windows\System32\rasdial.exe` with no arguments.
- Network/server action during check: none; no SSH or port 22 probe.
- Exit code: 0.
- Exact output:

```text
Connected to
NEWSLAB442
Command completed successfully.
```

- Decision: PASS; `NEWSLAB442` is present, so the clock gate may be opened.
