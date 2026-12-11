"""CL568 local five-fix derivative; preserve all unrelated source bytes."""
from pathlib import Path
import base64,difflib,hashlib,json,datetime,ast
C=Path(__file__).resolve().parent;B=C.parent;O=B/'amendment04_revision09_cl564_n_package';R=C/'records';P=C/'n_payload';D=C/'n_sources'
R.mkdir(exist_ok=True)
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def write(p,s):
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('x',encoding='utf-8',newline='\n') as f:f.write(s)
def save(p,v):write(p,json.dumps(v,ensure_ascii=True,indent=2)+'\n')
def copy(a,b):
    b.parent.mkdir(parents=True,exist_ok=True)
    with b.open('xb') as f:f.write(a.read_bytes())
before={str(p):sha(p) for p in O.rglob('*') if p.is_file()};before[str(Path(__file__))]=sha(__file__);save(R/'build.before.json',before)
changes=[]
def derive(a,b,s,reason):
    write(b,s);diff=R/'diffs'/(b.name+'.diff');write(diff,''.join(difflib.unified_diff(a.read_text(encoding='utf-8').splitlines(True),s.splitlines(True),fromfile=str(a),tofile=str(b))))
    changes.append(dict(old=str(a),old_sha256=sha(a),new=str(b),new_sha256=sha(b),reason=reason,diff=str(diff)))
P.mkdir();D.mkdir()
for p in (O/'n_sources').glob('*.py'):
    if p.name!='p14_compare.py':copy(p,D/p.name)
comp=(O/'n_sources/p14_compare.py').read_text(encoding='utf-8')
comp=comp.replace("order=['A1'", "if any((ROOT/n).exists() for n in ('N_EXPECTATIONS.json','P14_COMPARISON.json','COMPARE_STARTED.json')):raise FileExistsError('comparison evidence already exists; no retry or overwrite')\n    write_new(ROOT/'COMPARE_STARTED.json',dict(case=case))\n    order=['A1'")
comp=comp.replace("dict(expected_sizes=expected_sizes,all_slices_passed=True)","dict(expected_sizes=expected_sizes,all_slices_passed=True,evidence=evidence)")
derive(O/'n_sources/p14_compare.py',D/'p14_compare.py',comp,'F3 exclusive comparison attempt/output refusal; F5 persist complete evidence before byte assertion')
for p in (C/'n_extra').glob('*.py'):copy(p,D/p.name)
driver=(O/'p14_native_driver.py').read_text(encoding='utf-8')
driver=driver.replace("assert load(task/'truth_run_01/publication.json')['appended'] is True","assert load(sessions[0]/'publication.json')['appended'] is True")
driver=driver.replace("from pathlib import Path", "from pathlib import Path\nfrom p14_retry import run_retry\nfrom p14_prepare_client import run_detached")
driver=driver.replace("assert a['lock_holder_sha256']==sha(C/'p14_lock_holder.py')", "assert a['lock_holder_sha256']==sha(C/'p14_lock_holder.py')\n    for name in ('p14_retry.py','p14_prepare_client.py'):assert sha(C/name)==a['local_helpers'][name]")
driver=driver.replace("def parsed(text,prefix):", "def resilient(argv,label,records):\n    cfg=load(C/'n_payload/production_config.json');return run_retry(argv,label,records,cfg['transport']['reconnect_seconds'],10)\n\ndef parsed(text,prefix):")
driver=driver.replace("parsed(run_saved(capture,","parsed(resilient(capture,")
driver=driver.replace("parsed(run_saved(ssh_argv(plan)+[remote_command(plan,sha(approval_path),info['root']+'/p14_compare.py')],","parsed(resilient(ssh_argv(plan)+[remote_command(plan,sha(approval_path),info['root']+'/p14_compare.py')],")
old="    text=run_saved(ssh_argv(plan)+[remote_command(plan,sha(args.approval),plan['remote_root']+'/p14_prepare_remote.py')],'02_prepare',rec)\n    infos=[json.loads(line[len('P14_PREPARED '):]) for line in text.splitlines() if line.startswith('P14_PREPARED ')];assert [i['case'] for i in infos]==['N']"
new="    def command(*parts):return ssh_argv(plan)+[remote_command(plan,sha(args.approval),plan['remote_root']+'/p14_prepare_control.py',parts)]\n    transport=load(C/'n_payload/production_config.json')['transport']\n    infos=run_detached(command,'N','N',rec/'02_prepare',transport['reconnect_seconds'],10,transport['poll_seconds']);assert [i['case'] for i in infos]==['N']"
assert old in driver;driver=driver.replace(old,new)
derive(O/'p14_native_driver.py',C/'p14_native_driver.py',driver,'F1 continuation publication directory; F2 detached one-shot preparation; F3 bounded 255-only calls')
copy(O/'p14_lock_holder.py',C/'p14_lock_holder.py')
for p in (O/'n_payload').rglob('*'):
    if p.is_file() and p.relative_to(O/'n_payload').as_posix() not in ('PLAN.json','PAYLOAD_MANIFEST.json') and p.parent!=O/'n_payload':copy(p,P/p.relative_to(O/'n_payload'))
