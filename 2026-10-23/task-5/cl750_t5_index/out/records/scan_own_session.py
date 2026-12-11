"""Build the Codex tool-call ledger from this session only. Never export message or tool-output payloads."""
from collections import Counter
import datetime as dt
import hashlib
import json
from pathlib import Path
import re

records=Path(__file__).resolve().parent
transcript=Path(r"C:\Users\12254\.codex\sessions\2026\11\28\rollout-2026-11-28T23-08-53-01a222b3-ba4e-7a50-8c34-c01ca318d76d.jsonl")
watch=re.compile(r"\b(?:Remove-Item|Move-Item|rmdir|del|erase|unlink|replace|reset|ssh|scp|curl|Invoke-WebRequest)\b",re.I)
with transcript.open("rb") as src, (records/"SESSION_SCAN.txt").open("x",encoding="utf-8") as out:
    out.write(f"Source {transcript}\nCutoff {dt.datetime.now(dt.timezone(dt.timedelta(hours=8))).isoformat()}\n")
    counts=Counter()
    for lineno,raw in enumerate(src,1):
        try: row=json.loads(raw)
        except ValueError: counts["malformed"]+=1; continue
        if row.get("type")!="response_item": continue
        payload=row.get("payload",{})
        if payload.get("type") not in ("function_call","custom_tool_call"): continue
        name=payload.get("name","")
        args=payload.get("arguments",payload.get("input",""))
        if not isinstance(args,str): args=json.dumps(args,ensure_ascii=False)
        tokens=sorted({m[0] for m in watch.finditer(args)})
        counts["calls"]+=1
        if tokens: counts["flagged"]+=1
        h=hashlib.sha256(args.encode("utf-8")).hexdigest()
        out.write(f"L{lineno}\t{row.get('timestamp')}\t{name}\t{h}\t{','.join(tokens) or '-'}\n")
    out.write(f"records_read={lineno} counts={dict(counts)}\n")
    out.write("Coverage: exposed tool-call payloads through cutoff. Matches include source literals, string replacement and planned in-memory negative cases. Nested native filesystem operations are covered by build_index.py, find_t5.py, the acceptance sources and available raw outputs. Report finalization and the final chat message follow this cutoff.\n")

