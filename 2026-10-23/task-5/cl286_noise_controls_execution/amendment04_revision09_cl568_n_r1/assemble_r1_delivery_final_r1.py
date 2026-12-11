"""Local final delivery, full own-session scan; never opens the formal log."""
from pathlib import Path
import datetime,hashlib,json,re
C=Path(__file__).resolve().parent;B=C.parent;R=C/'records'
REPORT=B/'REPORT_CL286_CL568_N_R1_FOR_REVIEW.md';SUMS=B/'SHA256SUMS_CL286_CL568_N_R1.txt'
LOG=Path(r'C:\Users\12254\.codex\sessions\2026\11\19\rollout-2026-11-19T18-51-17-01a1f36e-a5a2-7350-bebc-94cd46eba177.jsonl')
BOUNDARY='e94fbe933f876fa6973c1b1f544b7038eb32fd10157f41bf6bda017c0bdca3fc'
stamp=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat()
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
load=lambda p:json.loads(Path(p).read_bytes())
def write(p,s):
    with p.open('x',encoding='utf-8',newline='\n') as f:f.write(s)
def save(p,v):write(p,json.dumps(v,ensure_ascii=False,indent=2)+'\n')
def link(p):p=Path(p);return '['+p.name+']('+p.as_posix()+')'
def block(v):return '```json\n'+json.dumps(v,ensure_ascii=False,indent=2)+'\n```'
before={str(p):sha(p) for p in (Path(__file__),C/'report_body.md')};save(R/'assembly.before.json',dict(at=stamp,scripts=before))
audit=load(R/'FINAL_AUDIT.json');assert audit['passed']
verification=[]
for row in load(R/'STATIC_COMPILE.json')['files']:
    observed=sha(row['path']);verification.append(dict(path=row['path'],expected=row['sha256'],observed=observed));assert observed==row['sha256']
save(R/'assembly_identity.json',dict(passed=True,files=verification))
calls=[];bounds=[];rawrows=[]
with LOG.open(encoding='utf-8') as f:
    for i,line in enumerate(f,1):
        row=json.loads(line);p=row.get('payload',{});rawrows.append((i,row))
        assistant=(p.get('type')=='message' and p.get('role')=='assistant') or p.get('type')=='agent_message'
        msg=p.get('message') or ''.join(c.get('text','') for c in p.get('content',[]) if isinstance(c,dict))
        if assistant and BOUNDARY in msg and msg.strip().startswith('已保存：'):bounds.append((i,row.get('timestamp')))
        if p.get('type') in ('function_call','custom_tool_call'):calls.append(dict(line=i,timestamp=row.get('timestamp'),payload=p))
assert bounds,'previous delivered final boundary missing'
start,started=bounds[-1];calls=[r for r in calls if r['line']>start];assert calls
assert 'assemble_r1_delivery_final_r1.py' in json.dumps(calls[-1]),'final assembly invocation absent from log'
pattern=re.compile(r'\b(?:rm|rmdir|mv|kill|taskkill|Stop-Process|Remove-Item|Move-Item|Set-Content|Out-File)\b|unlink|os\.(?:rename|replace|_exit)|write_(?:text|bytes)|apply_patch|exec_command|\.py\b',re.I)
matches=[r for r in calls if pattern.search(json.dumps(r['payload'],ensure_ascii=False))]
scope=dict(source=str(LOG),boundary_line=start,boundary_time=started,boundary_sha256=BOUNDARY,last_line=calls[-1]['line'],total_calls=len(calls),matched=len(matches),subagents_used=False)
save(R/'TOOL_SCAN_CL568.json',dict(scope=scope,matches=matches))
write(R/'ALL_TOOL_CALLS_CL568.jsonl',''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in calls))
errors=[]
for i,row in rawrows:
    if i<=start:continue
    p=row.get('payload',{})
    if p.get('type') in ('function_call_output','custom_tool_call_output'):
        value=str(p.get('output',''))
        if any(s in value for s in ('Cannot find path','Get-Content:','Error:','rejected','denied')):errors.append(dict(line=i,row=row))
save(R/'AUXILIARY_TOOL_ERRORS.json',errors)
ssh=[]
for p in sorted((R/'server_probe').rglob('*.before.json')):
    r=load(p)
    if 'argv' in r:ssh.append(dict(record=str(p),argv=r['argv'],at=r['at']))
