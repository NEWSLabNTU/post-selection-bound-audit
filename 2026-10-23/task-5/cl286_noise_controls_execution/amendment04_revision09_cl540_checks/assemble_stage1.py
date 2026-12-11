"""First CL540 delivery; only consume saved evidence, then preserve an immutable manifest."""
from pathlib import Path
import datetime,hashlib,json,re
C=Path(__file__).resolve().parent;R=C/'records';B=C.parent
REPORT=B/'REPORT_CL286_REVISION_09_CL540_STAGE1.md'
MANIFEST=B/'SHA256SUMS_CL286_REVISION_09_CL540_STAGE1.txt'
ACCEPT=C/'ACCEPTANCE_STAGE1.json'
LOG=Path(r'C:\Users\12254\.codex\sessions\2026\11\19\rollout-2026-11-19T18-51-17-01a1f36e-a5a2-7350-bebc-94cd46eba177.jsonl')
BOUNDARY='c6ad243f7a5bd9be408758419513ceb55a6b17fd4ed8631980ed0be948f11658'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(path,value):
    with path.open('x',encoding='utf-8',newline='\n') as f:json.dump(value,f,ensure_ascii=False,indent=2);f.write('\n')
def read(name):return json.loads((R/name).read_bytes())
stamp=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat()
before={str(p):sha(p) for p in (Path(__file__),C/'STAGE1_REPORT_BODY.txt')};save(R/'stage1_assembly.before.json',dict(at=stamp,scripts=before))
p4=read('p4_v2.FIRST_RESULT.json');scope=read('scope.result.json');receipt=read('test6.result.json');build=read('candidate_r1_fixed.after.json')
matrix=[]
for ver,fixture in [('rev07','old'),('rev07','distinct'),('rev08','old'),('rev08','distinct'),('rev09','old'),('rev09','distinct')]:
    name='matrix_'+ver+'_'+fixture
    matrix.append(dict(case=ver+'/'+fixture,passed=read(name+'.PASSED.json'),first_result=str(R/(name+'.FIRST_RESULT.json')),sha256=sha(R/(name+'.FIRST_RESULT.json'))))
# These are evidence-completeness checks for this report, not changed scientific expectations.
assert p4['error'] is None and len(p4['states'])==6
assert receipt['error'] is None and scope['error'] is None
assert all(row['passed']['expected_behavior_verified'] for row in matrix)
save(ACCEPT,dict(at=stamp,status='CL540_2_1_AND_2_2_COMPLETE',P4=p4,test6=receipt,test8=scope,test9=matrix,new_candidate=build,
                 changed_expectations=json.loads((C/'P4_V2_EXPECTATIONS.json').read_bytes()),test_plan=json.loads((C/'TEST_PLAN.json').read_bytes()),
                 pending='CL540 section2.3 in order: P14 design, P12/P9, P13, P2/P3/P5/P6/P7, revision09 release draft with version-recording step. No full-scale rehearsal launch authorized.'))
events=[];boundaries=[]
with LOG.open('r',encoding='utf-8') as f:
    for number,line in enumerate(f,1):
        row=json.loads(line);p=row.get('payload',{})
        assistant=(p.get('type')=='message' and p.get('role')=='assistant') or p.get('type')=='agent_message'
        if assistant and BOUNDARY in json.dumps(p,ensure_ascii=False):boundaries.append((number,row.get('timestamp')))
        if p.get('type') in ('function_call','custom_tool_call'):events.append(dict(line=number,timestamp=row.get('timestamp'),payload=p))
if not boundaries:raise RuntimeError('previous delivery boundary missing')
start,started=boundaries[-1];calls=[r for r in events if r['line']>start]
pattern=re.compile(r'\b(?:rm|rmdir|mv|kill|taskkill|Remove-Item|Move-Item|Set-Content|Out-File)\b|unlink|os\.(?:rename|replace|_exit)|write_(?:text|bytes)|apply_patch|open\([^\n]{0,180}[\x22\x27][wax][bt]?|exec_command|\.py\b',re.I)
matches=[]
for row in calls:
    hits=sorted(set(m.group(0) for m in pattern.finditer(json.dumps(row['payload'],ensure_ascii=False))))
    if hits:matches.append(dict(**row,matched_tokens=hits))
