"""Inventory the shell and mutation calls in the current Codex chat, without tool outputs."""
import json
import re
import sys
from pathlib import Path

log = Path(sys.argv[1])
print("Codex source:", log.name)
calls = 0
destructive = []
for line_no, line in enumerate(log.open(encoding="utf8"), 1):
    entry = json.loads(line)
    p = entry.get("payload", {})
    if entry.get("type") != "response_item" or p.get("type") not in {"function_call", "custom_tool_call"}:
        continue
    calls += 1
    code = p.get("input", p.get("arguments", ""))
    print(f"{line_no} {p.get('name')}:", ", ".join(sorted(set(re.findall(r'tools\.([a-z_0-9]+)\(', code)))) or "stored data/display")
    for row in code.splitlines():
        if re.search(r'^\s*(?:Remove-Item|Move-Item|rm|rmdir|del|ssh|scp|git\s+(?:push|reset))\s', row, re.I):
            destructive.append((line_no, row))
print(f"covered through transcript line {line_no}; tool calls {calls}; direct destructive/remote command matches {destructive}")
print("Scope: tool-call text, not tool results or strings materialized at runtime. Generated paths and native commands reconciled manually in the review.")

