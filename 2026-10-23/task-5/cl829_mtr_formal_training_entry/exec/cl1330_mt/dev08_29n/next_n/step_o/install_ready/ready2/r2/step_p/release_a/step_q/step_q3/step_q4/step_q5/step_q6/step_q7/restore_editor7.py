import hashlib,json,sys
from pathlib import Path
here=Path(__file__).resolve().parent
session=Path(r"C:\Users\12254\.codex\sessions\2026\12\14\rollout-2026-12-14T20-15-59-01a2747b-2e5c-7e52-aacc-9b289c34a491.jsonl")
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(label,a,b):
    print(label,"observed=",a,"expected=",b,flush=True)
    if a!=b:raise SystemExit(1)
ck("self",sha(Path(__file__).read_bytes()),sys.argv[1])
ck("thread",session.name.endswith("-01a2747b-2e5c-7e52-aacc-9b289c34a491.jsonl"),True)
print("scope",session.name,"only Q7 tool call metadata and unsaved checker draft")
seen=False
with session.open("rb") as f:
    for n,raw in enumerate(f,1):
        if not seen and not (b'889e2c960834cd95' in raw or b'intake_link7' in raw or b'heck7' in raw):continue
        if b'response_item' not in raw:continue
        try:e=json.loads(raw)
        except ValueError:continue
        p=e.get('payload',{})
        if not isinstance(p,dict):continue
        if p.get("type") not in ("function_call","custom_tool_call"):continue
        s=p.get("input") or p.get("arguments","")
        if not isinstance(s,str):continue
        if "889e2c960834cd95" in s or "intake_link7" in s:seen=True
        if not seen:continue
        if "restore_editor7" in s:break
        print(n,p.get("name"),p.get("call_id"),len(s),s[:78].replace("\n"," "))
        if 'check7' in s and ('store(' in s or 'verify_7.py' in s) and len(s)>800:
            print("EDITOR",n,json.dumps(s,ensure_ascii=True))
ck("self",sha(Path(__file__).read_bytes()),sys.argv[1])
