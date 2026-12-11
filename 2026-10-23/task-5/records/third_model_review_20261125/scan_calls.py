"""Inventory tool calls in this review's own Codex transcript before submission."""
import json
import re
from collections import Counter
from pathlib import Path

source = Path("C:/Users/12254/.codex/sessions/2026/11/25/rollout-2026-11-25T12-06-52-01a210e2-8b7a-7592-a229-253d1e4aed62.jsonl")
counts = Counter()
danger = re.compile(r"(?im)^\s*(?:rm|rmdir|del|Remove-Item|Move-Item|git\s+(?:reset|push)|ssh)\s")
print("source:", source)
for n, line in enumerate(source.read_text(encoding="utf-8").splitlines(), 1):
    row = json.loads(line)
    call = row.get("payload", {})
    if row.get("type") != "response_item" or call.get("type") not in ("function_call", "custom_tool_call"):
        continue
    name = call.get("name", "")
    counts[name] += 1
    args = call.get("arguments", call.get("input", ""))
    print(n, name, " ".join(sorted(set(re.findall(r"[\w./:-]+\.(?:md|txt|py|jsonl)\b", args)))))
    if danger.search(args):
        print("REVIEW command at", n)
print("calls:", dict(counts))
print("Scope: recorded calls only. Nested JS, computed paths and subsequent gate calls require manual accounting.")
