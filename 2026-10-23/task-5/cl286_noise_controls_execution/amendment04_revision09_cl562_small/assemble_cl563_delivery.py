"""Final report assembly from completed local evidence; no network, tests or production import."""
from pathlib import Path
import datetime,hashlib,json,re
C=Path(__file__).resolve().parent;B=C.parent;R=C/'records'
REPORT=B/'REPORT_CL286_CL563_SMALL_F1_F2_AND_RAW_SIZE.md';DESIGN=B/'DESIGN_CL286_P14_N_SCOPE_CL563.md';SUMS=B/'SHA256SUMS_CL286_CL563_SMALL_F1_F2_AND_RAW_SIZE.txt'
LOG=Path(r'C:\Users\12254\.codex\sessions\2026\11\19\rollout-2026-11-19T18-51-17-01a1f36e-a5a2-7350-bebc-94cd46eba177.jsonl')
BOUNDARY='870a782029b0cb1ca6bdae4b3caa45cef2a88d07b1908e2aa701ccb82aff8aad'
stamp=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat()
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load(p):return json.loads(Path(p).read_bytes())
def save(p,v):
    with p.open('x',encoding='utf-8',newline='\n') as f:json.dump(v,f,ensure_ascii=False,indent=2);f.write('\n')
def write(p,s):
    with p.open('x',encoding='utf-8',newline='\n') as f:f.write(s)
def link(p,label=None):return '['+(label or p.name)+']('+p.as_posix()+')'
def block(v):return '```json\n'+json.dumps(v,ensure_ascii=False,indent=2)+'\n```'
def table(paths):return '| Path | SHA-256 |\n|---|---|\n'+''.join('| '+link(p)+' | `'+sha(p)+'` |\n' for p in sorted(paths))
before={str(p):sha(p) for p in (Path(__file__),C/'report_cl563_body.md',C/'n_design_update_r1_body.md')};save(R/'assembly_cl563.before.json',dict(at=stamp,scripts=before))
audit=load(R/'SMALL_DELIVERY_AUDIT.json');assert audit['passed']
package=load(R/'SMALL_PACKAGE_RESULT.json');approval=audit['approval'];cases=audit['cases'];query=audit['read_only']
write(DESIGN,(C/'n_design_update_r1_body.md').read_text(encoding='utf-8').replace('{{STAMP}}',stamp))
case_table='| Case | Native / comparison | Roles / crosses | Elapsed seconds | Native source |\n|---|---|---|---:|---|\n'
raw_table='| Case/role | Fault | Result | Actual write bytes | Writer peak RSS bytes | Free before | Free after | Raw resource file |\n|---|---|---|---:|---:|---:|---:|---|\n'
denied_table='| Case | stderr files examined | P14_DENIED lines in stderr | P14_DENIED in merged run.log | Source index |\n|---|---:|---:|---:|---|\n'
product_text=[];case_summary={}
for name,item in cases.items():
    local=B/('p14'+name.lower()+'c562_01');remote=R/'remote_cases'/name
    case_table+='| '+name+' | '+str(item['native']['passed'])+' / '+str(item['comparison']['passed'])+' | 15 / 6 | '+str(round(item['seconds'],6))+' | '+link(local/'records/NATIVE_RESULT.json')+' |\n'
    for resource in item['resources']:
        role=resource['role'];path=remote/'truth_run_01'/(role+'.raw_resources.json')
        raw_table+='| '+name+'/'+role+' | '+str(resource['fault'])+' | '+resource['result']['status']+' | '+str(resource['actual_stream_bytes'])+' | '+str(resource['writer_peak_rss_bytes'])+' | '+str(resource['free_before'])+' | '+str(resource['free_after'])+' | '+link(path)+' |\n'
    denied_table+='| '+name+' | '+str(len(item['stderr']))+' | '+str(sum(len(r['denied_lines']) for r in item['stderr']))+' | '+str(len(item['merged_log']['denied_lines']))+' | '+link(R/'SMALL_DELIVERY_AUDIT.json')+' |\n'
    for row in item['product_lines']:
        product_text.append(name+'/'+row['role']+'; '+link(Path(row['source']))+', line '+str(row['observed']['line_number'])+'\n\n```text\n'+row['observed']['text']+'\n```')
    case_summary[name]=dict(seconds=item['seconds'],raw=[dict(role=r['role'],fault=r['fault'],status=r['result']['status'],bytes=r['actual_stream_bytes'],writer_peak_rss_bytes=r['writer_peak_rss_bytes']) for r in item['resources']],denied_stderr=sum(len(r['denied_lines']) for r in item['stderr']),denied_merged=len(item['merged_log']['denied_lines']))
