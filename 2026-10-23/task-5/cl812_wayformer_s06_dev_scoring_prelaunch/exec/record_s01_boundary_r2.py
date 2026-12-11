"""Preserve the current Codex tool record up to the scope stop, and bind the input."""
import hashlib
import json
from pathlib import Path
import re
import sys

task = Path(__file__).resolve().parents[1]
source = Path(sys.argv[1])
name = "SUPPLEMENT_01_CL812_PREREQUISITES_AND_PAIRED_REHEARSAL"
expected = "c6791407b701b495c748de0ef6e3050e696982e99f05b62ebfeeeef56480540b"
receipt = (task / ("CLAIMS_" + name + ".txt")).read_text(encoding="utf-8-sig").splitlines()
actual = hashlib.sha256((task / (name + ".md")).read_bytes()).hexdigest()
print("SUPPLEMENT expected", expected, "observed", actual, "receipt", receipt[1], "expected RESULT: PASS observed", receipt[-1])
if actual != expected or receipt[1] != "draft sha256 after fill: " + actual or receipt[-1] != "RESULT: PASS":
    raise SystemExit(1)

snapshot = source.read_bytes()
rows = [json.loads(line) for line in snapshot.splitlines()]
start = next(i for i, r in enumerate(rows) if r["type"] == "response_item" and
             r["payload"].get("role") == "user" and name in str(r["payload"].get("content", "")))
boundary = next(i for i, r in enumerate(rows[start:], start)
                if r["type"] == "response_item" and r["payload"].get("type") == "message"
                and r["payload"].get("role") == "assistant"
                and "越出了派发允许的范围" in str(r["payload"].get("content")))
print("SOURCE", source.name, "lines", start + 1, "through", boundary + 1)
print("Snapshot sha256", hashlib.sha256(snapshot).hexdigest())
calls = {}
for i, r in enumerate(rows[start:boundary], start + 1):
    p = r.get("payload", {})
    if r["type"] != "response_item":
        continue
    if p.get("type") in ("function_call", "custom_tool_call"):
        body = p.get("input") or p.get("arguments", "")
        calls[p["call_id"]] = body
        print("CALL", i, p.get("name"), body)
        print("LEXICAL", re.findall(r"\b(?:rm|del|rmdir|Remove-Item|Move-Item|kill|sudo|ssh|scp|rsync)\b", body, re.I))
    elif p.get("type") in ("function_call_output", "custom_tool_call_output") and p.get("call_id") in calls:
        body = calls[p["call_id"]]
        out = p.get("output", "")
        if any(s in body for s in ("memories_v2", "Get-Command *ssh*", "cl131_post_seed2_tools/ssh_log.py", "cl131_post_seed2_tools/README.md")):
            print("ORIGINAL OUTPUT", i, out)
print("COVERAGE parent tool calls", len(calls), "through stop announcement. Subsequent local report preparation and gate excluded.")
