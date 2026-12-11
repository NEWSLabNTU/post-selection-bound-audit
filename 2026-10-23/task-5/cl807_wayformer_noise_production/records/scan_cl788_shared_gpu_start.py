"""Audit the current shared-GPU instruction interval in this Codex rollout."""
import json
from pathlib import Path
import re
import sys

source=Path(sys.argv[1])
start=None
calls=[]
through=None
for n,line in enumerate(source.open(encoding='utf-8'),1):
    obj=json.loads(line)
    item=obj.get('payload') or {}
    kind=item.get('type')
    if kind=='message' and item.get('role')=='user':
        body=' '.join(x.get('text','') for x in item.get('content',[]))
        if '无需等GPU完全空闲' in body and body.lstrip().startswith('**CL788'):
            start=n
    if start is None or obj.get('type')!='response_item':
        continue
    if kind in ('function_call','custom_tool_call'):
        body=item.get('input',item.get('arguments',''))
        if not isinstance(body,str):
            body=json.dumps(body,ensure_ascii=False)
        calls.append((n,item.get('name'),body))
    if kind in ('function_call_output','custom_tool_call_output'):
        if '[ssh_log] #1580 host=10.2.15.142 rc=0' in json.dumps(item.get('output',''),ensure_ascii=False):
            through=n
            break
if start is None or through is None:
    raise ValueError(f'exact instruction and readback required; observed {start=} {through=}')
print(f'CURRENT_SHARED_GPU user_line={start} terminal_readback_line={through} parent_calls={len(calls)}')
for n,name,body in calls:
    print(f'CALL {n} {name}')
    for i,line in enumerate(body.splitlines(),1):
        for label,pattern in (
            ('process_signal',r'\b(?:kill|pkill|killall|Stop-Process|terminate)\b'),
            ('delete_move',r'\b(?:rm|rmdir|mv|Remove-Item|Move-Item|unlink)\b'),
            ('write',r'\b(?:apply_patch|Tee-Object|write_bytes|write_text)\b'),
            ('retrieval',r'\brg\b|\bGet-ChildItem\b')):
            hits=re.findall(pattern,line,re.I)
            if hits:
                print(f' {label} input_line={i} hits={hits!r} text={line[:500]}')
print('Parent tools only. Original program internals, Python heredocs and saved helper calls require manual reconciliation with task scripts and wrapper requests.')
