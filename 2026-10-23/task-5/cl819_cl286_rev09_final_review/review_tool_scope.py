"""Inventory tool-call inputs in this exact Codex transcript. Does not read tool outputs."""
from collections import Counter
import json
from pathlib import Path
import re
import sys

here = Path(__file__).resolve().parent
transcript = Path(r"C:\Users\12254\.codex\sessions\2026\12\01\rollout-2026-12-01T00-42-53-01a22d56-7ee3-70c3-a717-26d786fe1f63.jsonl")
counts, event_types = Counter(), Counter()
dest = here / "records" / sys.argv[1]
pattern = re.compile(r"\b(?:rm|rmdir|mv|kill|Remove-Item|Move-Item|Stop-Process|Set-Content|Tee-Object|apply_patch|exec_command|spawn_agent)\b", re.I)
with transcript.open(encoding="utf-8") as stream, dest.open("x", encoding="utf-8") as output:
    print("source", transcript, file=output)
    for line_no, raw in enumerate(stream, 1):
        event = json.loads(raw)
        p = event.get("payload", {})
        kind = p.get("type", "")
        event_types[event.get("type", "") + "/" + kind] += 1
        if event.get("type") != "response_item" or kind not in ("function_call", "custom_tool_call", "tool_call"):
            continue
        name = p.get("name", "unknown")
        counts[name] += 1
        call = p.get("arguments", p.get("input", ""))
        print(json.dumps(dict(line=line_no, name=name, hits=pattern.findall(call), input=call), ensure_ascii=False), file=output)
    print("transcript lines", line_no, "call counts", dict(counts), "event counts", dict(event_types), file=output)
print("Transcript records", line_no, "tool inputs", dict(counts))
