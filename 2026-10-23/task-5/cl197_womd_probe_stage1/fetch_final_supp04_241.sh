nvidia-smi
set -eu
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
nice -n 19 python3 -B - <<'PY'
import pathlib,json,hashlib,base64,shutil,subprocess,datetime
p=pathlib.Path('/mnt/evo/thsxw/womd_probe/stage1')
assert (p/'DONE_run_shared').exists() or list(p.glob('STOP_*')),'Not a final collection point'
sha=lambda q:hashlib.sha256(q.read_bytes()).hexdigest()
def emit(name,data):print('AGGREGATE_FILE '+json.dumps(dict(name=name,sha256=hashlib.sha256(data).hexdigest(),base64=base64.b64encode(data).decode())))
names=['RUN_STATE.md','INPUT_SUMMARY.json','RUNTIME_BINDINGS.json','INPUT_PROCESS_ACCESS.jsonl','STORAGE_POLICY.json','SUPP04_DEPLOYMENT_AUDIT.json']
for seed in [20261007,20261008]:
    names+=['gate_%d.json'%seed,'summary_%d.json'%seed,'WOMD_TRUTH_ACCESS_%d.jsonl'%seed,
            'ledger_%d/SUMMARY.json'%seed,'scores_%d/SUMMARY.json'%seed]
names+=sorted(q.name for pat in ['DONE_*','STOP_*','LAUNCH_*.json'] for q in p.glob(pat))
for name in names:
    q=p/name
    if q.is_file():emit(name,q.read_bytes())
audit=dict(time=datetime.datetime.now().astimezone().isoformat(),free_bytes=shutil.disk_usage('/mnt/evo').free,
    stage1_du_bytes=int(subprocess.check_output(['du','-s','-B1',str(p)],text=True).split()[0]),
    runtime_hashes={name:sha(p/'code'/name) for name in json.loads((p/'RUNTIME_BINDINGS.json').read_text())},seeds={})
deploy=json.loads((p/'SUPP04_DEPLOYMENT_AUDIT.json').read_text())
audit['protected_artifacts_unchanged']={name:sha(p/name)==want for name,want in deploy['protected_artifact_hashes'].items()
    if not name.startswith('WOMD_TRUTH_ACCESS_')}
for seed in [20261007,20261008]:
    q=p/('WOMD_TRUTH_ACCESS_%d.jsonl'%seed)
    audit['seeds'][str(seed)]=dict(ledger_complete_chunks=len(list((p/('ledger_%d'%seed)/'w').glob('*.npz'))),
        score_complete_chunks=len(list((p/('scores_%d'%seed)/'w').glob('*.json'))),
        truth_access_records=len(q.read_text().splitlines()) if q.exists() else 0)
audit['processes']=[]
for q in p.glob('LAUNCH_*.json'):
    launch=json.loads(q.read_text());cmd=pathlib.Path('/proc/%d/cmdline'%launch['pid'])
    audit['processes'].append(dict(record=q.name,pid=launch['pid'],is_this_worker=cmd.exists() and b'/stage1/code/seed_worker.py' in cmd.read_bytes()))
audit['controllers']=[]
for q in p.glob('CONTROLLER_LOCK*'):
    pid=int(q.read_text().strip());cmd=pathlib.Path('/proc/%d/cmdline'%pid)
    audit['controllers'].append(dict(record=q.name,pid=pid,is_this_controller=cmd.exists() and b'/stage1/code/cl197_runtime.py' in cmd.read_bytes()))
if list(p.glob('STOP_*')):
    for q in p.glob('*_resume_*.log'):
        log=q.read_bytes();prefix=b'Traceback (most recent call last):'
        if prefix in log:emit('TRACEBACK_'+q.name+'.txt',log[log.index(prefix):])
emit('FINAL_AUDIT_SUPP04.json',(json.dumps(audit,indent=2,sort_keys=True)+'\n').encode())
PY
