"""Assemble completed validation and CL510-authorized tool scan; no workload action."""
from ops import *
from datetime import datetime,timezone,timedelta
import re
run=json.loads((R/'COMPLETED_COLLECTION.json').read_bytes())['runs'][0]
rec=json.loads((R/'LOCAL_COMPLETION_RECONCILIATION.json').read_bytes())
pro=json.loads((R/'PROTECTION_AFTER_CL510.json').read_bytes())
audit=json.loads((R/'FULL_SYSCALL_AUDIT.json').read_bytes())
audit_ok=json.loads((R/'AUDIT_PASSED.json').read_bytes())
assert run['passed'] and run['terminal']['rc']==0 and all(v['status']=='\u901a\u8fc7' for v in run['steps'].values())
assert rec['remote_receipts']==rec['remote_acks']==rec['local_successful_ack_calls']==rec['local_durable_confirmations']==1
for key in ('outside_regular_paths','unresolved','development_h5_opens','external_hdf5_opens','live_trace_files'):assert audit_ok[key]==0
tz=timezone(timedelta(hours=8))
def stamp(value):return datetime.fromtimestamp(value,tz).isoformat()
def table(headers,rows):return '\n'.join(['| '+' | '.join(headers)+' |','| '+' | '.join('---' for _ in headers)+' |']+['| '+' | '.join(str(v).replace('|','\\|').replace('\n',' ') for v in row)+' |' for row in rows])
def indented(value):return '\n'.join('    '+line for line in value.splitlines())
cut=json.loads((P/'CUT_ATTACH_EVENT.json').read_bytes())
job=json.loads((P/'controller_jobs/rev07_attach02_cl511/process.json').read_bytes())
exit_record=json.loads((P/'controller_jobs/rev07_attach02_cl511/exit.json').read_bytes())
assert exit_record['rc']==0
sessions=rec['sessions'];final_session=next(s for s in sessions if s['ack_confirmed'])
operations=[]
for folder in sorted((Path(final_session['path'])/'connections').iterdir()):
    label=folder.name.split('_',1)[1];ep=folder/(label+'.exit.json')
    if ep.exists():operations.append(dict(label=label,exit=json.loads(ep.read_bytes())))
assert not any(op['label']=='launch' for op in operations)
save(R/'FINAL_ATTACH_OPERATIONS.json',dict(session=final_session['path'],operations=operations,job=job,exit=exit_record))
blocks={}
blocks['RUN_SUMMARY']=table(['Field','Verified value'],[
 ('run_id',run['run_id']),('started',run['started']),('ended',run['ended']),
 ('terminal',str(run['terminal'])),('launch generations',len(run['launch_history'])),
 ('PREFLIGHT.json SHA-256',run['report_json_sha256']),('PREFLIGHT_REPORT SHA-256',run['report_sha256']),
 ('truth sentinel / development opens / development gets',str([run[k] for k in ('truth_sentinel_calls','development_h5_opens','development_gets')]))])
blocks['STEPS']=table(['Step','Status','Seconds','Evidence SHA-256'],[(k,v['status'],'not separately timed' if v['seconds'] is None else format(v['seconds'],'.6f'),v['sha256']) for k,v in run['steps'].items()])
blocks['TIMELINE']=table(['Event','Time / evidence'],[
 ('first confirmed a',cut['first_confirmed_a']),('desktop cut',cut['cut_completed_at']),
 ('first attach',cut['attach_started']),('first reconcile / poll',cut['reconcile_at']+' / '+cut['poll_at']),
 ('last recorded original-controller poll','2026-11-21T23:13:44+08:00'),
 ('receipt created',run['receipt_envelope']['created_at']),
 ('CL511 attach started',datetime.fromisoformat(job['started_utc']).astimezone(tz).isoformat()),
 ('ack confirmed',rec['ack_confirmed_at']),('receipt deadline',stamp(rec['receipt_deadline'])),
 ('remote completed',run['terminal']['ended']),('controller exit',datetime.fromisoformat(exit_record['ended_utc']).astimezone(tz).isoformat())])
blocks['RECEIPT_LEDGER']=table(['Item','Count / digest'],[
 ('remote receipt',str(rec['remote_receipts'])+' / '+run['receipts'][0]['sha256']),
 ('remote ack',str(rec['remote_acks'])+' / '+run['acknowledgements'][0]['sha256']),
 ('local successful ACK RPC',rec['local_successful_ack_calls']),('local durable confirmation',rec['local_durable_confirmations']),
 ('transport ACK retries',rec['local_transport_retry_attempts']),('synthetic log SHA',rec['synthetic_log_sha256']),('synthetic pending files',len(rec['synthetic_pending_files']))])
