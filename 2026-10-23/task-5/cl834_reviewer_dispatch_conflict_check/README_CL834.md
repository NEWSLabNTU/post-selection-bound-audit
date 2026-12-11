# CL834 reviewer tool: access block check

- `access_block_check.py` is the tool in use. Every dispatch or supplement that makes an executor read data, run code or write on a host carries a fenced `access` block; the reviewer runs this check before the commit gate and reports the refusal count.
- Calibration (2026-12-01): on access blocks reconstructed from the two dispatches that stopped executors, it refused both: the CL829 r2 bound script naming a read-only root while having write operations; the CL833 r2 check of a file under a FORBID glob. On CL829 it also found an unlisted input (`raw_identity.jsonl`, script line 67).
- `dispatch_conflict_check.py` (first version, heuristic over prose) failed calibration: it missed both known cases and raised false alarms. Kept for the record; do not use.
