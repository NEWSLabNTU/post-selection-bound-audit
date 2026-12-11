"""Scan this Codex supplement only; record hashes and possible command signals without exporting content."""
from pathlib import Path
from collections import Counter
import os
import re
import json
import hashlib
import datetime as dt

rec=Path(__file__).resolve().parent
tid=os.environ["CODEX_THREAD_ID"]
src=Path(r"C:\Users\12254\.codex\sessions\2026\11\28")/("rollout-2026-11-28T23-08-53-"+tid+".jsonl")
watch=re.compile(r"\b(?:Remove-Item|Move-Item|rmdir|unlink|replace|reset|ssh|scp|curl|Invoke-WebRequest)\b",re.I)
active=False
counts=Counter()
with src.open("rb") as file,(rec/"SESSION_SCAN_v2.txt").open("x",encoding="utf-8") as dst:
    dst.write(f"Source: {src}\nCutoff: {dt.datetime.now(dt.timezone(dt.timedelta(hours=8))).isoformat()}\n")
    for n,line in enumerate(file,1):
        try: event=json.loads(line)
        except ValueError: counts["malformed"]+=1; continue
        payload=event.get("payload",{})
        if not active:
            if event.get("type")=="response_item" and payload.get("type")=="message" and payload.get("role")=="user" and "New Task:" in str(payload.get("content","")) and "SUPPLEMENT_01_CL750_LAYERS_AND_P1.md" in str(payload.get("content","")):
                active=True
                dst.write(f"Supplement user task at L{n}\n")
            continue
        if event.get("type")!="response_item" or payload.get("type") not in ("function_call","custom_tool_call"): continue
        args=payload.get("arguments",payload.get("input",""))
        if not isinstance(args,str): args=json.dumps(args,ensure_ascii=False)
        tokens=sorted(set(m.group(0) for m in watch.finditer(args)))
        counts["calls"]+=1; counts["flagged"]+=bool(tokens)
        dst.write(f"L{n}\t{event.get('timestamp')}\t{payload.get('name')}\t{hashlib.sha256(args.encode()).hexdigest()}\t{','.join(tokens) or '-'}\n")
    dst.write(f"matched_task={active} lines_until_cutoff={n} counts={dict(counts)}\n")
    dst.write("Counts cover exposed tool invocations through the cutoff. Tokens include literal program text and string substitutions. Internal operations are documented by the build/check sources, original raw outputs, and the P4 static site list if reached. Report generation and return to chat follow this cutoff.\n")
print(active,dict(counts))

