from pathlib import Path
import ast,copy,difflib,hashlib,json,re
T=Path(__file__).resolve().parent.parent; O=Path(__file__).resolve().parent
D=T/'cl286_noise_controls_execution/c849/s5_regression_01'; S=D/'suite';R=S/'records'
def load(p):return json.loads(Path(p).read_bytes())
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def local(p):
    prefix='/mnt/d/Codex/2026-10-23/task-5/'
    q=T/p[len(prefix):] if p.startswith(prefix) else Path(p)
    assert q.resolve().is_relative_to(T.resolve()),p
    return q
out={}
inventory=load(D/'ARTIFACTS.json');bad=[]
for row in inventory:
    p=(D/row['path']).resolve();assert p.is_relative_to(D.resolve())
    if p.stat().st_size!=row['bytes'] or sha(p)!=row['sha256']:bad.append(row['path'])
assert not bad,bad
out['inventory']={'files':len(inventory),'bytes':sum(x['bytes'] for x in inventory),'mismatches':bad}
claims={}
for line in (D/'REPORT_CL849_S5_LOCAL_REGRESSION.md').read_text(encoding='utf8').splitlines():
    v=[s.strip() for s in line.split('|')]
    if len(v)==4 and v[1]=='sha':claims[v[0]]=sha(T/v[2].removeprefix('T5\\'))==v[3]
assert all(claims.values());out['claims']=claims
pin=load(S/'BEFORE.json');assert all(sha(D/n)==h for n,h in pin['files'].items())
dependencies=load(S/'location_checks.json')['dependency_pins']
assert all(sha(T/n)==h for n,h in dependencies.items())
copies=load(S/'copies.json');copy_results={}
for key,row in copies.items():
    source=Path(row['source']);target=S/row['copy']
    assert sha(source)==row['source_sha256'] and sha(target)==row['sha256']
    original=source.read_text(encoding='utf8');fresh=target.read_text(encoding='utf8')
    # Reverse only the reviewed locations and observation statements, then compare full text.
    fresh=re.sub(r"B=Path\('/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution'\)",'B=C.parent.parent',fresh)
    fresh=re.sub(r"BASE=Path\('/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution'\)",'BASE=C.parent.parent',fresh)
    fresh=''.join(l for l in fresh.splitlines(True) if l.strip()!='from identities import observe_modules' and not l.strip().startswith('observe_modules('))
    assert fresh==original,key
    copy_results[key]=dict(whole_source_reconstructed=True,assertions=len([n for n in ast.walk(ast.parse(original)) if isinstance(n,ast.Assert)]))
out['copies']=copy_results
order=['A1','A2','A3']+[a+str(i) for i in range(1,7) for a in ('B','C')]
matrix=[]
for version in range(7,13):
 for fixture in ('old','distinct'):
    tag='rev%02d_%s'%(version,fixture);f=load(R/('matrix_'+tag+'.FIRST_RESULT.json'));p=load(R/('matrix_'+tag+'.PASSED.json'))
    assert not f['forbidden'];sp=[r['role'] for r in f['spawns']]
    if tag=='rev07_distinct':
        assert f['error'] and 'resolved import differs' in f['error']['message'] and sp==order[:6]
        assert [k for k in order if k in f['roles'] and f['roles'][k]['status']=='completed']==order[:5]
        assert f['roles']['B2']['opens']==f['roles']['B2']['gets']==0 and f['roles']['B2']['status']=='stopped' and len(f['crosses'])==1
    else:
        assert f['error'] is None and sp==order and set(f['roles'])==set(order) and len(f['crosses'])==6
        assert all(x['status']=='completed' for x in f['roles'].values())
        assert p['original_assertion_count']==89 and all(x['ok'] for x in p['checks'])
        assert len(p['checks'])==(91 if version>=9 else 89)
        if version>=9:
            obs=[json.loads(x) for x in (S/'matrix_cases'/tag/'observations.jsonl').read_bytes().splitlines()]
            raw=[x for x in obs if x['kind']=='raw_checks'];assert len(raw)==1 and raw[0]['exact_slices']==144 and raw[0]['exact_fields']==840
    matrix.append(dict(case=tag,checks=len(p['checks']),spawns=len(sp),crosses=len(f['crosses']),expected_negative=tag=='rev07_distinct'))
out['matrix']=matrix
ex=load(S/'TEST_PLAN.json')['report_metadata_exemptions']
assert (S/'TEST_PLAN.json').read_bytes()==(D.parent/'regression/TEST_PLAN.json').read_bytes()
def normalized(x):
    x=copy.deepcopy(x)
    for k in ex['top_level']:x.pop(k,None)
    for a in x['accesses']:
        for k in ex['accesses_each']:a.pop(k,None)
    return (json.dumps(x,ensure_ascii=False,sort_keys=True,allow_nan=False,indent=2)+'\n').encode()
