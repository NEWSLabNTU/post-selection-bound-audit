#!/usr/bin/env bash
set -eu
root='/tmp3/thsxw_wf/cl807/r4_scopefix_a03'
wave='46b3ad57e28ae9006cc328195465a5c5ebeda946e75d6938bf5c65d23afa3f7c'
entry_sha='41dddca1cc74eca8e116aa0bfa19a36c2c4fe6e54bcbb756746e37c019c5bc32'
entry="$root/bundle/cl807_wayformer_noise_production/code/run_cl807_r2.py"
trace="$root/records/gpu_chain_01"
printf '%s  %s\n' "$wave" "$root/WAVE.json" "$entry_sha" "$entry" | sha256sum -c
nvidia-smi -L
nvidia-smi --query-gpu=uuid,memory.free --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
/usr/bin/python3 -I -S -B - <<'CL807_PREFLIGHT'
from datetime import datetime
from hashlib import sha256
import json
import os
from pathlib import Path
from shutil import disk_usage

base=Path('/tmp3/thsxw_wf')
root=base/'cl807/r4_scopefix_a03'
cert=base/'cl788/full02_20261130_r6/seed_20261006/certificate_r7_a02'
read=lambda p:json.loads(p.read_bytes())
runs=read(base/'formal_v3_2/daemon_state.json')['runs']
third=runs['formal-s20261008-v1']
if (third['state'],(third.get('result') or {}).get('completed_epochs'))!=('finished',150) or any(r['state']=='running' for r in runs.values()):
    raise ValueError('registered training preconditions differ')
terminal,audit,comparison,access=[read(cert/p) for p in ('terminal.json','SERIAL_AUDIT.json','compare/RECEIPT.json','access_check.json')]
if (terminal['status'],terminal['seed'],audit['all_identical'],len(audit['windows']),comparison['status'],access['status'],access['comparison'])!=('completed',20261006,True,4,'ready','settled','include'):
    raise ValueError('CL788 certificate preconditions differ')
adoption=root/'records/CPU_RECEIPT_ADOPTION.json'
if sha256(adoption.read_bytes()).hexdigest()!='161d58e085ea5d41c177fdb0159d947a6f91fa19033495278efbd3607a755280':
    raise ValueError('CPU adoption receipt differs')
cpu=read(adoption)
if cpu['status']!='pass' or len(cpu['receipts'])!=18:
    raise ValueError('CPU receipt set differs')
for row in cpu['receipts']:
    if sha256(Path(row['target']).read_bytes()).hexdigest()!=row['target_sha256']:
        raise ValueError('rebound CPU gate bytes differ')
if disk_usage(root).free<10**12 or (root/'records/gpu_chain_01').exists():
    raise ValueError('space or trace precondition differs')
info=dict(at=datetime.now().astimezone().isoformat(timespec='milliseconds'),third_finished_epochs=150,
    other_registered_running=0,certificate='completed',serial_audit_identical=True,comparison='ready',access='settled',
    cpu_adoption_sha256=sha256(adoption.read_bytes()).hexdigest(),cpu_gates=18,disk_free=disk_usage(root).free,
    entry_sha256='41dddca1cc74eca8e116aa0bfa19a36c2c4fe6e54bcbb756746e37c019c5bc32',
    wave_sha256='46b3ad57e28ae9006cc328195465a5c5ebeda946e75d6938bf5c65d23afa3f7c',phases=['zero','rehearsal','access'])
raw=json.dumps(info,sort_keys=True,separators=(',',':')).encode()+b'\n'
with (root/'records/scopefix_preflight.json').open('xb') as f:
    f.write(raw)
    f.flush()
    os.fsync(f.fileno())
print('CL807_SCOPEFIX_PREFLIGHT',json.dumps(info,sort_keys=True),flush=True)
CL807_PREFLIGHT
mkdir "$trace"
export CUDA_VISIBLE_DEVICES='MIG-1f985427-c4d5-5325-8248-9d6294931ce8'
export CUBLAS_WORKSPACE_CONFIG=':4096:8' CUDA_DEVICE_ORDER='PCI_BUS_ID' PYTHONHASHSEED='20261006' PYTHONBREAKPOINT='0'
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1
export TMPDIR="$root/tmp" TEMP="$root/tmp" TMP="$root/tmp"
export XDG_CACHE_HOME="$root/cache" TORCH_HOME="$root/cache/torch" MPLCONFIGDIR="$root/cache/matplotlib" CUDA_CACHE_PATH="$root/cache/cuda"
export PYTHONPATH="$root/bundle/cl471_wayformer_training/cl787_stage_a:$root/bundle/cl788_wayformer_ledger_stage_b/code"
cd "$trace"
nohup /usr/bin/bash --noprofile --norc -c '
    for phase in zero rehearsal access; do
        printf "CL807_CHAIN_PHASE_START %s\n" "$phase"
        /home/thsxw/cl464/venv310/bin/python -B "$1" "$2" "$3" "$phase"
        rc=$?
        printf "%s\n" "$rc" > "$4/${phase}_exit.txt"
        if test "$rc" -ne 0; then
            printf "%s\n" "$phase" > "$4/failed_phase.txt"
            printf "%s\n" "$rc" > "$4/exit.txt"
            exit "$rc"
        fi
        printf "CL807_CHAIN_PHASE_DONE %s\n" "$phase"
    done
    printf "0\n" > "$4/exit.txt"
' cl807_scopefix "$entry" "$root" "$wave" "$trace" </dev/null > "$trace/stdout.txt" 2> "$trace/stderr.txt" &
pid=$!
printf '%s\n' "$pid" > "$trace/pid.txt"
/usr/bin/python3 -I -S -B - "$pid" "$entry" "$root" "$wave" "$trace" <<'CL807_LAUNCH'
from datetime import datetime
from hashlib import sha256
import json
import os
from pathlib import Path
import sys
pid,entry,root,wave,trace=sys.argv[1:]
doc=dict(pid=int(pid),at=datetime.now().astimezone().isoformat(timespec='milliseconds'),entry=entry,
    entry_sha256=sha256(Path(entry).read_bytes()).hexdigest(),work=root,wave_sha256=wave,
    manifest_sha256=sha256((Path(root)/'BUNDLE_SHA256.txt').read_bytes()).hexdigest(),
    phases=['zero','rehearsal','access'],child_command=['/home/thsxw/cl464/venv310/bin/python','-B',entry,root,wave],
    stop_on_first_failure=True,production_positive_authorized=False)
raw=json.dumps(doc,sort_keys=True,separators=(',',':')).encode()+b'\n'
with (Path(trace)/'launch.json').open('xb') as f:
    f.write(raw)
    f.flush()
    os.fsync(f.fileno())
print('CL807_SCOPEFIX_CHAIN_STARTED',json.dumps(doc,sort_keys=True),flush=True)
CL807_LAUNCH
