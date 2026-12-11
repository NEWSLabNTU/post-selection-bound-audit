nvidia-smi
set -eu
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
nice -n 19 python3 -B - <<'PY'
import pathlib,json,hashlib,base64
p=pathlib.Path('/mnt/evo/thsxw/womd_probe/stage1')
assert (p/'DONE_run_shared').exists() or list(p.glob('STOP_*')),'Not a final collection point'
names=['RUN_STATE.md','INPUT_SUMMARY.json','RUNTIME_BINDINGS.json','INPUT_PROCESS_ACCESS.jsonl','STORAGE_POLICY.json']
for seed in [20261007,20261008]:
    names+=['gate_%d.json'%seed,'summary_%d.json'%seed,'LAUNCH_%d.json'%seed,
        'WOMD_TRUTH_ACCESS_%d.jsonl'%seed,'ledger_%d/SUMMARY.json'%seed]
    names+=['LAUNCH_%d_%s.json'%(seed,stage) for stage in ['gate','ledger','score','stats']]
names+=sorted(q.name for pat in ['DONE_*','STOP_*'] for q in p.glob(pat))
for name in names:
    q=p/name
    if not q.is_file():continue
    data=q.read_bytes()
    print('AGGREGATE_FILE '+json.dumps(dict(name=name,sha256=hashlib.sha256(data).hexdigest(),base64=base64.b64encode(data).decode())))
PY
