"""Report assembly only: retained evidence and own-call audit, no test/retry/network."""
from pathlib import Path
import datetime,hashlib,json,re
C=Path(__file__).resolve().parent;B=C.parent;R=C/'records'
REPORT=B/'REPORT_CL286_CL560_P7_SOURCE_COMPARISON_AND_P14_DRAFT_STOP.md'
DESIGN=B/'DESIGN_CL286_REVISION_09_FULL_SEQUENCE_CL560.md'
SUMS=B/'SHA256SUMS_CL286_CL560_P7_SOURCE_COMPARISON_AND_P14_DRAFT_STOP.txt'
LOG=Path(r'C:\Users\12254\.codex\sessions\2026\11\19\rollout-2026-11-19T18-51-17-01a1f36e-a5a2-7350-bebc-94cd46eba177.jsonl')
BOUNDARY='e5fc22a8b111710c0809a0ab17db0d6d8807e4ead7bab1ad2e5190baae4dee27'
stamp=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat()
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load(p):return json.loads(Path(p).read_bytes())
def save(p,v):
    with p.open('x',encoding='utf-8',newline='\n') as f:json.dump(v,f,ensure_ascii=False,indent=2);f.write('\n')
def write(p,s):
    with p.open('x',encoding='utf-8',newline='\n') as f:f.write(s)
