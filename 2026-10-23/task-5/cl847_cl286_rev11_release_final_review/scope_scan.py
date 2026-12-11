"""Inventory this chat's tool-call inputs up to the closeout scan."""
import collections
import json
import os
from pathlib import Path

thread = os.environ["CODEX_THREAD_ID"]
day = Path(os.environ["USERPROFILE"]) / ".codex/sessions/2026/12/01"
matches = list(day.glob("*" + thread + ".jsonl"))
if len(matches) != 1:
    raise SystemExit("expected one log of this chat")
counts = collections.Counter()
print("source", matches[0], "scope: tool inputs, not reasoning or operating-system tracing")
for n, s in enumerate(matches[0].read_text(encoding="utf-8").splitlines(), 1):
    row = json.loads(s)
    p = row.get("payload", {})
    if row.get("type") != "response_item" or p.get("type") not in ("function_call", "custom_tool_call"):
        continue
    name = p.get("name")
    counts[name] += 1
    print(json.dumps(dict(line=n, time=row.get("timestamp"), name=name,
                          input=p.get("arguments", p.get("input"))), ensure_ascii=False))
print("totals", dict(counts))
