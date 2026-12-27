# Supplement audit.py: reset only on the first dispatch, not its later quoted text.
from pathlib import Path
import re,json
p=next((Path.home()/'.codex/sessions/2026/12/14').glob('*01a27483-73bf-7a93-9cc9-e91ebdeb2a23.jsonl'))
on=False
print('source',p.name,'scope first CL1315 WF dispatch to scan, lexical only, excludes nested expansions and outputs')
for i,line in enumerate(p.open(encoding='utf8'),1):
 if not on and 'Implement exact qualification order' in line:on=True;print('from',i)
 if not on:continue
 q=json.loads(line).get('payload',{})
 if q.get('type') not in ('custom_tool_call','function_call'):continue
 s=str(q.get('input',q.get('arguments','')))
 print(i,q.get('name'),re.findall(r'(?i)\b(?:Remove-Item|Move-Item|rmdir|unlink|rm|kill-session|ssh|scp|sudo)\b',s),'expected [] except scanner literals')