def link(p,label=None):return '['+(label or p.name)+']('+p.as_posix()+')'
def table(paths):return '| Path | SHA-256 |\n|---|---|\n'+''.join('| '+link(p)+' | `'+sha(p)+'` |\n' for p in sorted(paths))
assembly_before={str(p):sha(p) for p in (Path(__file__),C/'report_body.md',C/'design_body.md')}
save(R/'assembly.before.json',dict(at=stamp,scripts=assembly_before,scope='report assembly only, no execution/import/compile of P14'))
p7=load(R/'P7_RESULT.json');timing=load(R/'P7_TIMING.json');allowed=load(R/'P7_ALLOWED_READS.json');comparison=load(R/'PRODUCTION_COMPARISON.json');prep=load(R/'PREPARATION.json')
package=load(R/'p14_package.after.json');package_rc=load(R/'p14_package.supervisor.after.json')['rc']
summary=dict(at=stamp,p7=dict(passed=p7['passed'],checks=len(p7['checks']),failed=[c for c in p7['checks'] if not c['ok']],windows=p7['windows'],positive_windows=p7['positive_windows'],timing=timing,peak_rss_bytes=p7['peak_rss_bytes'],allowed_open_records=len(allowed),unique_allowed_paths=len({r['path'] for r in allowed}),before_inventory=load(R/'P7_BEFORE_INVENTORY.json'),effective_inventory=load(R/'P7_EFFECTIVE_BINDING_INVENTORY.json'),production_tail_unchanged=prep['original_tail_sha256']==prep['new_tail_sha256'],numeric_suffix_unchanged=prep['numeric_assertion_suffix_byte_identical']),source_comparison=dict(files=len(comparison['files']),identical=sum(r['byte_identical'] for r in comparison['files']),different=[r['name'] for r in comparison['files'] if not r['byte_identical']],rerun=False),p14=dict(executed=False,static_check_executed=False,packaging_rc=package_rc,error=package['error'],failed_script_unchanged=package['unchanged'],uploader_exists=(C/'p14_upload.py').exists(),approval_template_exists=(C/'P14_APPROVAL_DRAFT.json').exists(),payload_files=[str(p.relative_to(C)) for p in (C/'p14_payload').rglob('*') if p.is_file()]))
save(R/'DELIVERY_SUMMARY_CL560.json',summary)
old={B/'REPORT_CL286_CL558_P2_RETRY_AND_REMAINING_CHECKS.md':BOUNDARY,B/'DESIGN_CL286_REVISION_09_FULL_SEQUENCE_CL540.md':'3a13062c782c6da1e5babc20d926d43ba6d87cf516e2aa3cedd60ddc13fc3a9c',B.parent/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md':'017709bb8eeb824d884bfc4244caca73f90ea9ab0dc7316155e5c5e18eeca416',B/'amendment04_revision09_cl540_prelaunch/p7_production_tail.py':'c9fd9276ab9d7bd729981a4950abcfbf80fb157e42431ca35d99ec0028bc2cee',B/'amendment04_revision09_cl540_prelaunch/p7_remote_case.py':'217e62ab155a7930b3c577419e7d4e50a1e62980d5404835326a02fff3a53d16',B.parent/'cl560_cl286_p7_retry_p14_scope/RULING_CL286_P7_RETRY_AND_P14_SCOPE.md':'ab6081b8794cefb296f15060612df4044ac0f5c88ad9b2d6abfaa2bd5fc67fcf'}
invariance=[dict(path=str(p),expected_sha256=expected,actual_sha256=sha(p),unchanged=sha(p)==expected) for p,expected in old.items()]
for entry in comparison['files']:
    p=Path(entry['revision09_path']);expected=entry['revision09_sha256'];invariance.append(dict(path=str(p),expected_sha256=expected,actual_sha256=sha(p),unchanged=sha(p)==expected))
save(R/'DELIVERY_IMMUTABILITY.json',invariance)
drafts=set((C/'p14_draft').glob('*.py'))|{C/'p14_native_driver.py',C/'p14_lock_holder.py',C/'package_p14_draft.py'}
draft_index=table(drafts)
write(DESIGN,(C/'design_body.md').read_text(encoding='utf-8').replace('{{STAMP}}',stamp).replace('{{DRAFT_INDEX}}',draft_index))
calls=[];boundaries=[]
with LOG.open(encoding='utf-8') as f:
    for number,line in enumerate(f,1):
        row=json.loads(line);p=row.get('payload',{})
        assistant=(p.get('type')=='message' and p.get('role')=='assistant') or p.get('type')=='agent_message'
        msg=p.get('message') or ''.join(c.get('text','') for c in p.get('content',[]) if isinstance(c,dict))
        if assistant and BOUNDARY in msg and msg.strip().startswith('\u5df2\u4fdd\u5b58\uff1a'):boundaries.append((number,row.get('timestamp')))
        if p.get('type') in ('function_call','custom_tool_call'):calls.append(dict(line=number,timestamp=row.get('timestamp'),payload=p))
assert boundaries,'previous delivery boundary missing; no partial scan can be called complete'
start,started=boundaries[-1];calls=[r for r in calls if r['line']>start]
pattern=re.compile(r'\b(?:rm|rmdir|mv|kill|taskkill|Stop-Process|Remove-Item|Move-Item|Set-Content|Out-File)\b|unlink|os\.(?:rename|replace|_exit)|write_(?:text|bytes)|apply_patch|open\([^\n]{0,180}[\x22\x27][wax][bt]?|exec_command|\.py\b',re.I)
matches=[]
for row in calls:
    hits=sorted(set(m.group(0) for m in pattern.finditer(json.dumps(row['payload'],ensure_ascii=False))))
    if hits:matches.append(dict(**row,matched_tokens=hits))
scan=dict(source=str(LOG),boundary_report_sha256=BOUNDARY,boundary_line=start,boundary_timestamp=started,scan_at=stamp,last_included_line=calls[-1]['line'] if calls else start,total_calls=len(calls),matched_calls=len(matches),matches=matches)
save(R/'TOOL_SCAN_CL560.json',scan)
with (R/'ALL_TOOL_CALLS_CL560.jsonl').open('x',encoding='utf-8',newline='\n') as f:
    for row in calls:f.write(json.dumps(row,ensure_ascii=False)+'\n')
p7text='| Observation | Value |\n|---|---|\n'+''.join('| '+key+' | '+str(value)+' |\n' for key,value in [('checks passed',sum(c['ok'] for c in p7['checks'])),('identity seconds',timing['identity_seconds']),('summary seconds',timing['summary_tail_seconds']),('traced total seconds',timing['total_seconds']),('original whole tail timer seconds',p7['production_tail_seconds']),('preparation seconds',p7['preparation_seconds']),('whole process peak RSS bytes',p7['peak_rss_bytes']),('allowed open records',len(allowed)),('unique allowed paths',len({r['path'] for r in allowed}))])
source_table='| Production source | 08 SHA-256 | 09 r1 SHA-256 | Byte identical | Case execution scope |\n|---|---|---|---|---|\n'
change_table='| File | 08 lines | 09 r1 lines | Change | 09 new lines reached by old tests |\n|---|---|---|---|---|\n'
for entry in comparison['files']:
    cases=', '.join(name+': '+('executed/inferred' if data.get('executed') else 'not executed') for name,data in entry['cases'].items())
    source_table+='| '+entry['name']+' | `'+entry['revision08_sha256']+'` | `'+entry['revision09_sha256']+'` | '+str(entry['byte_identical'])+' | '+cases+' |\n'
    for change in entry['changes']:
        previous='insertion before '+str(change['old_start']) if change['old_end']<change['old_start'] else str(change['old_start'])+'-'+str(change['old_end'])
        change_table+='| '+entry['name']+' | '+previous+' | '+str(change['new_start'])+'-'+str(change['new_end'])+' | '+change['kind']+' | false |\n'
immutable='| Existing file | Current SHA-256 | Matches pinned prior SHA |\n|---|---|---|\n'+''.join('| '+link(Path(r['path']))+' | `'+r['actual_sha256']+'` | '+str(r['unchanged'])+' |\n' for r in invariance)
scantext='Own session log: '+str(LOG)+'. Previous final delivery boundary line '+str(start)+' ('+str(started)+'); through '+str(scan['last_included_line'])+', including this assembly invocation. Total calls '+str(len(calls))+'; lexical/script matches '+str(len(matches))+'. Every call is retained in ALL_TOOL_CALLS_CL560.jsonl; matching original arguments follow. No calls were sampled out.'
raw='\n\n'.join('Log line '+str(r['line'])+'\n\n```json\n'+json.dumps(r,ensure_ascii=False,indent=2)+'\n```' for r in matches)
paths=set(p for p in C.rglob('*') if p.is_file())|{DESIGN}
values=dict(STAMP=stamp,P7_FACTS=p7text,SOURCE_TABLE=source_table,CHANGE_TABLE=change_table,DESIGN_LINK=link(DESIGN),DESIGN_SHA=sha(DESIGN),PACKAGE_ERROR='```text\n'+(R/'p14_package.supervisor.stderr.txt').read_text(encoding='utf-8')+'\n```',IMMUTABILITY=immutable,SCAN_SUMMARY=scantext,INDEX=table(paths),SCAN_RAW=raw)
body=re.sub(r'\{\{([A-Z0-9_]+)\}\}',lambda m:values[m.group(1)],(C/'report_body.md').read_text(encoding='utf-8'))
write(REPORT,body)
after={p:sha(p) for p in assembly_before};save(R/'assembly.after.json',dict(at=datetime.datetime.now().isoformat(),scripts=after,unchanged=after==assembly_before,report_sha256=sha(REPORT),design_sha256=sha(DESIGN)))
allfiles=set(p for p in C.rglob('*') if p.is_file())|{DESIGN,REPORT}
write(SUMS,''.join(sha(p)+'  '+p.as_posix()+'\n' for p in sorted(allfiles)))
delivery=dict(report=dict(path=str(REPORT),sha256=sha(REPORT)),design=dict(path=str(DESIGN),sha256=sha(DESIGN)),manifest=dict(path=str(SUMS),sha256=sha(SUMS),files=len(allfiles)),scan=dict(total=len(calls),matched=len(matches),boundary_line=start,last_line=scan['last_included_line']),status='P7 passed once; source comparison complete; P14 drafting stopped after first local packaging assertion failure, not started',immutability_all_match=all(r['unchanged'] for r in invariance))
save(R/'DELIVERY_CL560.json',delivery);print(json.dumps(delivery,ensure_ascii=True,indent=2))
