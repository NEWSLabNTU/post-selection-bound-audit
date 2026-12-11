"""Bounded Codex parent-call and exact SSH-request audit for NAS preparation."""
from hashlib import sha256
import json,re,sys
from pathlib import Path

transcript=Path(sys.argv[1]);start=end=None;calls=[]
for n,line in enumerate(transcript.open(encoding='utf-8'),1):
    row=json.loads(line);body=row.get('payload') or {}
    if start is None and '负责人已确认以下裁定并授权推进正式启动' in line:start=n
    if start is None or row.get('type')!='response_item':continue
    if body.get('type') in ('function_call','custom_tool_call'):
        raw=body.get('input',body.get('arguments',''))
        if not isinstance(raw,str):raw=json.dumps(raw,ensure_ascii=False)
        calls.append(dict(line=n,name=body.get('name'),arguments=raw))
    if body.get('type') in ('function_call_output','custom_tool_call_output') and '[ssh_log] #1978 host=10.2.15.142 rc=0' in json.dumps(body.get('output','')):
        end=n;break
if start is None or end is None:raise ValueError('production authority or first-progress endpoint absent')
task=Path(__file__).resolve().parents[1]
log=task.parent/'cl471_wayformer_training/remote/ssh142_log'
mapping={1974:'preflight_s06_record_only_142.sh',1975:'prepare_s06_record_staging_142.sh',1976:'verify_s06_record_release_142.sh',1977:'start_s06_record_r4_142.sh',1978:'read_s06_production_progress_142.sh'}
ssh=[]
for number,name in mapping.items():
    directory=log/(str(number)+'_10.2.15.142')
    raw=(directory/'request.txt').read_bytes();meta=json.loads((directory/'meta.json').read_bytes())
    expected=(task/'records'/name).read_bytes()
    if raw!=expected.decode('utf-8').replace('\n','\r\n').encode('utf-8') or meta['rc']!=0 or sha256(expected).hexdigest()!=meta['request_sha256']:raise ValueError('SSH request differs')
    ssh.append(dict(number=number,script='records/'+name,request=str(directory/'request.txt'),
        request_lines=len(expected.splitlines()),meta=str(directory/'meta.json'),sha256=meta['request_sha256'],
        start=meta['start'],end=meta['end'],rc=meta['rc']))
matches=[]
for call in calls:
    for label,pattern in [('process_signal',r'\b(?:kill|pkill|Stop-Process|terminate)\b'),
                          ('delete_move',r'\b(?:Remove-Item|Move-Item|rm|rmdir|unlink)\b')]:
        hits=re.findall(pattern,call['arguments'],re.I)
        if hits:matches.append(dict(line=call['line'],kind=label,hits=hits))
record=dict(schema='cl807-s06-launch-codex-audit-v1',transcript=str(transcript),first_request_occurrence=start,
    endpoint=end,calls=calls,ssh_requests=ssh,keyword_matches=matches,subagents=0,
    coverage='Parent tool arguments from the first saved incoming formal-production authorization through the returned first-production progress. Compaction replacement histories are not counted twice. Each raw request matches the wrapper Windows write_text newline translation, and each launch metadata SHA matches original saved script bytes. The first scanner rejected the log newline translation, before any server action; r2 checks that exact writer transformation without weakening the launch digest comparison. SFTP is separately bound by its batch and output. Later local delivery/gate construction is outside this endpoint.',
    limitations='A keyword match is not a destructive action. The only detached production submission is SSH 1977; original MTR and old files are not modified. TemporaryDirectory cleans new local comparison fixtures. Tool metadata and session-level references are not scientific data reads. Later report/gate work is outside this endpoint.')
out=task/'records/S06_LAUNCH_SESSION_AUDIT.json'
with out.open('x',encoding='utf-8',newline='\n') as f:f.write(json.dumps(record,ensure_ascii=False,sort_keys=True,indent=2)+'\n')
print('CL807_S06_LAUNCH_SESSION_AUDIT',json.dumps(dict(first=start,last=end,parent_calls=len(calls),
    ssh_requests=len(ssh),keyword_matches=matches,subagents=0),ensure_ascii=False))
