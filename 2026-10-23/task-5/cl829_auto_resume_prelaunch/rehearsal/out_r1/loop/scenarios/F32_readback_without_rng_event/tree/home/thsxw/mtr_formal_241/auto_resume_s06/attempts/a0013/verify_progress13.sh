set -euo pipefail
/usr/bin/python3 -I -S -B - <<'CL829_CUDA_VERIFY'
import base64,hashlib,json,time
from datetime import datetime,timezone
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241');work=root/'fr13'
out=root/'runs/cl829-mtr-womd-s20261006-a0013';deadline=time.monotonic()+700
def read(p):return json.loads(p.read_bytes()) if p.is_file() else None
def lastrow(p):
    with p.open('rb') as f:f.seek(max(0,p.stat().st_size-8192));return json.loads(f.read().splitlines()[-1])
while True:
    failure=read(work/'s20261006/exit.json')
    if failure:raise RuntimeError('Recovery child exited; preserve and inspect: '+json.dumps(failure))
    paths=list((out/'runs').glob('*/step_log_rank0.jsonl'))
    if len(paths)==1 and paths[0].stat().st_size:
        step=lastrow(paths[0])
        if step['batch_idx']>=7:
            assert step['epoch']==34 and step['global_step']>=62735,step
            break
    if time.monotonic()>deadline:raise TimeoutError('No qualified resumed progress yet; retain native job and inspect startup')
    time.sleep(20)
run=paths[0].parent;record=read(run/'run_record.json');launch=read(work/'s20261006/launch.json')
events=[json.loads(l) for l in (run/'run_events.jsonl').read_bytes().splitlines()]
old=read(root/'evo_nas_cuda_recovery12/MTR_WOMD_S20261006_NAS.json')
assert record['values']['entry_code_sha256']==old['fields']['entry_code_sha256']['value']
assert record['binding_config_sha256']=='62db9531ad516569962af558c6aa42f1116d3b300ee781918c9e359822ffefcb'
assert record['config_file_sha256']==launch['config_sha256']=='d87aa4f0aadf17b191bb6d4912efa924dd597d86d2649a52f85a2e92a7c27d8d'
assert any(e.get('kind')=='rng_restored' and e['at_completed_epoch']==33 for e in events)
with paths[0].open('rb') as f:first=json.loads(f.readline())
assert first['epoch']==34 and first['global_step']==62733
proc=Path('/proc')/str(launch['pid']);fields=(proc/'stat').read_text().rsplit(')',1)[1].split()
assert fields[19]==str(launch['start_ticks'])
result={'observed_utc':datetime.now(timezone.utc).isoformat(),'launch':launch,'first_step':first,'last_step':step,
    'step_age_seconds':time.time()-paths[0].stat().st_mtime,'serial_launch':read(work/'serial_launch.json'),
    'serial_exit':read(work/'serial_exit.json'),'native_end':read(run/'run_end_record.json'),
    'all_entry_code_unchanged':True,'config_and_canonical_binding_equal':True,'native_process_state':fields[0],
    'process_io':(proc/'io').read_text(),'runtime_tmpdir':[v.decode().split('=',1)[1] for v in (proc/'environ').read_bytes().split(bytes([0])) if v.startswith(b'TMPDIR=')],'replica':record['values']['mtr']['replica'],
    'recovery_events':[e for e in events if e.get('kind') in ('parent_chain_verified','rng_restored') or e.get('kind','').startswith('nas_')],
    'later_seeds_launched':{str(seed):(work/('s'+str(seed))/'launch.json').is_file() for seed in (20261007,20261008)}}
print('CL829_CUDA_READBACK',json.dumps(result,sort_keys=True))
files=[]
for name,p in [('run_record.json',run/'run_record.json'),('serial_launch.json',work/'serial_launch.json')]:
    raw=p.read_bytes();files.append({'name':name,'path':str(p),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),'base64':base64.b64encode(raw).decode()})
print('CL829_CUDA_RUNTIME_FILES',json.dumps(files,sort_keys=True))
CL829_CUDA_VERIFY
date -Iseconds
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
vmstat 1 2
