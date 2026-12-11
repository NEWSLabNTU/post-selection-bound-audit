"""Read retained evidence after the S11 stop, without rerunning any acceptance case."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):return json.loads(p.read_bytes())
rows=[]
def compare(label,observed,expected):
    rows.append(dict(label=label,observed=observed,expected=expected,match=observed==expected))
start=load(R/'records/STEP0.json')
for folder,prior in start['snapshots'].items():
    root=Path(folder);after={str(p.relative_to(root)):sha(p) for p in root.rglob('*') if p.is_file()}
    compare('immutable prior tree '+folder,after,prior)
pins=load(R/'records/PRE_RUN_PINS.json')
for name,h in pins.items():compare('pre-run source '+name,sha(R/name),h)
case=R/'cases/positive/F4main';before=load(R/'records/positive/BEFORE.json')
after={str(p.relative_to(case)):sha(p) for p in case.rglob('*') if p.is_file()}
compare('original fixture bytes',{k:after.get(k) for k in before},before)
added={k:v for k,v in after.items() if k not in before}
compare('new files within witness',all(k.startswith('main_witness'+__import__('os').sep) for k in added),True)
compare('forbidden outputs',[k for k in added if k.endswith(('.h5','.hdf5','.draft.json','.opened.json','.actual.json','.interrupted.json','.tmp'))],[])
owned=load(case/'main_witness/ownership.json');child=load(case/'main_witness/child_auth.json');trace=load(case/'main_witness/child_trace.json')
compare('saved child exit',owned['child_exit'],0);compare('saved child alive',owned['child_alive'],False)
compare('child pid binding',child['pid'],owned['child_pid']);compare('child parent binding',child['parent_pid'],owned['parent_pid'])
for key,path in [('runtime_sha','amendment04/cl286_runtime.py'),('truth_sha','amendment04/cl286_truth.py'),('manifest_sha','amendment04/manifest.json'),('package_sha','amendment04_deploy.tar'),('freeze_sha','CODE_FREEZE_CL286_AMENDMENT_04.md'),('binding_sha','fixture_bindings.json'),('prepared_sha','PREPARED.json')]:compare(key,child[key],sha(case/path))
scope=case/'main_witness'/('CL822_SCOPE_%s.jsonl'%child['pid'])
events=[json.loads(s) for s in scope.read_text().splitlines()]
compare('recorded authentication manifest',any(Path(name)==case/'amendment04/manifest.json' for name,flags in events),True)
compare('forbidden opened names',[name for name,flags in events if name.lower().endswith(('.h5','.hdf5','.draft.json','.opened.json','.actual.json','.interrupted.json'))],[])
out=dict(comparisons=rows,comparison_count=len(rows),matches=sum(r['match'] for r in rows),
         parent_exit=load(R/'records/positive/EXIT.json'),owned=owned,child=child,trace=trace,new_files=added,
         cases_present=sorted(p.name for p in (R/'cases').iterdir()),
         missing_expected=['positive MAIN_MODULE_PASS/check_main.verify/negative','five later cases','complete RESULT.json','target entry and reviewed authorization'],
         interpretation='Saved partial witness readback only; not a rerun or complete acceptance')
with (R/'records/CLOSEOUT.json').open('x',encoding='utf8') as f:json.dump(out,f,indent=2)
print(json.dumps({k:out[k] for k in ('comparison_count','matches','parent_exit','cases_present','missing_expected')}))
