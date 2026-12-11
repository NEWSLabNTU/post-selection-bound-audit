nvidia-smi
set -eu
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
nice -n 19 python3 -B - <<'PY'
import pathlib,json,hashlib,base64,datetime,shutil
p=pathlib.Path('/mnt/evo/thsxw/womd_probe/stage1')
assert (p/'STOP_inputs_shared').exists()
def h(q):return hashlib.sha256(q.read_bytes()).hexdigest()
def emit(name,data):
    print('STOP_EVIDENCE '+json.dumps(dict(name=name,sha256=hashlib.sha256(data).hexdigest(),base64=base64.b64encode(data).decode())))
log=(p/'inputs.log').read_text(errors='replace')
trace=log[log.rfind('Traceback (most recent call last):'):]
emit('inputs_traceback.txt',trace.encode())
for name in ['STOP_inputs_shared','RUN_STATE.md']:
    emit(name,(p/name).read_bytes())
rows=[json.loads(line) for line in (p/'cache/WINDOWS.jsonl').read_text().splitlines()]
counts=dict(complete_cache_windows=len(rows),native_bitwise_windows=0,writebacks_checked=0,
    failed_window_zero_based=len(rows),input_process_alive=pathlib.Path('/proc/1581847').exists(),
    done_inputs=(p/'DONE_inputs_shared').exists(),model_launch_files=len(list(p.glob('LAUNCH_*'))),
    future_access_log_files=len(list(p.glob('WOMD_TRUTH_ACCESS_*'))),free_bytes=shutil.disk_usage('/mnt/evo').free,
    collection_time=datetime.datetime.now().astimezone().isoformat(),
    prepare_inputs_sha256=h(p/'code/prepare_inputs.py'),cache_index_sha256=h(p/'cache/WINDOWS.jsonl'),
    complete_meta_hash_mismatches=0,complete_npz_hash_mismatches=0)
for row in rows:
    mpath=p/'cache'/row['meta_file'];npz=p/'cache'/row['npz_file']
    counts['complete_meta_hash_mismatches']+=h(mpath)!=row['meta_sha256']
    counts['complete_npz_hash_mismatches']+=h(npz)!=row['npz_sha256']
    meta=json.loads(mpath.read_text())
    counts['native_bitwise_windows']+=all(meta['t1'].values())
    counts['writebacks_checked']+=meta['n_occ']
bindings={}
for name in [
    '/mnt/evo/thsxw/womd_probe/stage0/windows.jsonl',
    '/home/thsxw/cl131/formal_s20261007/ckpt/epoch=100-b32f9d9371c094e85.ckpt',
    '/home/thsxw/cl131/formal_s20261008/ckpt/epoch=100-b64f61b32ff894cdf.ckpt']:
    bindings[name]=h(pathlib.Path(name))
counts['bindings']=bindings
emit('INPUT_STOP_SUMMARY.json',(json.dumps(counts,indent=2)+'\n').encode())
print('SUMMARY',json.dumps(counts))
print('TRACEBACK',trace)
PY