comparisons=[];raw_states=[]
for version in (8,10,11):
    folder=R/('compare_rev%02d_rev12'%version);record=load(folder/'compare_resume.result.json')
    assert record['error'] is None and record['scripts_unchanged']
    assert [x['role'] for x in record['reduced_payloads']]==order
    for x in record['reduced_payloads']:
        a,b=map(local,x['paths']);assert a.read_bytes()==b.read_bytes() and [sha(a),sha(b)]==x['sha256']
    old=load(S/'matrix_cases'/('rev%02d_old'%version)/'report.json');new=load(S/'matrix_cases/rev12_old/report.json')
    assert normalized(old)==normalized(new)
    result=record['result'];assert all(result[k] for k in ('completed_continuation_no_reopen','continued_report_byte_equal','report_byte_equal_after_declared_metadata_exemptions'))
    state=result['raw_artifacts_unchanged'];assert len(state)==3
    for p,identity in state.items():assert sha(local(p))==identity['sha256'] and local(p).stat().st_size==identity['bytes']
    raw_states.append(state);comparisons.append(dict(old_revision=version,payloads=15,report_recomputed_equal=True,recovery_claim_confirmed_by_original_assertions=True))
assert raw_states[0]==raw_states[1]==raw_states[2]
out['comparisons']=comparisons;out['raw_state_records_equal']=True
faults=[]
for name in ('disk_full','memory','rename','capacity','reduced_fail','hard_exit_raw','hard_exit_reduced'):
    f=load(R/('fault_'+name+'.FIRST_RESULT.json'));assert f['error'] is None
    a=f['receipts']['A1']
    if name=='reduced_fail':assert a['status']=='stopped' and 'continuation payload persistence failed' in a['error'] and 'raw_gains' not in a
    elif name.startswith('hard_exit'):
        assert a['status']=='stopped' and a['child_exitcode']==73 and not (S/'fault_cases'/name/'fixture/run/A1.actual.json').exists()
        assert (S/'fault_cases'/name/'fixture/run/A1.interrupted.json').is_file()
    else:
        reason={'disk_full':'ENOSPC injected','memory':'MemoryError','rename':'rename injected','capacity':'insufficient free space'}[name]
        assert a['status']=='completed' and a['raw_gains']['status']=='not_written' and reason in a['raw_gains']['reason']
        assert f['receipts']['A2']['status']=='completed' and f['receipts']['A2']['raw_gains']['status']=='written'
    faults.append(dict(case=name,status=a['status']))
out['faults']=faults
receipt=load(R/'test6.result.json');assert receipt['error'] is None and all(c['got']==c['want'] and c['ok'] for c in receipt['checks']);out['receipt_rows']=len(receipt['checks'])
out['suite_rc']={}
for name in load(S/'PLAN.json')['order']:
    rc=load(R/(name+'.result.json'));assert rc['observed']==rc['expected']==0;out['suite_rc'][name]=rc['observed']
# Independently compare source roots, regenerate the delivered complete difference.
B=T/'cl286_noise_controls_execution';old=B/'amendment04_revision11_candidate';new=B/'amendment04_revision12_candidate';rows=load(D/'CANDIDATE_MEMBERS.json');diff=[]
for row in rows:
    p=new/row['path'];q=old/row['path'];assert sha(p)==row['sha256'] and p.stat().st_size==row['bytes']
    assert (sha(q) if q.exists() else None)==row['old_sha256']
    if row['sha256']!=row['old_sha256']:diff.extend(difflib.unified_diff(q.read_text(encoding='utf8').splitlines(True) if q.exists() else [],p.read_text(encoding='utf8').splitlines(True),'rev11/'+row['path'],'rev12/'+row['path']))
assert ''.join(diff)==(D/'CANDIDATE_COMPLETE.diff').read_text(encoding='utf8')
changed=[x['path'] for x in rows if x['old_sha256']!=x['sha256']]
assert set(changed)=={'amendment04/cl286_truth.py','amendment04/cl286_runtime.py','amendment04/tests/test_capacity_revision12.py'}
root=load(D/'root_review_utf8/ROOT_AUDIT.json');assert root['passed'] and root['parity_rc']==1 and len(root['permitted_missing_audit'])==11 and all(x.startswith('s1_audit/') for x in root['permitted_missing_audit'])
assert all(x['passed'] for x in root['rows']) and not root['extra_members']
baseline=[]
for line in (old/'CANDIDATE_SHA256SUMS_RELEASE.txt').read_text().splitlines():
    h,rel=line.split(None,1);rel=rel.strip().replace('\\','/');assert sha(old/rel)==h and (new/rel).is_file();baseline.append(rel)
