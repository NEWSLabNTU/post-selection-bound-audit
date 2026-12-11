from pathlib import Path
import json, re, hashlib
here=Path(__file__).resolve().parent
session=Path.home()/".codex/sessions/2026/11/27/rollout-2026-11-27T22-19-48-01a21d60-6e47-7df3-841c-6a0fe0557215.jsonl"
rows=[]
for n,raw in enumerate(session.read_text(encoding="utf-8").splitlines(),1):
    event=json.loads(raw)
    p=event.get("payload",{})
    if event.get("type")=="response_item" and p.get("type") in ("custom_tool_call","function_call"):
        body=p.get("input",p.get("arguments",""))
        rows.append({"session_line":n,"tool":p["name"],"call":body})
(here/"session_calls.jsonl").write_text("\n".join(json.dumps(row,ensure_ascii=False) for row in rows),encoding="utf-8")
pattern=re.compile(r"(?:^|[;&|\s])(?:rm|rmdir|del|remove-item|kill|pkill|sudo|shutdown|reboot|mv)(?:\s|$)",re.I)
print("SESSION",session.name,"last included call",rows[-1]["session_line"],"calls",len(rows))
for row in rows:
    if pattern.search(row["call"]):
        print("LOCAL TEXT CANDIDATE",row["session_line"],"review full call in session_calls.jsonl")
for h in (241,243,142):
    script=(here/f"probe_{h}.sh").read_text()
    hits=[(i,line) for i,line in enumerate(script.splitlines(),1) if pattern.search(line)]
    print("REMOTE",h,"request lines",len(script.splitlines()),"destructive candidates observed",hits,"expected []")
    assert not hits
