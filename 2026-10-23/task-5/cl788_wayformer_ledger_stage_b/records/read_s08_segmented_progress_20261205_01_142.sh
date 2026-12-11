#!/usr/bin/env bash
set -eu
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
exec /usr/bin/python3 -I -S -B - <<'PY'
from pathlib import Path
from hashlib import sha256
from datetime import datetime
import json,re
root=Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6');work=root/'seed_20261008';seven=root/'seed_20261007'
def read(p):return json.loads(p.read_bytes())
def sha(p):return sha256(p.read_bytes()).hexdigest()
def active(record):
    p=Path('/proc')/str(record['pid'])
    try:return [v.decode() for v in (p/'cmdline').read_bytes().split(b'\0') if v]==record['command'] and ('pid_start_ticks' not in record or (p/'stat').read_text().split(') ',1)[1].split()[19]==str(record['pid_start_ticks']))
    except FileNotFoundError:return False
assert sha(work/'S08_SEGMENTED_RELEASE.json')=='88b1d8cd65f3ebd72bd7f92d5aa7182e65ed3e5ba1c0f6352e20362d43a66aa5','08 release differs'
cfg=read(work/'S08_SEGMENTED_RELEASE.json')
for name,want in cfg['files'].items():assert sha(work/name)==want,'08 file differs: '+name
launch=read(work/'S08_SCOPE.launch.json');assert launch['release_sha256']==sha(work/'S08_SEGMENTED_RELEASE.json'),'08 launch differs'
records={}
for n in ('S08_SCOPE.terminal.json','S08_HANDOFF_STOP.json','initial.launch.json','initial.terminal.json','final_checkpoint.json','model_check.step.json','formal.step.json','model_check.gpu.before.json','formal.gpu.before.json','model_check.SHARED_PREFLIGHT.json','model_check.SHARED_GPU_ADMISSION.json','model_check.SHARED_EXECUTION.json','formal.SHARED_PREFLIGHT.json','formal.SHARED_GPU_ADMISSION.json','formal.SHARED_EXECUTION.json','S08_FORMAL_READY.json','DELIVERY.json'):
    p=work/n
    if p.is_file():records[n]=read(p)
weights={}
index=root.parent/'full01_20261130_s05/full/receive/INDEX.json';assert sha(index)=='7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d','cache index differs'
for row in read(index)['windows']:
    k=sum(s is not None for s in row['slot_ids'])-1;weights[row['window_id']]=1+k*(1+len(row['candidate_ids']))
def progress(d):
    ps=[p for p in d.glob('*.json') if re.fullmatch('[a-f0-9]{64}\.json',p.name) and p.with_suffix('.npz').is_file()]
    return dict(windows=len(ps),actions=sum(weights[p.stem] for p in ps),latest_commit=datetime.fromtimestamp(max(p.stat().st_mtime for p in ps)).astimezone().isoformat(timespec='milliseconds') if ps else None,complete=read(d/'COMPLETE.json') if (d/'COMPLETE.json').is_file() else None)
formal=progress(work/'formal')
for n in ('HEADER.json','INDEX.json'):
    p=work/'formal'/n
    if p.is_file():formal[n]=dict(path=str(p),sha256=sha(p),bytes=p.stat().st_size)
s7launch=read(seven/'S07_SCOPE.launch.json');cert=seven/'certificate_r7_a01';c7launch=read(cert/'launch.json')
result=dict(at=datetime.now().astimezone().isoformat(timespec='milliseconds'),seed=20261008,controller_launch=launch,controller_alive=active(launch),initial_alive=active(records['initial.launch.json']) if 'initial.launch.json' in records else None,
 formal=formal,required_windows=2915,required_actions=2563170,records=records,
 seed07=dict(controller_alive=active(s7launch),certificate_parent_alive=active(c7launch),certificate=progress(cert/'ledger'),terminal=read(seven/'S07_SCOPE.terminal.json') if (seven/'S07_SCOPE.terminal.json').is_file() else None))
print('CL788_S08_SEGMENTED_PROGRESS',json.dumps(result,sort_keys=True),flush=True)
for n in ('S08_SCOPE.stdout.txt','initial.runner.stdout.txt'):
    p=work/n
    if p.is_file():print('CL788_S08_STDOUT_TAIL',n,p.read_text(errors='replace')[-5000:],flush=True)
if 'S08_SCOPE.terminal.json' in records or records.get('initial.terminal.json',{}).get('status')=='stopped':
    for n in ('S08_SCOPE.stderr.txt','initial.runner.stderr.txt','model_check.stderr.txt','formal.stderr.txt'):
        p=work/n
        if p.is_file() and p.stat().st_size:print('CL788_S08_STOP_STDERR',n,p.read_text(errors='replace')[-15000:],flush=True)
PY
