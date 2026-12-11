"""CL512 local-only assembler; checks all content in memory before new output."""
from ops import *
from datetime import datetime,timezone,timedelta
import re,difflib
from collections import Counter
from prepare_report_v2 import TEMPLATE_EDITS,apply_template_edits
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
computed_attach=dict(session=final_session['path'],operations=operations,job=job,exit=exit_record)
saved_attach=json.loads((R/'FINAL_ATTACH_OPERATIONS.json').read_bytes())
assert computed_attach==saved_attach, 'CL512: saved attach operations differ'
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
for name in ('cl472_dispatches_2205/PROMPT_CL286_AMENDMENT_04_REVISION_07.md','cl507_cl286_rev07_resume/PROMPT_CL286_REV07_RESUME.md','cl510_cl286_formal_log_ruling/RULING_CL286_FORMAL_LOG_AND_RESUME.md','cl511_cl286_local_inventory_ruling/RULING_CL286_LOCAL_PROCESS_INVENTORY.md','cl512_cl286_report_assembly_ruling/RULING_CL286_REPORT_ASSEMBLY.md'):
    engineering.append((str(T.parent/name),sha(T.parent/name)))
blocks['ENGINEERING_IDENTITIES']=table(['Record / authority','SHA-256'],engineering)
records=[]
for p in sorted(R.glob('*.after.json')):
    value=json.loads(p.read_bytes());bp=p.with_name(p.name.replace('.after.json','.before.json'))
    unchanged=value['script_unchanged'] if p.name=='CL512_PREPARATION.after.json' else value['unchanged']
    records.append((p.name,value['rc'],unchanged,sha(bp),sha(p)))
blocks['CHECK_RECORDS']=table(['Run record','rc','script bytes unchanged','before record SHA','after record SHA'],records)+'\n\n'+table(['Evidence','SHA-256'],[(n,sha(R/n)) for n in ('PRECHECK_PASSED.json','INVENTORY_CL511.json','COMPLETED_COLLECTION.json','LOCAL_COMPLETION_RECONCILIATION.json','FULL_SYSCALL_AUDIT.json','FINAL_FUNCTION_DIGESTS.json','PROTECTION_AFTER_CL510.json','REAL_MODE_SOURCE_RANGES.json','FINAL_ATTACH_OPERATIONS.json')])+'\n\nFinal report assembler: '+str(Path(__file__))+'; SHA-256 '+sha(__file__)+'. Its enclosing runner records final_delivery_v2.before.json before execution and final_delivery_v2.after.json after report creation; no candidate execution follows.'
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
patterns['CL512 report-script creation or invocation']=r'prepare_report_v2\.py|run_final_delivery_v2\.py|finalize_report_v2\.py'
matches=[]
for call in calls:
    hit=[name for name,pattern in patterns.items() if re.search(pattern,str(call['input']))]
    if hit:matches.append(dict(categories=hit,raw_call=call))
scan=dict(source=str(session),basis=basis,start_ordinal=entries[start_index].get('ordinal'),start_time=entries[start_index]['timestamp'],end_ordinal=entries[-1].get('ordinal'),end_time=entries[-1]['timestamp'],prefix_bytes=size,prefix_sha256=hashlib.sha256(raw).hexdigest(),tool_call_count=len(calls),matched_calls=len(matches),command_execution_count=len(shells),patterns=patterns,matches=matches,command_executions=list(shells.values()),scope='All tool inputs since the CL510-authorized prior delivery, including nested tools in exec; raw outputs and reasoning excluded. Exact lexical hits include scanner definitions and unexecuted code. CL512 scan ends at the captured complete-line prefix during this assembly invocation. Exact end time and byte length are reported. The local launcher only finishes the runner and prints delivery record hashes afterward; no server connection or later tools are planned.')
blocks['TOOL_SCAN']=indented(json.dumps({k:v for k,v in scan.items() if k not in ('matches','command_executions')},ensure_ascii=False,indent=2))+'\n\n'+indented(json.dumps(matches,ensure_ascii=False,indent=2))+'\n\nCommandExecution argv records:\n\n'+indented(json.dumps(list(shells.values()),ensure_ascii=False,indent=2))
template_v1_bytes=(C/'FINAL_REPORT_TEMPLATE.md').read_bytes()
template_v2_bytes=(C/'FINAL_REPORT_TEMPLATE_v2.md').read_bytes()
template_v1=template_v1_bytes.decode('utf-8')
template=template_v2_bytes.decode('utf-8')
expected_template=apply_template_edits(template_v1)
assert template_v2_bytes==expected_template.encode('utf-8'), 'CL512: template differs outside four approved edits'
template_diff=''.join(difflib.unified_diff(template_v1.splitlines(keepends=True),template.splitlines(keepends=True),fromfile='FINAL_REPORT_TEMPLATE.md',tofile='FINAL_REPORT_TEMPLATE_v2.md'))
template_diff_bytes=template_diff.encode('utf-8')
diff_path=R/'FINAL_REPORT_TEMPLATE_v1_v2.diff'
extra_paths=[
    R/'FINAL_TOOL_CALL_SCAN_CL511.json',R/'FINAL_TOOL_CALLS_RAW_CL511.jsonl',
    R/'final_delivery.before.json',R/'final_delivery.after.json',
    R/'final_delivery.stdout.txt',R/'final_delivery.stderr.txt',
    C/'finalize_report.py',C/'FINAL_REPORT_TEMPLATE.md',
    C/'finalize_report_v2.py',C/'FINAL_REPORT_TEMPLATE_v2.md',
    C/'prepare_report_v2.py',C/'run_final_delivery_v2.py',
    R/'CL512_PREPARATION.before.json',R/'CL512_PREPARATION.after.json',
    R/'final_delivery_v2.before.json',
    T/'REPORT_CL286_AMENDMENT_04_REVISION_07.md',
    T/'REPORT_CL286_AMENDMENT_04_REVISION_07_CL510_STOP.md',
    T/'REPORT_CL286_AMENDMENT_04_REVISION_07_CL511_FINALIZATION_STOP.md'
]
extra_rows=[(str(path),sha(path)) for path in extra_paths]
extra_rows.append((str(diff_path),hashlib.sha256(template_diff_bytes).hexdigest()))
blocks['CHECK_RECORDS']+='\n\nCL512 preserved evidence and template change:\n\n'+table(['Evidence','SHA-256'],extra_rows)
blocks['CHECK_RECORDS']+='\n\nBefore its first execution, finalize_report_v2.py was adjusted to read the preparation record schema: its table uses script_unchanged for CL512_PREPARATION.after.json and unchanged for existing runner records. The preparation record separately preserves protected_unchanged and the initial generated source digest; final_delivery_v2.before.json records the finalized source digest. No prior checker or output was edited, and no failed v2 run preceded this adjustment.'
placeholder_pattern=re.compile(r'\{\{([A-Z_]+)\}\}')
counts=Counter(placeholder_pattern.findall(template))
assert set(counts)==set(blocks), dict(template_names=sorted(counts),block_names=sorted(blocks))
assert all(count==1 for count in counts.values()), dict(counts)
report_text=placeholder_pattern.sub(lambda match: blocks[match.group(1)],template)
block_presence={key: value in report_text for key,value in blocks.items()}
assert all(block_presence.values()), block_presence
# Do not scan interpolated evidence for placeholder spellings.
# They must remain literal in raw tool-call evidence.
prior_manifest=json.loads((R/'FINALIZATION_STOP_MANIFEST.json').read_bytes())
preserved={}
for name,expected in prior_manifest['evidence'].items():
    actual=sha(name)
    assert actual==expected, dict(path=name,expected=expected,actual=actual)
    preserved[name]=actual
