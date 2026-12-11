#!/usr/bin/env bash
set -eu
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
exec /usr/bin/python3 -I -S -B - <<'PY'
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path

stage=Path('/tmp3/thsxw_wf/cl807/s06_resume_memory_v5');attempt=stage/'attempt01'
raw=(stage/'CONTINUATION_S06_MIG_MEMORY_v5.json').read_bytes()
if sha256(raw).hexdigest()!='232c09b5b4be26bda3c55224098b473e39154f1a0d74331dba3060c5613265be':raise ValueError('new continuation differs')
cfg=json.loads(raw);launch=json.loads((attempt/'launch.json').read_bytes());started=datetime.fromisoformat(launch['at']).timestamp()
target=stage.parent/'production_s20261006_r1';part=target/'data_production/N1b_a0_S'
baseline=target/'records/MTR_BASELINE.json'
if sha256(baseline.read_bytes()).hexdigest()!=cfg['fixed_baseline_sha256']:raise ValueError('fixed baseline differs')
alive=False;proc=Path('/proc')/str(launch['pid'])
if proc.exists():
    try:
        alive=((proc/'stat').read_text().split(') ',1)[1].split()[19]==launch['pid_start_ticks'] and
          [s.decode() for s in (proc/'cmdline').read_bytes().split(b'\0') if s]==launch['command'])
    except FileNotFoundError:pass
pairs=[p for p in part.glob('*.json') if p.name not in ('HEADER.json','INDEX.json') and (part/(p.stem+'.npz')).is_file()]
old=[p for p in pairs if p.stat().st_mtime<started];new=[p for p in pairs if p.stat().st_mtime>=started]
first_new=None
if new:
    p=min(new,key=lambda p:p.stat().st_mtime);record=json.loads(p.read_bytes());shard=part/record['file']
    if sha256(shard.read_bytes()).hexdigest()!=record['sha256']:raise ValueError('new committed shard differs')
    first_new=dict(index=str(p),shard=str(shard),rows=len(record['meta']['keys']),bytes=record['bytes'],
        shard_sha256=record['sha256'],mtime=datetime.fromtimestamp(p.stat().st_mtime).astimezone().isoformat(timespec='milliseconds'))
op=attempt/'N1b_a0_S';details={}
for name in ('EXECUTION_STARTED.json','MIG_MEMORY_ADMISSION.json','EXECUTION_COMPLETED.json'):
    p=op/name
    if p.is_file():details[name]=json.loads(p.read_bytes())
stdout=(attempt/'stdout.txt').read_text(errors='replace');stderr=(attempt/'stderr.txt').read_text(errors='replace')
print('CL807_S06_MEMORY_RESUME_STDOUT',stdout[-15000:],flush=True)
if stderr:print('CL807_S06_MEMORY_RESUME_STDERR',stderr[-12000:],flush=True)
exitpath=attempt/'exit.txt'
result=dict(at=datetime.now().astimezone().isoformat(timespec='milliseconds'),attempt_directory=str(attempt),
    continuation_sha256=launch['continuation_sha256'],launcher_pid=launch['pid'],launcher_alive=alive,
    exit_code=int(exitpath.read_text()) if exitpath.is_file() else None,
    current_share='N1b_a0_S',committed_windows=len(pairs),required_positive_windows=1915,old_pairs_retained=len(old),
    new_pairs=len(new),first_new_pair=first_new,execution=details,
    original_nine_indices_present=all((target/'data_production'/name/'INDEX.json').is_file() for name in cfg['already_completed']),
    original_exit=(target.parent/'s06_production_r4/production_exec_01/exit.txt').read_text().strip(),
    original_failed_GPU_receipt_sha256=sha256((target/'records/N1b_a0_S.gpu.json').read_bytes()).hexdigest())
print('CL807_S06_MEMORY_RESUME_PROGRESS',json.dumps(result,sort_keys=True),flush=True)
PY
