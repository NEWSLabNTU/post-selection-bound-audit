#!/usr/bin/env python3
"""CL660: list every tool call made by the workflow subagents, and flag calls outside the allowed scope.
Read-only. usage: python agent_scope_cl660.py <workflow transcript dir>
Allowed: Read of the packet, of section-6 source files, and of files under the UniTraj models/mtr dir;
Grep/Glob only under the UniTraj models/mtr dir. Forbidden: cl654_*, cl655_*, cl661_* dirs; any write tool."""
import json, sys
from pathlib import Path
d = Path(sys.argv[1])
FORBID = ("cl654_cl649_report_gate", "cl655_mtr_determinism_sealed", "cl661_mtr_determinism_sealed_packet_writer")
MTR = "cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr"
WRITE = {"Write", "Edit", "NotebookEdit"}
n = flags = 0
for f in sorted(d.glob("agent-*.jsonl")):
    for line in f.read_text(encoding="utf-8").splitlines():
        try:
            obj = json.loads(line)
        except Exception:
            continue
        msg = obj.get("message") or {}
        content = msg.get("content") if isinstance(msg, dict) else None
        if not isinstance(content, list):
            continue
        for b in content:
            if not isinstance(b, dict) or b.get("type") != "tool_use":
                continue
            n += 1
            name, inp = b.get("name"), b.get("input", {})
            s = json.dumps(inp, ensure_ascii=False)
            norm = s.replace("\\\\", "/").replace("\\", "/")
            why = []
            if any(x in norm for x in FORBID): why.append("FORBIDDEN_DIR")
            if name in WRITE: why.append("WRITE_TOOL")
            if name in ("Grep", "Glob") and MTR not in norm: why.append("SEARCH_OUTSIDE_MTR")
            if name in ("Bash", "PowerShell"): why.append("SHELL_REVIEW")
            flags += bool(why)
            print(f"{f.stem} {name} {s[:300]} {' '.join(why) if why else 'ok'}")
print(f"SUMMARY tool_calls={n} flagged={flags}")