size_table='| Seed | Windows / positive | Gains per share | Shares | Gain array bytes per A | Expected complete NPZ bytes |\n|---|---|---:|---:|---:|---:|\n'+''.join('| '+r['seed']+' | '+str(r['windows'])+' / '+str(r['positive_windows'])+' | '+str(r['draws_per_share'])+' | '+str(r['shares'])+' | '+str(r['gain_array_bytes'])+' | '+str(r['expected_uncompressed_npz_bytes'])+' |\n' for r in query['raw_size'])
package_text=block(dict(candidate=package['candidate_identity']['candidate'],reference=package['candidate_identity']['reference'],expected_files=package['candidate_identity']['expected_count'],observed_files=package['candidate_identity']['observed_count'],compiled_files=package['compiled_files'],payload_files=package['payload_files'],manifest_sha256=package['manifest_sha256'],uploader_sha256=package['uploader_sha256'],driver_sha256=package['driver_sha256'],lock_holder_sha256=package['lock_holder_sha256']))
approval_text=block(dict(path=str(C/'APPROVAL_SMALL_CL562.json'),sha256=sha(C/'APPROVAL_SMALL_CL562.json'),not_before_utc=approval['not_before_utc'],expires_at_utc=approval['expires_at_utc'],ruling_sha256=approval['ruling_sha256'],small_fixture_during_cl308_authorized=approval['small_fixture_during_cl308_authorized'],N_authorized=approval['N_authorized']))
training=block(dict(observed_at=query['at'],process=query['process'],end_record=query['end_record'],timing_log=query['timing_log'],contents_read=query['training_file_contents_read'],signals_sent=query['signals_sent']))
issue=block(load(R/'READONLY_RETRY_REASON.json'))+'\n\nFirst raw stderr: '+link(R/'readonly.supervisor.stderr.txt')+' (`'+sha(R/'readonly.supervisor.stderr.txt')+'`). Diagnosis: '+link(R/'readonly_diagnosis.supervisor.stdout.txt')+'. Retry output: '+link(R/'readonly_r1_query.stdout.txt')+'.'
calls=[];boundaries=[]
with LOG.open(encoding='utf-8') as f:
    for number,line in enumerate(f,1):
        row=json.loads(line);p=row.get('payload',{});assistant=(p.get('type')=='message' and p.get('role')=='assistant') or p.get('type')=='agent_message'
        msg=p.get('message') or ''.join(c.get('text','') for c in p.get('content',[]) if isinstance(c,dict))
        if assistant and BOUNDARY in msg and msg.strip().startswith('\u5df2\u4fdd\u5b58\uff1a'):boundaries.append((number,row.get('timestamp')))
        if p.get('type') in ('function_call','custom_tool_call'):calls.append(dict(line=number,timestamp=row.get('timestamp'),payload=p))
assert boundaries,'previous delivery boundary missing'
start,started=boundaries[-1];calls=[r for r in calls if r['line']>start]
pattern=re.compile(r'\b(?:rm|rmdir|mv|kill|taskkill|Stop-Process|Remove-Item|Move-Item|Set-Content|Out-File)\b|unlink|os\.(?:rename|replace|_exit)|write_(?:text|bytes)|apply_patch|open\([^\n]{0,180}[\x22\x27][wax][bt]?|exec_command|\.py\b',re.I)
matches=[]
for row in calls:
    hits=sorted(set(m.group(0) for m in pattern.finditer(json.dumps(row['payload'],ensure_ascii=False))))
    if hits:matches.append(dict(**row,matched_tokens=hits))