blocks['H_METRICS']=table(['Role','Status','Seconds','Peak RSS bytes','Written bytes'],[(role,v['status'],format(v['seconds'],'.6f'),v['peak_rss_bytes'],v['written_bytes']) for role,v in run['h_role_statuses'].items()])+'\n\n'+indented(json.dumps(run['h_metrics'],ensure_ascii=False,indent=2))
start=json.loads((R/'PROTECTION_CL511_RESUME_START.json').read_bytes())
blocks['PROTECTION']=table(['Check','Start','After'],[
 ('time',stamp(start['at']),stamp(pro['at'])),('formal bytes',start['bytes'],pro['formal_bytes']),
 ('formal whole SHA',start['whole_sha256'],pro['formal_whole_sha']),
 ('fixed 94234-byte prefix SHA',start['prefix_sha256'],pro['checks']['old_prefix_sha']),
 ('suffix contains CL286',start['suffix_contains_cl286'],pro['checks']['suffix_contains_cl286']),
 ('resume-start full prefix SHA',start['whole_sha256'],pro['checks']['resume_start_prefix_sha']),
 ('real pending entries',0,len(pro['real_pending_names']))])
blocks['AUDIT']=indented(json.dumps(dict(summary=audit_ok,syscall_counts=audit['syscall_counts'],device_interface_opens=audit['device_interface_opens'],own_thread_name_interface_count=len(audit['own_thread_name_interfaces']),scope=audit['scope']),ensure_ascii=False,indent=2))
code_rows=[]
for name in ('cl286_controller.py','cl286_preflight.py','cl286_truth.py','cl286_runtime.py','config.json'):
    code_rows.append((name,sha(P/(name+'.before')),sha(T/'amendment04'/name)))
blocks['CODE_SCOPE']=table(['File','Last reviewed SHA','Final SHA'],code_rows)+'\n\n'+indented(json.dumps(dict(function_count=pro['function_count'],changed_functions=pro['changed_functions'],run_role_reviewed_sha=pro['run_role_reviewed_sha256'],run_role_restored_sha=pro['run_role_restored_sha256'],production_path_max=pro['path_bound']['max_characters'],path_proof_sha=pro['path_bound_prior_sha']),indent=2))
engineering=[]
for name in ('CHANGELOG_REV07.md','OLD_SUPERSEDED.json','IMPORT_SPAWN_PROBE.json','MODULE_IDENTITY_CHANGE.json','ADAPTER_BE7_INHERITANCE.json','LOCAL_FINAL_PREPARATION.json','CUT_ATTACH_EVENT.json','CUT_ATTACH_EVIDENCE_SHA256.json','RUN_ROLE_NUMERIC_SCOPE_PRIOR.json','ALL_FUNCTION_DIGESTS.json'):
    engineering.append((str(P/name),sha(P/name)))
for name in ('cl472_dispatches_2205/PROMPT_CL286_AMENDMENT_04_REVISION_07.md','cl507_cl286_rev07_resume/PROMPT_CL286_REV07_RESUME.md','cl510_cl286_formal_log_ruling/RULING_CL286_FORMAL_LOG_AND_RESUME.md','cl511_cl286_local_inventory_ruling/RULING_CL286_LOCAL_PROCESS_INVENTORY.md'):
    engineering.append((str(T.parent/name),sha(T.parent/name)))
blocks['ENGINEERING_IDENTITIES']=table(['Record / authority','SHA-256'],engineering)
records=[]
for p in sorted(R.glob('*.after.json')):
    value=json.loads(p.read_bytes());bp=p.with_name(p.name.replace('.after.json','.before.json'))
    records.append((p.name,value['rc'],value['unchanged'],sha(bp),sha(p)))
blocks['CHECK_RECORDS']=table(['Run record','rc','script bytes unchanged','before record SHA','after record SHA'],records)+'\n\n'+table(['Evidence','SHA-256'],[(n,sha(R/n)) for n in ('PRECHECK_PASSED.json','INVENTORY_CL511.json','COMPLETED_COLLECTION.json','LOCAL_COMPLETION_RECONCILIATION.json','FULL_SYSCALL_AUDIT.json','FINAL_FUNCTION_DIGESTS.json','PROTECTION_AFTER_CL510.json','REAL_MODE_SOURCE_RANGES.json','FINAL_ATTACH_OPERATIONS.json')])+'\n\nFinal report assembler: '+str(Path(__file__))+'; SHA-256 '+sha(__file__)+'. Its enclosing runner records final_delivery.before.json / final_delivery.after.json after report creation; no candidate execution follows.'
blocks['CODE_DIFF']=indented((R/'FINAL_CANDIDATE.diff').read_text(encoding='utf-8'))
session=Path(r'C:\Users\12254\.codex\sessions\2026\11\19\rollout-2026-11-19T18-51-17-01a1f36e-a5a2-7350-bebc-94cd46eba177.jsonl')
raw=session.read_bytes();size=raw.rfind(b'\n')+1;raw=raw[:size]
entries=[json.loads(line) for line in raw.splitlines()]
marker='18cdc491b548ec655154bb78adbacf20df7ae63d339db6662f5b908118cfe957'
fallback=datetime.fromisoformat('2026-11-22T20:30:00+08:00').timestamp()
def epoch(e):return datetime.fromisoformat(e['timestamp'].replace('Z','+00:00')).timestamp()
found=[]
for index,e in enumerate(entries):
    p=e.get('payload',{})
    message=(e.get('type')=='response_item' and p.get('type')=='message') or (e.get('type')=='event_msg' and p.get('type') in ('agent_message','user_message'))
    if message and marker in json.dumps(p) and epoch(e)>=fallback:found.append(index)
