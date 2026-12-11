from pathlib import Path
import json,re
here=Path(__file__).resolve().parent
session=Path.home()/".codex/sessions/2026/11/27/rollout-2026-11-27T22-19-48-01a21d60-6e47-7df3-841c-6a0fe0557215.jsonl"
active=False
calls=[]
for n,line in enumerate(session.read_text(encoding="utf-8").splitlines(),1):
    event=json.loads(line)
    p=event.get("payload",{})
    if p.get("role")=="user" and "New Task:" in str(p.get("content")) and "DISPATCH_CL678" in str(p.get("content")): active=True
    if active and p.get("type") in ("custom_tool_call","function_call"):
        calls.append(dict(line=n,tool=p.get("name"),call=p.get("input",p.get("arguments",""))))
(here/"calls.jsonl").write_text("\n".join(json.dumps(c,ensure_ascii=False) for c in calls),encoding="utf8")
rx=re.compile(r"(?im)(?:^|[;|]\s*|\bcmd:\s*[\x22\x27\x60])(?:rm|del|rmdir|move-item|remove-item|sudo|pkill|kill|ssh|scp)\s")
print("Recorded calls",len(calls),"through session line",calls[-1]["line"] if calls else 0)
print("Command-position destructive or direct SSH candidates", [c["line"] for c in calls if rx.search(c["call"])])
