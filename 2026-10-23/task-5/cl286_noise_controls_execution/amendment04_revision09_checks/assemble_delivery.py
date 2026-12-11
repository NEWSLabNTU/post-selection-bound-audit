"""Assemble retained evidence after the P4 stop; no new tests or remote actions."""
from pathlib import Path
import datetime,hashlib,json,re,time
C=Path(__file__).resolve().parent;R=C/'records';B=C.parent
REPORT=B/'REPORT_CL286_AMENDMENT_04_REVISION_09_PRE_REVIEW.md'
MANIFEST=B/'SHA256SUMS_CL286_AMENDMENT_04_REVISION_09_PRE_REVIEW.txt'
ACCEPT=C/'ACCEPTANCE.json'
LOG=Path(r'C:\Users\12254\.codex\sessions\2026\11\19\rollout-2026-11-19T18-51-17-01a1f36e-a5a2-7350-bebc-94cd46eba177.jsonl')
BOUNDARY='4acc87c455cdadf1f5c593902e59aae58d6313b2fcc501568e3c34a873c82cb2'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def dump(path,value):
    with path.open('x',encoding='utf-8',newline='\n') as f:json.dump(value,f,ensure_ascii=False,indent=2);f.write('\n')
def read(name):return json.loads((R/name).read_bytes())
def link(p):return '['+p.name+']('+p.as_posix()+')'
stamp=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat()
tracked=[Path(__file__),C/'REPORT_BODY.txt']
before={str(p):sha(p) for p in tracked}
dump(R/'assembly.before.json',dict(at=stamp,scripts=before))
# The boundary is a delivered assistant message, not a mention inside a tool or summary.
events=[];boundaries=[]
with LOG.open('r',encoding='utf-8') as f:
    for number,line in enumerate(f,1):
        row=json.loads(line);p=row.get('payload',{})
        assistant=(p.get('type')=='message' and p.get('role')=='assistant') or p.get('type')=='agent_message'
        if assistant and BOUNDARY in json.dumps(p,ensure_ascii=False):boundaries.append((number,row.get('timestamp')))
        if p.get('type') in ('function_call','custom_tool_call'):
            events.append(dict(line=number,timestamp=row.get('timestamp'),payload=p))
if not boundaries:raise RuntimeError('previous delivered report boundary not found; no fallback scope')
start,started=boundaries[-1];calls=[r for r in events if r['line']>start]
pattern=re.compile(r'\b(?:rm|rmdir|mv|kill|taskkill|Remove-Item|Move-Item|Set-Content|Out-File)\b|unlink|os\.(?:rename|replace|_exit)|write_(?:text|bytes)|apply_patch|open\([^\n]{0,180}[\x22\x27][wax][bt]?|exec_command|\.py\b',re.I)
matches=[]
for row in calls:
    raw=json.dumps(row['payload'],ensure_ascii=False)
    hits=sorted(set(m.group(0) for m in pattern.finditer(raw)))
    if hits:matches.append(dict(**row,matched_tokens=hits))
scan=dict(source=str(LOG),source_bytes_at_scan=LOG.stat().st_size,boundary_line=start,boundary_timestamp=started,boundary_report_sha256=BOUNDARY,
          scan_at=stamp,last_included_line=calls[-1]['line'] if calls else start,tool_calls=len(calls),matched_tool_calls=len(matches),matches=matches,
          coverage='All recorded tool calls after the last delivered assistant report containing the pinned SHA, through the assembly invocation. Broad lexical candidates plus Python-script calls; raw arguments retained. Assembly and its final artifact writes are explicitly recorded here.')
dump(R/'DELIVERY_TOOL_SCAN.json',scan)
with (R/'ALL_TOOL_CALLS_SINCE_PREVIOUS_DELIVERY.jsonl').open('x',encoding='utf-8') as f:
    for row in calls:f.write(json.dumps(row,ensure_ascii=False)+'\n')
scope=read('scope.result.json');compare=read('compare_resume.result.json');p4=read('prelaunch_p4.FIRST_RESULT.json')
matrix=[]
for ver,fixture in [('rev07','old'),('rev07','distinct'),('rev08','old'),('rev08','distinct'),('rev09','old'),('rev09','distinct')]:
    name='matrix_'+ver+'_'+fixture
    matrix.append(dict(case=ver+'/'+fixture,passed=read(name+'.PASSED.json'),first_result_path=str(R/(name+'.FIRST_RESULT.json')),first_result_sha256=sha(R/(name+'.FIRST_RESULT.json'))))
