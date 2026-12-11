"""Summarize this branch's actual S6/S7 calls from one explicitly identified rollout."""
import difflib
import hashlib
import json
from pathlib import Path
import sys

here=Path(__file__).resolve().parent
source=Path("C:/Users/12254/.codex/sessions/2026/12/01/rollout-2026-12-01T01-21-26-01a22d79-cc29-75a1-ba68-f33dba416cfc.jsonl")
rows={}
round_name=None
with source.open("rb") as log:
    for line,raw in enumerate(log,1):
        event=json.loads(raw)
        item=event.get("payload",{})
        if event.get("type")!="response_item":
            continue
        typ=item.get("type")
        if typ in ("function_call","custom_tool_call"):
            args=item.get("arguments",item.get("input",""))
            if not round_name and "主入口见证与认证边界" in args:
                round_name="S6"
            if round_name=="S6" and "S7 本地生产与消费契约" in args:
                round_name="S7"
            if round_name:
                rows[item["call_id"]]=dict(round=round_name,line=line,utc=event.get("timestamp"),
                                               name=item["name"],arguments=args)
        elif typ in ("function_call_output","custom_tool_call_output") and item.get("call_id") in rows:
            row=rows[item["call_id"]]
            body=item.get("output","")
            if not isinstance(body,str):
                body=json.dumps(body,ensure_ascii=False)
            row["output_line"]=line
            row["output_sha256"]=hashlib.sha256(body.encode()).hexdigest()
            if "rg -n -C2 'main_witness|f4_main|main_auth'" in row["arguments"]:
                row["disposition"]="Scoped search of f4_witness.py yielded no match; no file from this search was followed."
            if "record_main_draft.py" in row["arguments"] and 'exec_command' in row["arguments"]:
                row["classification"]="Static local diff/scope generator; candidate and witness not executed."
with (here.parent/"records"/sys.argv[1]).open("x",encoding="utf8") as out:
    json.dump(dict(rollout=str(source),records=rows,coverage="Actual tool calls and output references, through scan invocation. Code in arguments is not proof of execution of commands it contains."),out,indent=2,ensure_ascii=False)
