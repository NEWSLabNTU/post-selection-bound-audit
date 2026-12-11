"""Create static template diffs and a scoped list of tool calls; no witness is imported."""
from pathlib import Path
import difflib
import hashlib
import json

d = Path(__file__).resolve().parent
original = d.parent.parent
parts = []
for name in ("f4_main_driver.py","f4_main_auth.py","check_main.py"):
    src = original/name if name!="check_main.py" else None
    before = src.read_bytes() if src else b""
    parts.extend(difflib.diff_bytes(difflib.unified_diff,before.splitlines(True),
                                    (d/name).read_bytes().splitlines(True),
                                    ("c849/"+name if src else "/dev/null").encode(),("S6/"+name).encode()))
with (d/"MAIN_TEMPLATES.diff").open("xb") as f:
    f.write(b"".join(parts))
session = Path("C:/Users/12254/.codex/sessions/2026/12/01/rollout-2026-12-01T01-21-26-01a22d79-cc29-75a1-ba68-f33dba416cfc.jsonl")
rows = []
with session.open("rb") as stream:
    for i, raw in enumerate(stream,1):
        line=json.loads(raw)
        p=line.get("payload",{})
        if line.get("type")!="response_item" or p.get("type") not in ("function_call","custom_tool_call"):
            continue
        text=p.get("arguments",p.get("input",""))
        if rows or "主入口见证与认证边界" in text:
            rows.append(dict(line=i,utc=line.get("timestamp"),tool=p.get("name"),arguments=text))
with (d/"MAIN_DRAFT_TOOL_SCOPE.json").open("x",encoding="utf-8") as f:
    json.dump(dict(source=str(session),ending="scan cut off at this call",calls=rows,
                   no_match="rg in c849/f4_witness.py for main_witness|f4_main|main_auth returned no matching line (rc=1). No inputs were followed through this lookup."),f,indent=2,ensure_ascii=False)