faults={}
for fault in ('disk_full','memory','rename','capacity','reduced_fail','hard_exit_raw','hard_exit_reduced'):
    faults[fault]=dict(passed=read('fault_'+fault+'.PASSED.json'),first=read('fault_'+fault+'.FIRST_RESULT.json'))
tests=[
 dict(id=1,name='raw slices exact equality',status='passed',scope='2 rev09 cases x 144 positive-window/share slices, == without tolerance; metadata, uncompressed ZIP, float64/int64 and receipt digest/size'),
 dict(id=2,name='reduction exact equality',status='passed',scope='2 rev09 cases x 840 fields (3 roles x 8 shares x 7 windows x 5 fields); P32 None in this L<=1 fixture'),
 dict(id=3,name='registered path byte preservation',status='passed',scope='15 reduced payloads byte equal; complete final JSON canonical bytes equal after the predeclared metadata exemption list only',evidence=compare),
 dict(id=4,name='four nonfatal optional writer failures',status='passed',scope='ENOSPC, concatenate MemoryError, rename OSError, insufficient free: A1 completed/not_written, no raw residual files before A2, reduced result intact, A2 completed'),
 dict(id=5,name='reduced persistence failure',status='passed',scope='A1 stopped; raw writer call file absent and raw_gains field absent'),
 dict(id=6,name='receipt product text',status='passed',scope='Written/not_written A receipts and all non-product A lines; same-receipt B1/C1 text exact equal to rev08, repeated across 4 failure cases'),
 dict(id=7,name='hard termination actual behavior',status='recorded_as_expected',scope='raw and reduced child _exit(73), actual receipt absent, parent interrupted receipt; one retained temporary path each'),
 dict(id=8,name='function and file scope',status='passed',scope='18 file records, 97 named function records; controller only line 208 changed; unchanged member bytes checked',evidence=scope),
 dict(id=9,name='revision08 matrix assertions',status='passed',scope='6 cases, five positive cases each original 89 assertions; rev07/distinct expected B2 import stop; 15-role/6-cross and stable spawn path in rev08 and rev09',matrix=matrix)
]
statuses={'P1':'completed_limited_to_three_pinned_historical_reports','P2':'not_run_due_to_P4_stop','P3':'not_run_due_to_P4_stop','P4':'failed_first_of_six_transactions','P5':'not_run_due_to_P4_stop','P6':'not_completed','P7':'not_run','P8':'source_search_completed_no_version_retention_found','P9':'not_run','P10':'withdrawn_by_revision09','P11':'corrected_new_document_not_executed','P12':'not_run','P13':'current_load_recorded_historical_latencies_not_extracted','P14':'design_not_completed_no_full_scale_run'}
acceptance=dict(schema=1,at=stamp,overall_status='STOPPED_PENDING_REVIEW',revision09_tests=tests,faults=faults,continuation=compare,
                prelaunch=dict(statuses=statuses,P4=p4),unchanged_expectations='No existing numeric, access-budget, once-per-role, capacity, training or matrix expected values changed.',
                expected_changes=[dict(assertion='function_scope_baseline',old='revision08 relative to revision07 truth cross_transaction/run_truth_stage changes',new='revision09 relative to pinned revision08: Roles.search; new persist_raw_gains; run_role; receipt_text',authority='R1-R3'),dict(assertion='report_metadata_comparison',old='raw_gains field absent in rev08',new='R2 raw_gains metadata exempted only for cross-version scientific report byte comparison; tested separately in receipt/content checks',authority='R2, section 3 test 3; predeclared TEST_PLAN.json')],
                test_plan_path=str(C/'TEST_PLAN.json'),test_plan_sha256=sha(C/'TEST_PLAN.json'),no_formal_truth_or_log_access=True,no_full_scale_rehearsal=True,no_release_or_freeze=True)