save(R/'PROBE_SSH_INVENTORY.json',dict(count=len(ssh),calls=ssh))
sources='| File | Old SHA-256 | New SHA-256 | Unchanged / Diff |\n|---|---|---|---|\n'
for r in audit['source_scope']:sources+='| '+r['name']+' | `'+str(r['old_sha256'])+'` | `'+r['new_sha256']+'` | '+str(r['equal'])+'; '+link(r['diff'])+' |\n'
changes='| File | Old SHA-256 | New SHA-256 | Diff / reason |\n|---|---|---|---|\n'
for r in load(R/'BUILD_RESULT.json')['changes']:changes+='| '+link(r['new'])+' | `'+r['old_sha256']+'` | `'+r['new_sha256']+'` | '+link(r['diff'])+'; '+r['reason']+' |\n'
for r in audit['additional_changes']:changes+='| '+r['name']+' | `'+str(r.get('old_sha256'))+'` | `'+r['sha256']+'` | '+link(r['diff'])+' |\n'
files=sorted(p for p in C.rglob('*') if p.is_file())
index='| Absolute path | SHA-256 |\n|---|---|\n'+''.join('| ['+str(p)+']('+p.as_posix()+') | `'+sha(p)+'` |\n' for p in files)
summary=dict(candidate_originals=len(audit['candidate']),candidate_payload_copies=len(audit['candidate_copies']),n_sources=len(audit['source_scope']),unchanged_original_sources=sum(r['equal'] for r in audit['source_scope']),compiled_count=audit['compiled_count'],additional_compile_record=str(R/'STATIC_ASSEMBLY_FINAL.json'),audit_record=str(R/'FINAL_AUDIT.json'),audit_sha256=sha(R/'FINAL_AUDIT.json'),executed=['build_r1.py','test_retry.py','build_probe_bundle.py','run_probe.py','audit_r1.py','finalize_assembly_script.py (failed; retained)','diagnose_assembly_encoding.py','finalize_assembly_script_r1.py','assemble_r1_delivery_final_r1.py'],approval_generator_executed=False,N_executed=False)
values=dict(STAMP=stamp,PROBE=block(load(R/'server_probe/RESULT.json')),RETRY=block(load(R/'retry_tests/RESULT.json')),AUDIT_SUMMARY=block(summary),SOURCES=sources,CHANGES=changes,COMPILE_LINK=link(R/'STATIC_COMPILE.json'),SSH_INDEX=link(R/'PROBE_SSH_INVENTORY.json'),TOOL_ERRORS=link(R/'AUXILIARY_TOOL_ERRORS.json'),SCAN=block(scope)+'\n\n'+link(R/'ALL_TOOL_CALLS_CL568.jsonl')+'；'+link(R/'TOOL_SCAN_CL568.json'),INDEX=index,RAW='\n\n'.join('Log line '+str(r['line'])+'\n\n'+block(r) for r in matches))
body=re.sub(r'\{\{([A-Z_]+)\}\}',lambda m:values[m.group(1)],(C/'report_body.md').read_text(encoding='utf-8'));write(REPORT,body)
after={p:sha(p) for p in before};assert before==after;save(R/'assembly.after.json',dict(scripts=after,unchanged=True,report_sha256=sha(REPORT)))
save(R/'assembly.result.json',dict(passed=True,report=str(REPORT),report_sha256=sha(REPORT),scan=scope))
paths=sorted(set(p for p in C.rglob('*') if p.is_file())|{REPORT});write(SUMS,''.join(sha(p)+'  '+p.as_posix()+'\n' for p in paths))
for p in paths:assert sha(p) in SUMS.read_text(encoding='utf-8')
delivery=dict(report=dict(path=str(REPORT),sha256=sha(REPORT)),manifest=dict(path=str(SUMS),sha256=sha(SUMS),files=len(paths)),status='CL568 N r1 review package; authorized probe passed; stopped before N approval/upload/preparation/run')
save(R/'DELIVERY_CL568.json',delivery);print('DELIVERY '+json.dumps(delivery,ensure_ascii=True),flush=True)