scan=dict(source=str(LOG),boundary_report_sha256=BOUNDARY,boundary_line=start,boundary_timestamp=started,scan_at=stamp,last_included_line=calls[-1]['line'] if calls else start,total_calls=len(calls),matched_calls=len(matches),matches=matches,subagents_used=False)
save(R/'TOOL_SCAN_CL563.json',scan)
with (R/'ALL_TOOL_CALLS_CL563.jsonl').open('x',encoding='utf-8',newline='\n') as f:
    for row in calls:f.write(json.dumps(row,ensure_ascii=False)+'\n')
summary=dict(at=stamp,status='F1/F2 completed and passed; N not started',cases=case_summary,raw_sizes=query['raw_size'],candidate_files=package['candidate_identity']['observed_count'],checks=len(audit['checks']),pure_missing_field_calls=audit['missing_raw_pure']['pure_function_calls'],query_tool_failures=1,query_retries=1,small_sequence_retries=0,design_sha256=sha(DESIGN));save(R/'DELIVERY_SUMMARY_CL563.json',summary)
paths=set(p for p in C.rglob('*') if p.is_file())|{DESIGN}
for n in ('p14f1c562_01','p14f2c562_01'):paths.update(p for p in (B/n).rglob('*') if p.is_file())
scantext='Own session log '+str(LOG)+'. Previous final boundary line '+str(start)+' ('+str(started)+'); through line '+str(scan['last_included_line'])+', including this assembly invocation. All '+str(len(calls))+' tool calls retained; '+str(len(matches))+' lexical/script matches reproduced below. No sampling; zero subagents.'
raw='\n\n'.join('Log line '+str(r['line'])+'\n\n```json\n'+json.dumps(r,ensure_ascii=False,indent=2)+'\n```' for r in matches)
values=dict(STAMP=stamp,STATUS='F1/F2 均完成并通过各自比较；候选原件及正式日志未变；N 不启动。',PACKAGE=package_text,APPROVAL=approval_text,CASE_TABLE=case_table,RAW_TABLE=raw_table,DENIED=denied_table,PRODUCT_LINES='\n\n'.join(product_text),PURE=block(audit['missing_raw_pure']),RAW_SIZE=size_table,TRAINING=training,DESIGN_LINK=link(DESIGN),DESIGN_SHA=sha(DESIGN),TOOL_ISSUE=issue,AUDIT_SUMMARY='Saved delivery audit printed '+str(len(audit['checks']))+' observations and expectations; all equal. Source: '+link(R/'delivery_audit.supervisor.stdout.txt')+'; structured results: '+link(R/'SMALL_DELIVERY_AUDIT.json')+'.',SCAN_SUMMARY=scantext,INDEX=table(paths),SCAN_RAW=raw)
body=re.sub(r'\{\{([A-Z0-9_]+)\}\}',lambda m:values[m.group(1)],(C/'report_cl563_body.md').read_text(encoding='utf-8'))
write(REPORT,body)
after={p:sha(p) for p in before};save(R/'assembly_cl563.after.json',dict(at=datetime.datetime.now().isoformat(),scripts=after,unchanged=before==after,report_sha256=sha(REPORT),design_sha256=sha(DESIGN)))
assert before==after
allfiles=set(p for p in C.rglob('*') if p.is_file())|{REPORT,DESIGN}
for n in ('p14f1c562_01','p14f2c562_01'):allfiles.update(p for p in (B/n).rglob('*') if p.is_file())
write(SUMS,''.join(sha(p)+'  '+p.as_posix()+'\n' for p in sorted(allfiles)))
delivery=dict(report=dict(path=str(REPORT),sha256=sha(REPORT)),design=dict(path=str(DESIGN),sha256=sha(DESIGN)),manifest=dict(path=str(SUMS),sha256=sha(SUMS),files=len(allfiles)),scan=dict(calls=len(calls),matches=len(matches),boundary_line=start),status='F1/F2 passed; N not started')
save(R/'DELIVERY_CL563.json',delivery);print(json.dumps(delivery,ensure_ascii=True,indent=2))
