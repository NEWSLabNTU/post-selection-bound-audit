"""Assemble CL519 evidence and exact tool-call scan; no remote actions."""
from pathlib import Path
from datetime import datetime,timezone,timedelta
import hashlib,json,re
C=Path(__file__).resolve().parent;T=C.parent;R=C/'records';D=T/'amendment04_revision08_candidate'
def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def encoded(value):return (json.dumps(value,ensure_ascii=True,indent=2)+'\n').encode('utf-8')
def indent(value):return '\n'.join('    '+line for line in value.splitlines())
def table(headers,rows):return '\n'.join(['| '+' | '.join(headers)+' |','| '+' | '.join('---' for _ in headers)+' |']+['| '+' | '.join(str(value).replace('|','\\|').replace('\n',' ') for value in row)+' |' for row in rows])
def load(name):return json.loads((R/name).read_bytes())
tz=timezone(timedelta(hours=8))
def stamp(epoch):return datetime.fromtimestamp(epoch,tz).isoformat()

scope=load('CANDIDATE_SCOPE.json')
assert {name:sha(T/name) for name in scope['before']}==scope['before']
assert {name:sha(D/name) for name in scope['after']}==scope['after']
assert scope['changed_files']==['amendment04/cl286_truth.py']
assert set(scope['changed_functions'])=={'cross_transaction','run_truth_stage','run_truth_stage.run'}
assert sha(T/'amendment04/tests/fixture.py')==scope['fixture_original_sha256']==sha(C/'test_sources/fixture_original.py')
for name in ('acceptance.py','test_support.py'):
    assert sha(T/'amendment04/tests'/name)==sha(C/'test_sources'/name)
sequence=load('PRODUCTION_SEQUENCE.json')
assert sequence['all_expected_orders_match']
release=load('RELEASE_ARTIFACTS_REV08.json')
assert sha(release['snapshot'])==release['snapshot_sha256']
assert sha(release['procedure'])==release['procedure_sha256']
snapshot=json.loads(Path(release['snapshot']).read_bytes())
assert snapshot['deployed_sources']==scope['after']
probe_lines=[json.loads(line) for line in (R/'probe_before.stdout.txt').read_text(encoding='utf-8').splitlines() if line.strip()]
assert probe_lines[-1]==dict(expected_failure_reproduced=True,all_truth_related_counts_zero=True)
assert probe_lines[-2]['candidate_sha256']=={name:scope['before']['amendment04/'+name] for name in probe_lines[-2]['candidate_sha256']}
cases={}
case_rows=[]
for version,fixture in (('before','old'),('before','distinct'),('after','old'),('after','distinct')):
    label='fixture_'+version+'_'+fixture
    value=load(label+'.FIRST_RESULT.json');passed=load(label+'.PASSED.json')
    assert passed['expected_behavior_verified'] and passed['all_truth_related_counts_zero']
    assert value['expected_failure']==(version=='before' and fixture=='distinct')
    assert value['truth_source_sha256']==scope[version]['amendment04/cl286_truth.py']
    assert not any(value[key] for key in ('truth_sentinel_calls','development_h5_opens','development_gets','forbidden_open_attempts'))
    assert all(row['ok'] for row in value['checks'])
    cases[version+'_'+fixture]=value
    case_rows.append((version,fixture,'expected B2 import failure verified' if value['expected_failure'] else 'completed; existing 89 assertions passed',len(value['checks']),sum(row['status']=='completed' for row in value['roles'].values()),len(value['cross_checkpoints']),sha(R/(label+'.FIRST_RESULT.json'))))
final=cases['after_distinct']
assert len(final['roles'])==15 and len(final['cross_checkpoints'])==6
assert len({row['sys_path_sha256'] for row in final['spawns']})==1
assert any(row['role']=='B3' for row in final['first_synthetic_gets'])
observations=[json.loads(line) for line in (R/'fixture_after_distinct.observations.jsonl').read_text(encoding='utf-8').splitlines()]
mapping=next(row for row in observations if row['kind']=='fixture_path_mapping')
production=json.loads((T/'amendment04/config.json').read_bytes())
code_keys=('cl131_root','forward','desc','desc_wrap','wrap','cross','stat','cross_desc','cross_stat','scorer','cross_scorer')
assert all(mapping['paths'][key]==production['paths'][key] for key in code_keys)
run_records=[]
for name in ('probe_before','prepare_candidate','fixture_matrix','collect_sequence','release_artifacts'):
    before=load(name+'.before.json');after=load(name+'.after.json')
    assert after['rc']==0 and after['unchanged'],name
    run_records.append((name,after['rc'],after['unchanged'],sha(R/(name+'.before.json')),sha(R/(name+'.after.json'))))

