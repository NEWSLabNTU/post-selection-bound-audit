import json,re
from pathlib import Path
root=Path(__file__).resolve().parent
sessions=Path.home()/'.codex/sessions/2026/11/24'
calls=[];files=[]
pattern=re.compile(r'\b(?:Remove-Item|rmdir|rm\s+-rf|git\s+(?:reset|clean)|Stop-Process|sudo)\b',re.I)
for p in sessions.glob('*01a20be8-89b2-7193-bcf0-693a18d388ca*.jsonl'):
    for num,line in enumerate(p.open(encoding='utf8'),1):
        if not line.startswith('{"timestamp":"2026-11-30T17:'):continue
        row=json.loads(line)
        if row['timestamp']<'2026-11-30T17:13:59Z':continue
        q=row.get('payload',{})
        if row.get('type')!='response_item' or q.get('type') not in ('function_call','custom_tool_call'):continue
        raw=q.get('arguments',q.get('input',''))
        if not isinstance(raw,str):raw=json.dumps(raw,ensure_ascii=False)
        calls.append(dict(source=p.name,line=num,time=row['timestamp'],tool=q.get('name'),command=raw,hits=pattern.findall(raw)))
(root/'HQ_CALL_SCAN.json').write_text(json.dumps(calls,ensure_ascii=False,indent=2),encoding='utf8')
print('calls',len(calls),'lexical matches',sum(bool(c['hits']) for c in calls))