assert sha(prior_manifest['report'])==prior_manifest['sha256']
preserved[prior_manifest['report']]=prior_manifest['sha256']
ruling=T.parent/'cl512_cl286_report_assembly_ruling/RULING_CL286_REPORT_ASSEMBLY.md'
assert sha(ruling)=='7c4bd0e20e54f9f9edfa46ebbf4a52e2e2938a1ea9836cb1a5a23c9931157c94'
proof=dict(template_names=sorted(counts),block_names=sorted(blocks),template_occurrences=dict(counts),block_text_preserved=block_presence,approved_template_edits=len(TEMPLATE_EDITS),template_v1_sha256=hashlib.sha256(template_v1_bytes).hexdigest(),template_v2_sha256=hashlib.sha256(template_v2_bytes).hexdigest(),template_diff_sha256=hashlib.sha256(template_diff_bytes).hexdigest(),attach_operations_equal=True,preserved_files=preserved,ruling_sha256=sha(ruling),old_run_unchanged=True,server_connections=0)
report=T/'REPORT_CL286_AMENDMENT_04_REVISION_07_FINAL_20261122.md'
manifest_path=R/'FINAL_DELIVERY_MANIFEST.json'
def json_bytes(value):
    return json.dumps(value,ensure_ascii=True,indent=2).encode('utf-8')
artifacts={
    R/'FINAL_TOOL_CALL_SCAN_CL512.json':json_bytes(scan),
    R/'FINAL_TOOL_CALLS_RAW_CL512.jsonl':''.join(json.dumps(call,ensure_ascii=True)+'\n' for call in calls).encode('utf-8'),
    diff_path:template_diff_bytes,
    R/'FINAL_ASSEMBLY_CL512_CHECKS.json':json_bytes(proof),
    report:report_text.encode('utf-8')
}
record_digests={p.name:sha(p) for p in sorted(R.iterdir()) if p.is_file() and p.name not in ('final_delivery_v2.stdout.txt','final_delivery_v2.stderr.txt')}
record_digests.update({p.name:hashlib.sha256(data).hexdigest() for p,data in artifacts.items() if p.parent==R})
manifest=dict(report=str(report),sha256=hashlib.sha256(artifacts[report]).hexdigest(),records=record_digests,assembler=str(Path(__file__)),assembler_sha256=sha(__file__),template=str(C/'FINAL_REPORT_TEMPLATE_v2.md'),template_sha256=proof['template_v2_sha256'],ruling=str(ruling),ruling_sha256=sha(ruling),completed_final_runs=1,required_final_runs=1,no_freeze_or_deployment=True,server_connections=0,run_record_before=str(R/'final_delivery_v2.before.json'),run_record_after=str(R/'final_delivery_v2.after.json'),run_record_after_note='The unchanged enclosing record_run.py writes its after record once this assembler exits. The local launcher prints both final record hashes after the runner returns.')
artifacts[manifest_path]=json_bytes(manifest)
# Every block, scan, report, diff, proof and manifest is prepared before any output.
for path in artifacts:
    assert not path.exists(), 'Output already exists: '+str(path)
print(json.dumps(dict(stage='all_prewrite_checks_passed',placeholder_names=len(counts),block_texts_preserved=len(block_presence),template_edits=len(TEMPLATE_EDITS),preserved_file_count=len(preserved),attach_operations_equal=True,output_files=len(artifacts))),flush=True)
for path,data in artifacts.items():
    with path.open('xb') as stream:
        stream.write(data)
print(json.dumps(dict(report=str(report),sha256=sha(report),manifest=str(manifest_path),manifest_sha256=sha(manifest_path),completed_final_runs=1,required_final_runs=1,scanned_tool_calls=len(calls),scan_matches=len(matches),all_required_checks_passed=True)))
