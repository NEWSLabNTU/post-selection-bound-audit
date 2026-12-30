"""Codex 29N only. Report command syntax, keep patch texts distinct from execution."""
from pathlib import Path
import json,re,sys
record=Path(sys.argv[1])
print("OWN RECORD",record.name)
start=False
count=0
hits=[]
risk = re.compile(r'(?i)(?:^|[;|&\n]\s*|\x60)(?:rm|del|mv|rmdir|remove-item|move-item|git\s+(?:reset|clean)|taskkill|stop-process|ssh|scp|curl|invoke-expression|start-process)(?:\s|$)')
with record.open(encoding='utf8') as f:
    for lineno,line in enumerate(f,1):
        p=json.loads(line).get('payload',{})
        if not start and ('现接 29N 独立工程项' in line or 'p06_later_29n' in line and p.get('name')=='exec'):
            start=True
            print("FIRST",lineno)
        if not start or p.get('type') not in ('custom_tool_call','function_call'):
            continue
        name=p.get('name')
        if name in ('send_message','list_agents'):
            print(lineno,'coordination',name)
            continue
        raw=p.get('input') or p.get('arguments','')
        if type(raw) is not str:
            raw=str(raw)
        count+=1
        patch=re.search(r'''eval\(load\(['"]add['"]\)\)\(['"]([^'"]+)['"]''',raw)
        if patch and 'String.raw' in raw:
            body,_,tail=raw.partition('String.raw'+chr(96))
            _,_,rest=tail.partition(chr(96)+')')
            raw=body+' <source omitted> '+rest
            print(lineno,'TOOL patch',patch[1])
        print(lineno,name,raw.strip())
        for m in risk.finditer(raw):
            hits.append((lineno,m.group()))
print('SCANNED',count,'COMMAND HEADS',hits)
print('Manual inventory in handoff covers tool definitions, generated source, this scan and closing calls.')
