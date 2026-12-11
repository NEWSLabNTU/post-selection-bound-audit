"""Read saved S11 evidence and reproduce closed-pipe polling with an empty local pipe only."""
from pathlib import Path
import hashlib,json,multiprocessing as mp,sys
R=Path(__file__).resolve().parent;T=R.parents[1];D=T/'cl286_noise_controls_execution/c849/s11_main_local_01'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
load=lambda p:json.loads(p.read_bytes())
rows=[]
def check(n,a,e):rows.append(dict(name=n,observed=a,expected=e,match=a==e))
report=D/'REPORT_S11_LOCAL_STOP.md';check('report digest',sha(report),'8f5e2aaa3b593153bc0c1a2eddd02a7da67fbe20974b2498dd70ab829526f1c3')
for line in report.read_text(encoding='utf8').splitlines():
 p=[x.strip() for x in line.split('|')]
 if len(p)==4 and p[1]=='sha':check(p[0],sha(T/p[2].removeprefix('T5\\')),p[3])
start=load(D/'records/STEP0.json')
for folder,before in start['snapshots'].items():
 root=Path(folder);after={str(p.relative_to(root)):sha(p) for p in root.rglob('*') if p.is_file()};check('snapshot '+folder,after,before)
for name,h in load(D/'records/PRE_RUN_PINS.json').items():check('pin '+name,sha(D/name),h)
case=D/'cases/positive/F4main';w=case/'main_witness';owned=load(w/'ownership.json');child=load(w/'child_auth.json');trace=load(w/'child_trace.json')
before=load(D/'records/positive/BEFORE.json');after={str(p.relative_to(case)):sha(p) for p in case.rglob('*') if p.is_file()}
check('fixture unchanged',{k:after.get(k) for k in before},before)
added=[x for x in after if x not in before];check('added within witness',all(Path(x).parts[0]=='main_witness' for x in added),True)
check('forbidden added',[x for x in added if x.lower().endswith(('.h5','.hdf5','.draft.json','.opened.json','.actual.json','.interrupted.json','.tmp'))],[])
check('child rc',owned['child_exit'],0);check('child alive',owned['child_alive'],False);check('join timeout',owned['timed_out'],False)
check('PID binding',[child['pid'],child['parent_pid']],[owned['child_pid'],owned['parent_pid']])
check('hook inactive',[trace['hook_armed'],trace['hook_activations']],[False,0]);check('authentication count',trace['authenticated_returns'],1);check('preaccess',trace['access'],None)
for k,p in [('runtime_sha','amendment04/cl286_runtime.py'),('truth_sha','amendment04/cl286_truth.py'),('manifest_sha','amendment04/manifest.json'),('package_sha','amendment04_deploy.tar'),('freeze_sha','CODE_FREEZE_CL286_AMENDMENT_04.md'),('binding_sha','fixture_bindings.json'),('prepared_sha','PREPARED.json')]:check(k,child[k],sha(case/p))
check('original checker',sha(case/'check_main.py'),sha(D.parent/'s7_f4_01/payload/check_main.py'))
for item in load(case/'LOCAL_FIXTURE_SOURCES.json')['copy_origins']:check('copy '+item['asset'],sha(case/item['asset']),sha(Path(item['source'])))
events=[json.loads(x) for x in (w/('CL822_SCOPE_%s.jsonl'%child['pid'])).read_text().splitlines()]
check('manifest observed',any(Path(n)==case/'amendment04/manifest.json' for n,f in events),True)
check('forbidden opens',[n for n,f in events if n.lower().endswith(('.h5','.hdf5','.draft.json','.opened.json','.actual.json','.interrupted.json'))],[])
check('only positive case',sorted(x.name for x in (D/'cases').iterdir()),['positive'])
check('no parent success marker','MAIN_MODULE_PASS ' in (D/'records/positive/stdout.txt').read_text(encoding='utf8'),False)
check('parent exit',load(D/'records/positive/EXIT.json')['rc'],1)
# No process starts, candidate imports, patching, operational retry or server access.
recv,send=mp.Pipe(False);send.close()
try:
 try:result={'value':recv.poll()}
 except Exception as exc:result={'type':type(exc).__name__,'winerror':getattr(exc,'winerror',None)}
finally:recv.close()
check('empty closed Windows pipe poll',result,dict(type='BrokenPipeError',winerror=109))
out=dict(checks=rows,passed=all(x['match'] for x in rows),count=len(rows),pipe_probe=result,interpreter=sys.version,limitations='No candidate acceptance rerun and no reconstruction of a parent PASS. Snapshot evidence is not machine-wide telemetry.')
with (R/'AUDIT_S11.json').open('x',encoding='utf8') as f:json.dump(out,f,indent=2,ensure_ascii=False)
print(json.dumps(dict(count=len(rows),passed=out['passed'],failed=[x['name'] for x in rows if not x['match']],pipe_probe=result)))
