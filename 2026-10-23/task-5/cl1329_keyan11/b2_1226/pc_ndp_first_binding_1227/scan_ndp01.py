from pathlib import Path
import re,json
log=Path('C:/Users/12254/.codex/sessions/2026/12/15/rollout-2026-12-15T21-04-44-01a279ce-2ada-7b43-a86a-dfd5b1985e6f.jsonl')
marker='新单只接前次已交的 NDPNet 首颗受托接口缺口'.encode()
risk=re.compile(r'(?i)(?<![\w.-])(?:rm|del|rmdir|remove-item|move-item|erase|unlink|rmtree|git\s+(?:push|reset|clean)|kill|stop-process|truncate|ssh|scp|curl|wget)(?![\w.-])')
first=last=0
calls=[]
with log.open('rb') as f:
    for n,b in enumerate(f,1):
        last=n
        if not first and marker in b:first=n
        if not first or b'call"' not in b:continue
        try: item=json.loads(b)['payload']
        except (ValueError,KeyError): continue
        if not isinstance(item,dict) or item.get('type') not in ('custom_tool_call','function_call'):continue
        arg=str(item.get('input',item.get('arguments','')))
        words=sorted(set(m.group() for m in risk.finditer(arg)))
        names=sorted(set(re.findall(r'[\w.-]+\.(?:py|md|txt|ps1|jsonl|json|diff)\b',arg)))
        calls.append((n,item.get('name'),words,names))
print('Codex own record',log,'range',first,last,'calls',len(calls))
for c in calls: print('operation',*c)
print('Risk lexemes observed',[(n,w) for n,_,w,_ in calls if w],'expected no destructive operation. Inspect literals manually.')
print('Marker observed',bool(first),'expected',True)
if not first: raise SystemExit(1)
