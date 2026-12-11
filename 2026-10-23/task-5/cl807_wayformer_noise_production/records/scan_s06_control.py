"""Record the bounded control-preparation parent-call audit."""
import json,re,sys
from pathlib import Path

p=Path(sys.argv[1]);start=end=None;calls=[]
for n,line in enumerate(p.open(encoding='utf-8'),1):
    r=json.loads(line);body=r.get('payload') or {}
    if start is None and '负责人已决定按原 CL807 WALK 推进 06' in line:start=n
    if start is None or r.get('type')!='response_item':continue
    if body.get('type') in ('function_call','custom_tool_call'):
        raw=body.get('input',body.get('arguments',''))
        if not isinstance(raw,str):raw=json.dumps(raw,ensure_ascii=False)
        calls.append((n,body.get('name'),raw))
    if body.get('type') in ('function_call_output','custom_tool_call_output') and '[ssh_log] #1966 host=10.2.15.142 rc=0' in json.dumps(body.get('output','')):
        end=n;break
if start is None or end is None:raise ValueError('coordination request or diagnosis endpoint absent')
print('CL807_S06_CONTROL_SCAN',json.dumps(dict(source=str(p),first_request_occurrence=start,diagnosis_output=end,parent_calls=len(calls))))
for n,name,raw in calls:
    print('CALL',n,name)
    for tag,regex in [('process_signal',r'\b(?:kill|pkill|Stop-Process|terminate)\b'),('delete_move',r'\b(?:Remove-Item|Move-Item|rm|rmdir|unlink)\b')]:
        hits=re.findall(regex,raw,re.I)
        if hits:print('MATCH',n,tag,hits)
print('Coverage: parent arguments after first saved occurrence of the coordination request through SSH 1966; wrapper internals use their saved requests. No subagents. Imports and TemporaryDirectory cleanup are not shell commands. Local handover/gate construction after the endpoint is not covered.')