for name in ('production_config.json','production_binding.json','RAW_EXPECTATIONS.json'):copy(O/'n_payload'/name,P/name)
query=B/'amendment04_revision09_cl562_small/records/READONLY_RESULT.json';assert sha(query)=='d65593bd22c39e8968b068459184fae77690602f6dd53df3e8c3001165a8b3c3'
facts=json.loads(query.read_bytes());expected=json.loads((P/'RAW_EXPECTATIONS.json').read_bytes())['seeds']
for row in facts['raw_size']:
    print(json.dumps(dict(seed=row['seed'],observed=expected[row['seed']],expected_from_query=row)),flush=True)
    assert expected[row['seed']]['draws_per_share']==row['draws_per_share'] and expected[row['seed']]['npz_bytes']==row['expected_uncompressed_npz_bytes']
for p in D.glob('*.py'):copy(p,P/p.name)
plan=json.loads((O/'PLAN.json').read_bytes());plan['remote_root']='/home/thsxw/cl131/cl286_noise_controls_execution/cl568_p14_n_r1_01';plan['local_roots']={'N':str(B/'p14nc568_r1_01')};plan['retry_policy']=dict(rc=255,interval_seconds=60,max_attempts=10,basis='candidate transport.reconnect_seconds; 9 waits maximum; other nonzero stops');plan['preparation']='one launch only; detached worker; short poll; final marker plus exit record; result digest verified';save(P/'PLAN.json',plan);save(C/'PLAN.json',plan)
manifest={p.relative_to(P).as_posix():sha(p) for p in sorted(P.rglob('*')) if p.is_file()};save(P/'PAYLOAD_MANIFEST.json',manifest)
members={p.relative_to(P).as_posix():base64.b64encode(p.read_bytes()).decode() for p in sorted(P.rglob('*')) if p.is_file()}
old_up=(O/'p14_upload_n.py').read_text(encoding='utf-8');tree=ast.parse(old_up);lines=old_up.splitlines(True)
for node in reversed(tree.body):
    if isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Name) and node.targets[0].id in ('MEMBERS','ROOT'):
        name=node.targets[0].id;lines[node.lineno-1:node.end_lineno]=[name+'='+ (repr(members) if name=='MEMBERS' else 'Path('+repr(plan['remote_root'])+')')+'\n']
derive(O/'p14_upload_n.py',C/'p14_upload_n.py',''.join(lines),'F2 transport helpers and revised identities in new root; uploader gate unchanged')
inventory=[]
for p in (O/'n_sources').glob('*.py'):
    q=D/p.name;row=dict(name=p.name,old_sha256=sha(p),new_sha256=sha(q),equal=p.read_bytes()==q.read_bytes());print(json.dumps(row));inventory.append(row)
    if p.name!='p14_compare.py':assert row['equal']
    if p.name!='p14_compare.py':write(R/'diffs'/(p.name+'.diff'),'')
reference=B/'SHA256SUMS_CL286_REVISION_09_CL540_STAGE1.txt';identity=[]
for line in reference.read_text(encoding='utf-8').splitlines():
    h,n=line.split('  ',1);p=Path(n)
    if p.is_relative_to(B/'amendment04_revision09_candidate_r1'):
        row=dict(path=str(p),observed=sha(p),expected=h);print(json.dumps(row));assert row['observed']==h;identity.append(row)
compiled=[]
for p in sorted(set(P.rglob('*.py'))|set(D.glob('*.py'))|set(C.glob('*.py'))):compile(p.read_bytes(),str(p),'exec');compiled.append(dict(path=str(p),sha256=sha(p)))
review={p.relative_to(C).as_posix():sha(p) for p in sorted(P.rglob('*')) if p.is_file()}
for n in ('p14_upload_n.py','p14_native_driver.py','p14_lock_holder.py','p14_retry.py','p14_prepare_client.py','approve_n_r1.py'):review[n]=sha(C/n)
save(C/'REVIEW_IDENTITIES.json',review);save(R/'BUILD_RESULT.json',dict(passed=True,compiled=compiled,source_inventory=inventory,candidate_identity=identity,changes=changes,approval_generated=False));save(R/'build.after.json',dict(unchanged=all(sha(p)==h for p,h in before.items()),scripts={p:sha(p) for p in before}));assert all(sha(p)==h for p,h in before.items())
print('BUILD_OK '+str(len(compiled)),flush=True)