dump(ACCEPT,acceptance)
# All fields here are read from saved first results, never recomputed scores or truths.
state=p4['states'][0]
p4table='| Field | Before | After |\n|---|---|---|\n'
for key in ('cwd','environment_sha256','module_keys_sha256','sys_path_sha256','numpy_random_sha256','warnings_filter_count','root_logging_handler_count'):
    p4table+='| '+key+' | `'+str(state['before'][key])+'` | `'+str(state['after'][key])+'` |\n'
testtable='| Test | Status | Scope |\n|---|---|---|\n'+''.join('| '+str(t['id'])+' '+t['name']+' | '+t['status']+' | '+t['scope']+' |\n' for t in tests)
filetable='| File | rev08 SHA-256 | rev09 SHA-256 | Same bytes |\n|---|---|---|---|\n'+''.join('| '+row['path']+' | `'+row['old']+'` | `'+row['new']+'` | '+str(row['unchanged'])+' |\n' for row in scope['files'])
functiontable='| File / Function | rev08 SHA-256 | rev09 SHA-256 | Allowed change | Same bytes |\n|---|---|---|---|---|\n'+''.join('| '+row['file']+' / '+row['function']+' | `'+str(row['old'])+'` | `'+str(row['new'])+'` | '+str(row['allowed'])+' | '+str(row['unchanged'])+' |\n' for row in scope['functions'])
rawscan='\n\n'.join('Tool call at log line '+str(row['line'])+' / '+str(row['timestamp'])+'\n\n```json\n'+json.dumps(row,ensure_ascii=False,indent=2)+'\n```' for row in matches)
scantext='Source: `'+str(LOG)+'`. Previous-delivery boundary line '+str(start)+' ('+str(started)+'), report SHA '+BOUNDARY+'. Included through line '+str(scan['last_included_line'])+'. Total tool calls '+str(len(calls))+'; lexical/script-call candidates '+str(len(matches))+'. Scanner and assembler: `'+str(Path(__file__))+'`, SHA-256 '+before[str(Path(__file__))]+'. Full arguments and scope: `'+str(R/'DELIVERY_TOOL_SCAN.json')+'` and `'+str(R/'ALL_TOOL_CALLS_SINCE_PREVIOUS_DELIVERY.jsonl')+'`. No claim that this scan includes later user-facing final text; the assembly write itself is covered by the executing tool call and this manifest.'
indexpaths=sorted(p for p in C.rglob('*') if p.is_file() and p.name!='REPORT_BODY.txt')
index='| File | SHA-256 |\n|---|---|\n'+''.join('| '+link(p)+' | `'+sha(p)+'` |\n' for p in indexpaths)
body=(C/'REPORT_BODY.txt').read_text(encoding='utf-8')
values=dict(STAMP=stamp,P4_ADDED='\n'.join('- `'+k+'`' for k in state['module_keys_added']),P4_TABLE=p4table,REV09_TESTS=testtable,SERVER_RAW=(R/'environment_raw.stdout.txt').read_text(encoding='utf-8').rstrip(),ARTIFACT_INDEX=index,FILE_TABLE=filetable,FUNCTION_TABLE=functiontable,DIFF=(R/'candidate.diff').read_text(encoding='utf-8').rstrip(),SCAN_SUMMARY=scantext,SCAN_RAW=rawscan)
for key,value in values.items():body=body.replace('{'+key+'}',value)
with REPORT.open('x',encoding='utf-8',newline='\n') as f:f.write(body)
after={str(p):sha(p) for p in tracked}
dump(R/'assembly.after.json',dict(at=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),scripts=after,unchanged=before==after,report_sha256=sha(REPORT),acceptance_sha256=sha(ACCEPT)))
paths=set(p for p in C.rglob('*') if p.is_file())|set(p for p in (B/'amendment04_revision09_candidate').rglob('*') if p.is_file())|{REPORT,B/'RELEASE_PROCEDURE_AMENDMENT_04_REVISION_08_P11_CORRECTED.md'}
with MANIFEST.open('x',encoding='utf-8',newline='\n') as f:
    for p in sorted(paths):f.write(sha(p)+'  '+p.as_posix()+'\n')
delivery={str(p):sha(p) for p in (REPORT,MANIFEST,ACCEPT,B/'RELEASE_PROCEDURE_AMENDMENT_04_REVISION_08_P11_CORRECTED.md')}
dump(R/'DELIVERY.json',delivery)
print(json.dumps(delivery,indent=2))
