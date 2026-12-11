"""Extract this Codex session's shell calls and first rg failure without rerunning them."""
import json
import re
from pathlib import Path

out = Path(__file__).resolve().parent
session = Path.home() / ".codex/sessions/2026/11/27/rollout-2026-11-27T22-19-48-01a21d60-6e47-7df3-841c-6a0fe0557215.jsonl"
calls = []
with session.open(encoding="utf-8") as stream:
    for number, line in enumerate(stream, 1):
        event = json.loads(line)
        item = event.get("payload", {})
        if event.get("type") != "response_item":
            continue
        if item.get("type") in ("function_call", "custom_tool_call"):
            body = item.get("arguments", item.get("input", ""))
            calls.append(f"{number} {item.get('name')} {body}")
        elif item.get("type") in ("function_call_output", "custom_tool_call_output"):
            body = str(item.get("output", ""))
            if "os error 123" in body and "IO error for operation" in body:
                (out / "first_error_event.jsonl").write_bytes(line.encode("utf-8"))
                break
    else:
        raise ValueError("Missing first error event")
with (out / "calls_until_stop.txt").open("x", encoding="utf-8") as log:
    for call in calls:
        print(call, file=log)
    pattern = r"(?i)(?:^|[;&|\s])(?:rm|rmdir|del|remove-item|kill|sudo|shutdown|reboot|mv)(?:\s|$)"
    hits = [call for call in calls if re.search(pattern, call)]
    print("DESTRUCTIVE COMMAND CANDIDATES", hits, file=log)
print("Observed error event", number, "expected first rg IO error 123")
print("Observed tool calls", len(calls), "destructive candidates", len(hits))
