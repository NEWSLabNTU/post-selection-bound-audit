"""Parent-call audit for the final research-core handover request."""
import json,re
from pathlib import Path
import sys

source=Path(sys.argv[1]);start=end=None;calls=[];files=set()
for n,line in enumerate(source.open(encoding='utf-8'),1):
    row=json.loads(line);p=row.get('payload') or {}
    if p.get('type')=='message' and p.get('role')=='user':
        s=' '.join(x.get('text','') for x in p.get('content',[]))
        if s.strip().startswith('好的，那现在请你调用research-core来完成剩下的最终证据汇总'):
            start=n;calls=[];files=set()
    if start is None or row.get('type')!='response_item':continue
    if p.get('type') in ('function_call','custom_tool_call'):
        raw=p.get('input',p.get('arguments',''))
        if not isinstance(raw,str):raw=json.dumps(raw,ensure_ascii=False)
        calls.append((n,p.get('name'),raw))
        files.update(re.findall(r"[A-Za-z0-9_./\\:-]+\.(?:py|sh|md|json|txt|csv|npz|sftp)",raw))
    if p.get('type') in ('function_call_output','custom_tool_call_output') and '[ssh_log] #1959 host=10.2.15.142 rc=0' in json.dumps(p.get('output','')):
        end=n;break
if start is None or end is None:raise ValueError('current request or endpoint absent')
print('CL807_FINAL_SCAN',json.dumps(dict(user_line=start,end_line=end,parent_calls=len(calls),source=str(source)),ensure_ascii=False))
for n,name,raw in calls:
    print('CALL',n,name)
    for label,regex in [('process_signal',r'\b(?:kill|pkill|Stop-Process|terminate)\b'),('delete_move',r'\b(?:Remove-Item|Move-Item|rm|rmdir|unlink)\b')]:
        hits=re.findall(regex,raw,re.I)
        if hits:print('HIT',label,n,hits)
print('REFERENCED_PATH_TOKENS',json.dumps(sorted(files),ensure_ascii=False))
print('Limits: parent tool arguments only; embedded source strings may match audit keywords. Saved scripts and SSH 1957-1959 reconcile actual target actions. No subagents. Later local document construction, gates and digest outputs are outside this endpoint.')
