nvidia-smi
set -eu
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
python3 -B - <<'PY'
import pathlib,json,hashlib,base64,collections,shutil,subprocess,datetime
p=pathlib.Path('/mnt/evo/thsxw/womd_probe/stage1')
assert (p/'STOP_worker_20261007').exists()
def sha(q):return hashlib.sha256(q.read_bytes()).hexdigest()
def emit(name,data):
    print('AGGREGATE_FILE '+json.dumps(dict(name=name,sha256=hashlib.sha256(data).hexdigest(),base64=base64.b64encode(data).decode())))
audit=dict(time=datetime.datetime.now().astimezone().isoformat(),free_bytes=shutil.disk_usage('/mnt/evo').free,
    stage1_du_bytes=int(subprocess.check_output(['du','-s','-B1',str(p)],text=True).split()[0]),
    runtime_hashes={name:sha(p/'code'/name) for name in json.loads((p/'RUNTIME_BINDINGS.json').read_text())},seeds={})
for seed in [20261007,20261008]:
    q=p/('WOMD_TRUTH_ACCESS_%d.jsonl'%seed)
    audit['seeds'][str(seed)]=dict(ledger_complete_chunks=len(list((p/('ledger_%d'%seed)/'w').glob('*.npz'))),
        score_complete_chunks=len(list((p/('scores_%d'%seed)/'w').glob('*.json'))),
        truth_access_records=len(q.read_text().splitlines()) if q.exists() else 0)
groups=collections.Counter()
q=p/'EXCLUDED_INPUT_WINDOWS.jsonl'
for line in q.read_text().splitlines():
    obj=json.loads(line);obj.pop('window_index',None);groups[json.dumps(obj,sort_keys=True)]+=1
audit['exclusions']=[dict(detail=json.loads(key),count=count) for key,count in groups.items()]
audit['exclusion_log_sha256']=sha(q)
audit['processes']=[]
for q in p.glob('LAUNCH_*.json'):
    launch=json.loads(q.read_text());cmd=pathlib.Path('/proc/%d/cmdline'%launch['pid'])
    audit['processes'].append(dict(record=q.name,pid=launch['pid'],is_this_worker=cmd.exists() and b'/stage1/code/seed_worker.py' in cmd.read_bytes()))
pid=int((p/'CONTROLLER_LOCK').read_text().strip());cmd=pathlib.Path('/proc/%d/cmdline'%pid)
audit['controller']=dict(pid=pid,is_this_controller=cmd.exists() and b'/stage1/code/cl197_runtime.py' in cmd.read_bytes())
log=(p/'seed_20261007_score.log').read_bytes();start=log.index(b'Traceback (most recent call last):')
emit('STOP03_SCORE_TRACEBACK.txt',log[start:])
emit('STOP03_AUDIT.json',(json.dumps(audit,indent=2,sort_keys=True)+'\n').encode())
PY
