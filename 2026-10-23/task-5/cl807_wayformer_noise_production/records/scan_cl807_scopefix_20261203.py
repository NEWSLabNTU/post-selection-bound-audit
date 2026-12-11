"""Audit parent tool calls for the user-authorized scope-process repair."""
import json
from pathlib import Path
import re
import sys

path=Path(sys.argv[1])
terminal='[ssh_log] #'+sys.argv[2]+' host=10.2.15.142 rc=0'
calls=[]
start=end=None
for n,line in enumerate(path.open(encoding='utf-8'),1):
    event=json.loads(line)
    body=event.get('payload') or {}
    if body.get('type')=='message' and body.get('role')=='user':
        text=' '.join(part.get('text','') for part in body.get('content',[]))
        if text.strip()=='请立即修正然后重新绑定入口后接续':
            start=n
            calls=[]
    if start is None or event.get('type')!='response_item':continue
    if body.get('type') in ('function_call','custom_tool_call'):
        raw=body.get('input',body.get('arguments',''))
        if not isinstance(raw,str):raw=json.dumps(raw,ensure_ascii=False)
        calls.append((n,body.get('name'),raw))
    if body.get('type') in ('function_call_output','custom_tool_call_output'):
        if terminal in json.dumps(body.get('output','')):
            end=n
            break
if start is None or end is None:
    raise ValueError(f'current marker or terminal output absent: {start=} {end=}')
print(f'CL807_SCOPEFIX_SCAN user_line={start} final_output_line={end} parent_calls={len(calls)}')
totals={k:0 for k in ('process_signal','delete_move','write','retrieval')}
for n,name,raw in calls:
    print('CALL',n,name)
    for index,line in enumerate(raw.splitlines(),1):
        for label,pattern in (
            ('process_signal',r'\b(?:kill|pkill|Stop-Process|terminate)\b'),
            ('delete_move',r'\b(?:Remove-Item|Move-Item|rm|rmdir|unlink)\b'),
            ('write',r'apply_patch|Tee-Object|Out-File|CreateNew'),
            ('retrieval',r'\brg\b|Get-ChildItem')):
            hits=re.findall(pattern,line,re.I)
            if hits:
                totals[label]+=len(hits)
                print(label,'input_line='+str(index),repr(hits),line[:600])
print('CL807_SCOPEFIX_SCAN_COUNTS',json.dumps(totals,sort_keys=True))
print('Scope: current user request through specified remote status. Parent calls are audited; SSH wrapper internals use the saved original records. No subagent calls were made.')
