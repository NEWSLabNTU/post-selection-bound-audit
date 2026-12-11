"""Apply the owner's record-only MTR excess ruling to the NAS production candidate."""
import ast,difflib,json
from hashlib import sha256
from pathlib import Path

task=Path(__file__).resolve().parents[1]
def read(name,want):
    raw=(task/name).read_bytes()
    if sha256(raw).hexdigest()!=want:raise ValueError('reviewed input differs: '+name)
    return raw.decode()
def save(name,text):
    p=task/name
    with p.open('x',encoding='utf-8',newline='\n') as f:f.write(text)
    print(name,sha256(p.read_bytes()).hexdigest())
old=read('code/cl807_mtr_control_r1.py','d914f2503f6d48eacd819c6ef38ae38e56afa4e39cf8408c884a89e8263c8ab0')
s=old.replace('Bind the existing 60-step/1.10 interference guard to the live MTR attempt.',
    'Preserve MTR comparison and timing; excess alone is record-only for CL807 seed 06.')
s=s.replace("SOURCE.parent/'s06_admission_prep'","SOURCE.parent/'s06_production_r4'")
s=s.replace("if doc['schema']!='cl807-mtr-training-watch-v1':", "if (doc['schema']!='cl807-mtr-training-watch-v1' or doc.get('cl807_seed')!=20261006\n"
    "        or doc.get('excess_action')!='record_only'):")
s=s.replace("    if exceeded:raise ValueError('registered MTR 10% interference guard exceeded during admission probe')\n",'')
s=s.replace("threshold=k['EXCESS_RATIO'],GPU_forward_calls=0)","threshold=k['EXCESS_RATIO'],excess_action='record_only',GPU_forward_calls=0)")
s=s.replace('@contextmanager\ndef gpu_context',
    "def record_only_observer(original_observed,verify_identity):\n"
    "    def observed():\n"
    "        verify_identity()\n"
    "        original_observed() # keeps original ratio and guard_exceeded in samples\n"
    "        return False # threshold excess is not an abort decision for this 06 run\n"
    "    return observed\n\n@contextmanager\ndef gpu_context")
s=s.replace("        def observed():\n            identity(doc,False)\n            return original_observed()\n        monitor.observed=observed\n",
    "        monitor.observed=record_only_observer(original_observed,lambda:identity(doc,False))\n")
s=s.replace("        if exceeded:raise ValueError('MTR baseline exceeded before model load')\n",'')
s=s.replace("baseline=base,interval=interval,ratio=ratio,protected_pid=doc['pid'],run_id=doc['run_id']))",
    "baseline=base,interval=interval,ratio=ratio,guard_exceeded=exceeded,\n"
    "            threshold=kernels()['EXCESS_RATIO'],excess_action='record_only',\n"
    "            ruling_source_sha256=doc['ruling_source_sha256'],protected_pid=doc['pid'],run_id=doc['run_id']))")
assert s!=old and 'if exceeded:raise' not in s and 'return original_observed()' not in s
save('code/cl807_mtr_record_r4.py',s)
save('records/MTR_CONTROL_R1_TO_RECORD_R4.diff',''.join(difflib.unified_diff(old.splitlines(True),s.splitlines(True),fromfile='cl807_mtr_control_r1.py',tofile='cl807_mtr_record_r4.py')))
oldentry=read('code/run_cl807_production_nas_r3.py','07e312a884b2d03f65f1dacaa4e26d0569560f6434ca1698b442962bbf8ac9dc')
entry=oldentry.replace('cl807_mtr_control_r1.py','cl807_mtr_record_r4.py').replace('import cl807_mtr_control_r1 as control','import cl807_mtr_record_r4 as control')
entry=entry.replace("    target=Path(doc['destination'])", "    if doc.get('mtr_excess_action')!='record_only':raise ValueError('06 MTR record-only ruling is not bound')\n    target=Path(doc['destination'])")
entry=entry.replace("    if args.op=='parent':\n        if not target.exists():", "    event('CL807_PRODUCTION_ENTRY',dict(operation=args.op,pid=os.getpid(),entry_sha256=executable_sha,\n"
    "        release_sha256=args.release_sha,training_control_sha256=control_spec['module_sha256'],\n"
    "        protected_training_binding_sha256=control_spec['binding_sha256'],mtr_excess_action=doc['mtr_excess_action'],\n"
    "        history_cache_path=str(run.cache_path),destination=str(target),seed=20261006))\n"
    "    if args.op=='parent':\n        if not target.exists():")
def worker(text):return next(n for n in ast.walk(ast.parse(text)) if isinstance(n,ast.FunctionDef) and n.name=='share_worker')
assert ast.dump(worker(entry))==ast.dump(worker(oldentry))
save('code/run_cl807_production_nas_r4.py',entry)
save('records/NAS_ENTRY_R3_TO_RECORD_R4.diff',''.join(difflib.unified_diff(oldentry.splitlines(True),entry.splitlines(True),fromfile='run_cl807_production_nas_r3.py',tofile='run_cl807_production_nas_r4.py')))
doc=json.loads(read('MTR_WATCH_BINDING_S06_r2.json','619ee3b0c2f68121bc756e53e2241444b52cfa55a28a3c69369579e795719614'))
doc.update(cl807_seed=20261006,excess_action='record_only',ruling_source_sha256='f897c318cca24216fb9f357d9a8716425ce3fdfbfb3062ab24a9433e2a2117d0',
    baseline_policy='Keep the existing fresh 60-step parent capture, fixed across shares/resumes, source identity, offsets, batch_s median, 2-second polling and 1.10 comparison. At admission and runtime, excess alone is recorded and cannot reject or abort CL807 seed 20261006. Other existing identity/freshness and scientific constraints remain.')
save('MTR_WATCH_BINDING_S06_RECORD_r4.json',json.dumps(doc,sort_keys=True,indent=2)+'\n')
print('CL807_R4_DERIVATION_PASS unchanged_numerical_worker_AST=true old_files_preserved=true')
