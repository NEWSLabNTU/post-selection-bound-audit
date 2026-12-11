"""Inventory parent Codex calls up to the local stop-report boundary."""
import hashlib
import json
from pathlib import Path
import re
import sys

source = Path(sys.argv[1])
root = Path(__file__).resolve().parents[1]
calls = 0
remote = []
data = source.read_bytes()
print("transcript", source.name, "snapshot bytes", len(data), "sha256", hashlib.sha256(data).hexdigest())
print("scope: recorded parent function/custom tool call inputs through snapshot; mentions are lexical, not proof of execution")
for line, raw in enumerate(data.splitlines(), 1):
    record = json.loads(raw)
    payload = record.get("payload", {})
    if record.get("type") != "response_item" or payload.get("type") not in ("function_call", "custom_tool_call"):
        continue
    calls += 1
    body = str(payload.get("input") or payload.get("arguments") or "")
    paths = sorted(set(re.findall(r"[\w./:\\-]+\.(?:py|md|txt|jsonl?)\b", body, re.I)))
    tokens = re.findall(r"\b(?:rm|rmdir|del|Remove-Item|Move-Item|Stop-Process|kill|sudo|ssh|scp|rsync|apply_patch|New-Item|Tee-Object)\b", body, re.I)
    print(json.dumps(dict(line=line, tool=payload.get("name"), paths=paths, lexical=tokens), ensure_ascii=False))
    if re.search(r'(?:^|[\n;\x22\x27])\s*(?:ssh|scp|rsync)(?:\.exe)?\s', body, re.I):
        remote.append(line)
print("parent calls", calls, "remote command candidates", remote, "expected []")
print("Not covered: dynamic names, model reasoning, later documentation and gate calls. Resolve dynamic names from the receipt record and report.")
