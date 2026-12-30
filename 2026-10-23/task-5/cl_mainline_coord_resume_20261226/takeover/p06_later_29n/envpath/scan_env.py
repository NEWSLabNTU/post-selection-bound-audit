"""Static command-boundary scan of this task's own Codex history, from envpath setup."""
from pathlib import Path
import json
import re
import sys
path = Path(sys.argv[1])
print('OWN RECORD',path.name)
started=False
n=0
hits=[]
risk = re.compile(r'(?i)(?:^|[;|&\n]\s*|\x60)(?:rm|del|mv|rmdir|remove-item|move-item|git\s+(?:reset|clean)|taskkill|stop-process|ssh|scp|curl|invoke-expression|start-process)(?:\s|$)')
with path.open(encoding='utf8') as f:
    for lineno,line in enumerate(f,1):
        p=json.loads(line).get('payload',{})
        if p.get('type') not in ('custom_tool_call','function_call'):
            continue
        name=p.get('name')
        raw=p.get('input') or p.get('arguments','')
        if type(raw) is not str:
            raw=str(raw)
        if not started and 'envpath' in raw and 'store(' in raw and name=='exec':
            started=True
            print('FIRST',lineno)
        if not started:
            continue
        if name in ('send_message','list_agents'):
            print(lineno,'coordination',name)
            continue
        n+=1
        patch=re.search(r'''eval\(load\(['"]add['"]\)\)\(['"]([^'"]+)['"]''',raw)
        if patch and 'String.raw' in raw:
            body,_,tail=raw.partition('String.raw'+chr(96))
            _,_,rest=tail.partition(chr(96)+')')
            raw=body+' <source omitted> '+rest
            print(lineno,'TOOL patch',patch[1])
        print(lineno,name,raw.strip())
        for m in risk.finditer(raw):
            hits.append((lineno,m.group()))
print('SCANNED',n,'COMMAND HEADS',hits)
print('Patch payloads are separate source files. See handoff for closing calls.')
