# Claude WSL test command

Run from the repository's WSL mount. This command uses only synthetic data and
does not connect to the server:

```bash
cd /mnt/d/Codex/Skillformer
/usr/bin/python3 -I -B aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261104_RECEIPT_V6_FIX_V1/test_worker14_supervisor11_receipt6_linux_chain.py
```

The required success condition is exit code `0` and a final JSON line whose
`status`, `receipt_status`, and `supervisor_status` are respectively `PASS`,
`ENGINEERING_ACCEPTED`, and `completed`.