session=Path(r'C:\Users\12254\.codex\sessions\2026\11\19\rollout-2026-11-19T18-51-17-01a1f36e-a5a2-7350-bebc-94cd46eba177.jsonl')
raw=session.read_bytes();size=raw.rfind(b'\n')+1;raw=raw[:size]
entries=[json.loads(line) for line in raw.splitlines()]
marker='9478a46a2136eeb4a4a8fa405b35959d1f9c7c32f4cdf11311a8dc53ad181eb2'
cutoff=datetime.fromisoformat('2026-11-22T21:39:00+08:00').timestamp()
found=[]
for index,entry in enumerate(entries):
    p=entry.get('payload',{})
    message=(entry.get('type')=='response_item' and p.get('type')=='message') or (entry.get('type')=='event_msg' and p.get('type') in ('agent_message','user_message'))
    epoch=datetime.fromisoformat(entry['timestamp'].replace('Z','+00:00')).timestamp()
    if message and marker in json.dumps(p) and epoch>=cutoff:found.append(index)
assert found,'previous delivered report message boundary not found'
start=found[0]
calls=[];shells={}
for entry in entries[start:]:
    p=entry.get('payload',{})
    if entry.get('type')=='response_item' and p.get('type') in ('custom_tool_call','function_call'):
        calls.append(dict(ordinal=entry.get('ordinal'),timestamp=entry['timestamp'],name=p.get('name'),call_id=p.get('call_id'),input=p.get('input',p.get('arguments'))))
    item=p.get('item',{})
    if entry.get('type')=='event_msg' and item.get('type')=='CommandExecution':
        shells[item['id']]=dict(id=item['id'],command=item.get('command'),status=item.get('status'))
patterns={
    'rm/delete':r'(?i)(?<![\w])(?:rm|rmdir|Remove-Item)(?![\w])|\.(?:unlink|rmdir)\s*\(',
    'mv/move':r'(?i)(?<![\w])(?:mv|Move-Item)(?![\w])|\.(?:rename|replace)\s*\(',
    'kill/signals':r'(?i)(?<![\w])(?:kill|pkill|killall|Stop-Process|taskkill)(?![\w])',
    'overwrite/write':r'(?i)\b(?:Set-Content|Out-File|Copy-Item)\b|\.write_(?:text|bytes)\s*\(|\*\*\* (?:Update|Delete) File:',
    'new script/write':r'\*\*\* Add File:.*\.(?:py|ps1)|\.open\s*\([\x27\x22](?:x|xb|a|w|wb)[\x27\x22]',
    'saved mutating script invocation':r'(?:run_probe_before|prepare_candidate|run_fixture_matrix|assemble_release_rev08|run_rev08_delivery)\.py'
}
matches=[]
for call in calls:
    hit=[name for name,pattern in patterns.items() if re.search(pattern,str(call['input']))]
    if hit:matches.append(dict(categories=hit,raw_call=call))
scan=dict(source=str(session),basis='first message containing previous delivered final report SHA after 21:39+08',previous_delivery_sha256=marker,start_ordinal=entries[start].get('ordinal'),start_time=entries[start]['timestamp'],end_ordinal=entries[-1].get('ordinal'),end_time=entries[-1]['timestamp'],prefix_bytes=size,prefix_sha256=hashlib.sha256(raw).hexdigest(),tool_call_count=len(calls),matched_calls=len(matches),patterns=patterns,matches=matches,command_executions=list(shells.values()),scope='All recorded tool-call inputs from the previous delivered report through the complete-line prefix read during this final assembly, including nested tools in exec. Outputs and reasoning excluded. Raw literal hits include source text and patterns, not only executed commands. The enclosing local runner only writes its completion record and prints delivery hashes after this cutoff; no later tools are planned.')

parts=[(C/'REPORT_REV08_NOTES.md').read_text(encoding='utf-8'),'\n\nReport assembled at '+datetime.now(tz).isoformat()+'\n', '\n## 1. First reproduction, exact raw output\n\n',indent((R/'probe_before.stdout.txt').read_text(encoding='utf-8')),'\n\nProbe script: '+str(C/'probe_before.py')+'; SHA-256 '+sha(C/'probe_before.py'), '\n\n## 2. Candidate identities and complete diff\n\n',table(['Member','Revision 07 SHA-256','Revision 08 SHA-256'],[(name,scope['before'][name],scope['after'][name]) for name in scope['before']]),'\n\nFunction-byte comparison: '+str(scope['function_count'])+' named/nested definitions; '+str(scope['unchanged_function_count'])+' unchanged. Changed: '+', '.join(scope['changed_functions'])+'. Individual lambdas are not separately enumerated in this revision; the complete file diff is below.\n\n',indent((R/'CANDIDATE_REV07_REV08.diff').read_text(encoding='utf-8'))]
line_rows=[]
for number,line in enumerate((D/'amendment04/cl286_truth.py').read_text(encoding='utf-8').splitlines(),1):
    if 'sys_path_baseline' in line or 'roles.cross(seed, epsilon)' in line:
        line_rows.append((str(D/'amendment04/cl286_truth.py')+':'+str(number),line.strip()))