start_index=found[0] if found else next(i for i,e in enumerate(entries) if epoch(e)>=fallback)
basis='first message containing the CL510-authorized digest' if found else 'authorized 2026-11-22T20:30:00+08:00 fallback'
calls=[];shells={}
for e in entries[start_index:]:
    p=e.get('payload',{})
    if e.get('type')=='response_item' and p.get('type') in ('custom_tool_call','function_call'):
        calls.append(dict(ordinal=e.get('ordinal'),timestamp=e['timestamp'],name=p.get('name'),call_id=p.get('call_id'),input=p.get('input',p.get('arguments'))))
    item=p.get('item',{})
    if e.get('type')=='event_msg' and item.get('type')=='CommandExecution':
        shells[item['id']]=dict(id=item['id'],command=item.get('command'),status=item.get('status'))
patterns={'rm/remove':r'(?i)(?<![\w])(?:rm|rmdir|Remove-Item)(?![\w])','mv/move':r'(?i)(?<![\w])(?:mv|Move-Item)(?![\w])','kill':r'(?i)(?<![\w])(?:kill|pkill|killall|Stop-Process|taskkill)(?![\w])','overwrite candidate':r'(?i)\b(?:Set-Content|Out-File|Copy-Item)\b|\.write_(?:text|bytes)\s*\(|\.open\s*\([\x27\x22](?:w|wb)[\x27\x22]|\*\*\* (?:Update|Delete) File:','new check/script write':r'\*\*\* Add File:.*\.(?:py|ps1)'}
matches=[]
for call in calls:
    hit=[name for name,pattern in patterns.items() if re.search(pattern,str(call['input']))]
    if hit:matches.append(dict(categories=hit,raw_call=call))
scan=dict(source=str(session),basis=basis,start_ordinal=entries[start_index].get('ordinal'),start_time=entries[start_index]['timestamp'],end_ordinal=entries[-1].get('ordinal'),end_time=entries[-1]['timestamp'],prefix_bytes=size,prefix_sha256=hashlib.sha256(raw).hexdigest(),tool_call_count=len(calls),matched_calls=len(matches),command_execution_count=len(shells),patterns=patterns,matches=matches,command_executions=list(shells.values()),scope='All tool inputs since the CL510-authorized prior delivery, including nested tools in exec; raw outputs and reasoning excluded. Exact lexical hits include scanner definitions and unexecuted code. This final delivery invocation is included. Only new report/records are written after the captured prefix, with no later tools planned.')
save(R/'FINAL_TOOL_CALL_SCAN_CL511.json',scan)
with (R/'FINAL_TOOL_CALLS_RAW_CL511.jsonl').open('x',encoding='utf-8') as stream:
    for call in calls:stream.write(json.dumps(call,ensure_ascii=True)+'\n')
blocks['TOOL_SCAN']=indented(json.dumps({k:v for k,v in scan.items() if k not in ('matches','command_executions')},ensure_ascii=False,indent=2))+'\n\n'+indented(json.dumps(matches,ensure_ascii=False,indent=2))+'\n\nCommandExecution argv records:\n\n'+indented(json.dumps(list(shells.values()),ensure_ascii=False,indent=2))
template=(C/'FINAL_REPORT_TEMPLATE.md').read_text(encoding='utf-8')
for key,value in blocks.items():template=template.replace('{{'+key+'}}',value)
assert not re.search(r'\{\{[A-Z_]+\}\}',template)
report=T/'REPORT_CL286_AMENDMENT_04_REVISION_07_FINAL_20261122.md'
with report.open('x',encoding='utf-8',newline='\n') as f:f.write(template)
save(R/'FINAL_DELIVERY_MANIFEST.json',dict(report=str(report),sha256=sha(report),records={p.name:sha(p) for p in sorted(R.iterdir()) if p.is_file() and not p.name.startswith('final_delivery.')},completed_final_runs=1,required_final_runs=1,no_freeze_or_deployment=True))
print(json.dumps(dict(report=str(report),sha256=sha(report),completed_final_runs=1,required_final_runs=1,scanned_tool_calls=len(calls),scan_matches=len(matches),all_required_checks_passed=True)))