scan=dict(source=str(LOG),boundary_report_sha256=BOUNDARY,boundary_line=start,boundary_timestamp=started,scan_at=stamp,
          last_included_line=calls[-1]['line'] if calls else start,total_calls=len(calls),matched_calls=len(matches),matches=matches)
save(R/'STAGE1_TOOL_SCAN.json',scan)
with (R/'STAGE1_ALL_TOOL_CALLS.jsonl').open('x',encoding='utf-8') as f:
    for row in calls:f.write(json.dumps(row,ensure_ascii=False)+'\n')
table='| Transaction | Six states unchanged | Module delta matches | reference_predictors path |\n|---|---|---|---|\n'
for row in p4['states']:
    a=row['assertions'];table+='| '+str(row['index'])+' | '+str(a['six_state_fields_unchanged'])+' | '+str(a['module_keys_added_exact'] and a['module_keys_removed_zero'])+' | '+str(a['reference_predictors_bound_path'])+' |\n'
tests='| Test | Actual result |\n|---|---|\n| 6 | '+str(len(receipt['checks']))+' checks, all true |\n| 8 | '+str(len(scope['files']))+' file records; '+str(len(scope['functions']))+' function records; no unexpected differences |\n'
tests+=''.join('| 9 '+row['case']+' | expected behavior verified; original assertions '+str(row['passed']['original_assertion_count'])+' |\n' for row in matrix)
paths=sorted(p for p in C.rglob('*') if p.is_file())
index='| Path | SHA-256 |\n|---|---|\n'+''.join('| ['+p.name+']('+p.as_posix()+') | `'+sha(p)+'` |\n' for p in paths)
scan_summary='Own session '+str(LOG)+', after delivered report '+BOUNDARY+' at line '+str(start)+' through line '+str(scan['last_included_line'])+'. '+str(len(calls))+' calls; '+str(len(matches))+' lexical/script candidates. Raw full calls and matching arguments retained in records/STAGE1_ALL_TOOL_CALLS.jsonl and STAGE1_TOOL_SCAN.json. Assembly invocation and its new artifact writes are included; no later user-facing response is claimed as scanned.'
raw='\n\n'.join('Log line '+str(row['line'])+'\n\n```json\n'+json.dumps(row,ensure_ascii=False,indent=2)+'\n```' for row in matches)
body=(C/'STAGE1_REPORT_BODY.txt').read_text(encoding='utf-8')
for key,value in dict(STAMP=stamp,P4_TABLE=table,TEST_TABLE=tests,INDEX=index,DIFF=(R/'candidate_r1_fixed_vs_rev09.diff').read_text(encoding='utf-8').rstrip(),SCAN_SUMMARY=scan_summary,SCAN_RAW=raw).items():body=body.replace('{'+key+'}',value)
with REPORT.open('x',encoding='utf-8',newline='\n') as f:f.write(body)
after={str(p):sha(p) for p in (Path(__file__),C/'STAGE1_REPORT_BODY.txt')};save(R/'stage1_assembly.after.json',dict(at=stamp,scripts=after,unchanged=before==after,report_sha256=sha(REPORT)))
allpaths=set(p for p in C.rglob('*') if p.is_file())|set(p for p in (B/'amendment04_revision09_candidate_r1').rglob('*') if p.is_file())|{REPORT}
with MANIFEST.open('x',encoding='utf-8',newline='\n') as f:
    for p in sorted(allpaths):f.write(sha(p)+'  '+p.as_posix()+'\n')
delivery={str(p):sha(p) for p in (REPORT,MANIFEST,ACCEPT)};save(R/'STAGE1_DELIVERY.json',delivery)
print(json.dumps(delivery,indent=2))
