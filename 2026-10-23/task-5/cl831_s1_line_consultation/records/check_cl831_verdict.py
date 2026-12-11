#!/usr/bin/env python3
"""CL831: count VERDICT lines in PRE_SEND_REVIEW_CL831.md with the same rule as send_packet_cl831.py:73, and confirm that
no send output exists. Read-only. Prints observed against expected."""
import hashlib, sys
from pathlib import Path

HERE = Path(r"D:\Codex\2026-10-23\task-5\cl831_s1_line_consultation")
review = (HERE / "PRE_SEND_REVIEW_CL831.md").read_text(encoding="utf-8")
verdicts = [l.strip() for l in review.splitlines() if l.strip().startswith("VERDICT:")]
bad = 0
for name, obs, exp in [
    ("verdict lines", verdicts, ["VERDICT: REVISE"]),
    ("send outputs present", [n for n in ("fable.reserved", "fable_response.json", "fable_response.md", "fable_error.txt") if (HERE / n).exists()], []),
]:
    ok = obs == exp
    bad += not ok
    print(f"{'OK  ' if ok else 'DIFF'} {name}: observed {obs!r} expected {exp!r}")
print("review sha256", hashlib.sha256((HERE / "PRE_SEND_REVIEW_CL831.md").read_bytes()).hexdigest())
print(f"ROWS_DIFFERENT={bad}")
sys.exit(1 if bad else 0)