parts.extend(['\n\n',table(['Final source location','Line'],line_rows),'\n\n## 3. Four predeclared results\n\n',table(['Version','Fixture','Observed expected result','Unchanged acceptance assertions','Completed synthetic roles','CL168 checkpoints','Raw result SHA-256'],case_rows),'\n\nOnly the following line was added to the new fixture:\n\n',indent((R/'FIXTURE_DISTINCT_SCORERS.diff').read_text(encoding='utf-8')),'\n\nReal production executable dependency paths used by the successful distinct-scorer case:\n\n',table(['Field','Observed path'],[(key,mapping['paths'][key]) for key in code_keys]),'\n\nSynthetic data paths and existing fixture sizes/capacity:\n\n',indent(json.dumps(mapping,ensure_ascii=False,indent=2))])
parts.extend(['\n\n## 4. Successful distinct-scorer production sequence\n\n',table(['Observed event','Time Asia/Taipei','sys.path SHA before spawn'],[(row['event'],stamp(row['at']),row.get('sys_path_sha256','CL168 parent checkpoint')) for row in sequence['cases']['after_distinct']['sequence']]),'\n\n',table(['Role','Status','Synthetic opens','Synthetic gets','Unique windows','Synthetic closes','Start','End'],[(row['role'],final['roles'][row['role']]['status'],final['roles'][row['role']]['opens'],final['roles'][row['role']]['gets'],final['roles'][row['role']].get('unique_windows'),final['roles'][row['role']]['closes'],final['roles'][row['role']]['start'],final['roles'][row['role']]['end']) for row in final['spawns']]),'\n\nFirst returned synthetic window in each role:\n\n',table(['Role','First window','Child PID','Time'],[(row['role'],row['window'],row['pid'],stamp(row['at'])) for row in final['first_synthetic_gets']]),'\n\nTruth-related guard counts for each case:\n\n',table(['Case','Truth sentinel','HDF5 handle requests','Development gets','Forbidden file opens'],[(name,value['truth_sentinel_calls'],value['development_h5_opens'],value['development_gets'],value['forbidden_open_attempts']) for name,value in cases.items()])])
parts.extend(['\n\n## 5. A2 read-only filesystem observation\n\nObserved by probe completed at '+stamp(load('probe_before.exit.json')['at'])+'; no writes to either configured path.\n\n',indent(json.dumps(probe_lines[0]['result'],ensure_ascii=False,indent=2)),'\n\n## 6. Superseding release artifacts (not executed)\n\n',indent(json.dumps(release,ensure_ascii=False,indent=2)),'\n\n## 7. Recorded checks and evidence hashes\n\n',table(['Run','rc','Script bytes unchanged','Before record SHA','After record SHA'],run_records)])
evidence={str(path):sha(path) for path in sorted(R.iterdir()) if path.is_file() and not path.name.startswith('rev08_delivery.')}
for path in sorted(C.glob('*.py')):evidence[str(path)]=sha(path)
for path in (C/'REPORT_REV08_NOTES.md',C/'RELEASE_REV08_PREAMBLE.md',Path(release['snapshot']),Path(release['procedure']),T.parent/'cl519_cl286_rev08/PROMPT_CL286_AMENDMENT_04_REVISION_08.md',T.parent/'cl517_cl286_final_review/review/REVIEW_CL286_FINAL_DIFF.md'):
    evidence[str(path)]=sha(path)
parts.extend(['\n\n',table(['Evidence path','SHA-256'],evidence.items()),'\n\n## 8. Destructive-command scan and exact raw matches\n\n',indent(json.dumps(scan,ensure_ascii=False,indent=2)),'\n\nAll commands are preserved above, including test-directory writes and preparation of the new candidate. The original source tree, delivered reports and existing checkers were not edited. This assembler uses direct concatenation so literal placeholders inside raw calls are retained unchanged. Stop after delivery.\n'])
report=T/'REPORT_CL286_AMENDMENT_04_REVISION_08.md'
artifacts={R/'TOOL_CALL_SCAN_REV08.json':encoded(scan),R/'TOOL_CALLS_RAW_REV08.jsonl':''.join(json.dumps(call,ensure_ascii=True)+'\n' for call in calls).encode('utf-8'),report:''.join(parts).encode('utf-8')}
manifest=dict(report=str(report),sha256=hashlib.sha256(artifacts[report]).hexdigest(),candidate=scope['candidate'],candidate_truth_sha256=scope['after']['amendment04/cl286_truth.py'],release_artifacts=release,evidence=evidence,tool_scan_sha256=hashlib.sha256(artifacts[R/'TOOL_CALL_SCAN_REV08.json']).hexdigest(),four_expected_results_verified=True,fullscale_rehearsal_repeated=False,no_freeze_or_deployment=True)
artifacts[R/'REV08_DELIVERY_MANIFEST.json']=encoded(manifest)
for path in artifacts:assert not path.exists(),str(path)
for path,data in artifacts.items():
    with path.open('xb') as stream:stream.write(data)
print(json.dumps(dict(report=str(report),sha256=sha(report),manifest=str(R/'REV08_DELIVERY_MANIFEST.json'),manifest_sha256=sha(R/'REV08_DELIVERY_MANIFEST.json'),four_expected_results_verified=True,scanned_tool_calls=len(calls),scan_matches=len(matches))))
