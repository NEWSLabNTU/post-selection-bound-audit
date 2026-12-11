#!/usr/bin/env python3
"""Run the read-only preflight once and atomically retain its complete JSON."""

import contextlib
import io
import json
from pathlib import Path

import server_close_preflight


OUTPUT = Path("/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_D_autobot_close_and_rehearsal_v0_18_20261024/preflight_result.json")


buffer = io.StringIO()
with contextlib.redirect_stdout(buffer):
    return_code = server_close_preflight.main()
text = buffer.getvalue()
with OUTPUT.open("x", encoding="utf-8") as handle:
    handle.write(text)
result = json.loads(text)
print(json.dumps({
    "status": result["status"],
    "blockers": result["blockers"],
    "writer_decision": result["writer_decision"],
    "unsettled_tokens": [item["token"] for item in result["unsettled"]],
    "h5_match": result["h5"]["match"],
    "allocated_bytes": result["tree_snapshots"][-1]["actual_allocated_bytes"],
    "same_euid_candidate_count": len(result["same_euid_process_scan"]["candidates"]),
}, sort_keys=True))
raise SystemExit(return_code)