out['root']={'members':len(rows),'changed':changed,'old_manifest_members':len(baseline),'permitted_audit_omissions':len(root['permitted_missing_audit']),'complete_diff_recomputed':True}
old_tool=(D/'audit_candidate.py').read_text(encoding='utf8');fixed=(D/'audit_candidate_utf8.py').read_text(encoding='utf8')
assert fixed.replace("'root_review_utf8'","'root_review'").replace(".read_text(encoding='utf-8')",'.read_text()')==old_tool
out['root_tool_repair']='Only UTF-8 text reads and fresh output root'
pins={str((T/n).resolve()):h for n,h in dependencies.items()}
pins.update({str((T/n).resolve()):h for n,h in load(D/'RECEIPT_MODULES_BEFORE.json')['files'].items()})
module_records=[]
for p in sorted(R.glob('modules_*.jsonl')):
    for line in p.read_bytes().splitlines():
        row=json.loads(line)
        for m in row['modules']:
            path=local(m['path']);assert sha(path)==m['sha256']==pins[str(path.resolve())]
            assert m['expected_path'] is None or m['expected_path']==m['path']
        module_records.append((p.name,row['case'],len(row['modules'])))
out['module_records']=len(module_records)
credit=load(D/'CREDIT_CHECK.json')
assert all(sha(Path(x['path']))==x['expected']==x['observed'] for x in credit['identities'])
for x in credit['receipts']:
    stem=D.parent/'regression/records'/x['label']
    for suffix,key in (('.result.json','receipt_sha256'),('.out','stdout_sha256'),('.err','stderr_sha256')):assert sha(Path(str(stem)+suffix))==x[key]
out['credited_identities']=len(credit['identities']);out['preservation']={'before_count':len(load(D/'before.json')),'saved_after':load(D/'after.json'),'limit':'Count and saved comparison checked; not a new rehash of every historical file or proof against transient changes.'}
# Verify recorded tool inputs against bounded original transcript records and pair actual launch/terminal by ID.
link=load(D/'REGRESSION_WSL_LINKAGE.json');agent=load(D/'REGRESSION_TOOL_INPUTS.json')
source_rows={}
with Path(link['source']).open('rb') as stream:
 for number,line in enumerate(stream,1):
    if number>link['cutoff_line']:break
    if number>=agent['line_start']:source_rows[number]=json.loads(line)
for row in agent['inputs']:
    e=source_rows[row['line']];p=e['payload'];assert p.get('input',p.get('arguments',''))==row['input'] and p['call_id']==row['call_id']
for a,b in (('actual_request','actual_return'),('terminal_poll','terminal_return')):
    req=source_rows[link[a]['line']]['payload'];ret=source_rows[link[b]['line']]['payload'];assert req['call_id']==ret['call_id']==link[a]['call_id'] and ret['output']==link[b]['output']
assert 'require_escalated' in link['actual_request']['input'] and 'session_id:28839' in link['terminal_poll']['input']
terminal=[json.loads(b['text']) for b in link['terminal_return']['output'] if b.get('text','').startswith('{')];assert terminal[-1]['exit_code']==0
summary=load(D/'scope_final/summary.json');records=load(D/'scope_final/tool_records.json');main_raw={}
with Path(summary['source']).open('rb') as stream:
 for n,line in enumerate(stream,1):
    if n>summary['end_line']:break
    if n>=summary['start_line']:main_raw[n]=json.loads(line)
assert all(main_raw[x['line']]['payload']==x['payload'] for x in records)
calls=[x for x in records if x['payload']['type'] in ('function_call','custom_tool_call')]
out['scope']={'main_calls':len(calls),'agent_calls':len(agent['inputs']),'polls':link['poll_count'],'single_request_call_id':link['actual_request']['call_id'],'request_before_terminal':link['actual_request']['at']<link['terminal_return']['at'],'pin_before_request':pin['at']<link['actual_request']['at'],'limit':'Direct call snapshot, not complete OS audit'}
assert out['scope']['pin_before_request']
out['source_record_events']=[dict(line=x['line'],timestamp=x['timestamp'],name=x['payload'].get('name'),preview=str(x['payload'].get('input',x['payload'].get('arguments','')))[:220]) for x in calls]
scanner=load(D/'PERMISSION_SCANNER_CHECKS_r3.json');assert len(scanner['cases'])==6 and all(x['observed']==x['expected'] for x in scanner['cases']);out['scanner_controls']=6
(O/'AUDIT_S5.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf8')
print(json.dumps({k:v for k,v in out.items() if k!='source_record_events'},ensure_ascii=False,indent=2))
print('AUDIT_S5.json',sha(O/'AUDIT_S5.json'))
