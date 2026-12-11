#!/usr/bin/env bash
set -eu
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
exec /usr/bin/python3 -I -S -B - <<'PY'
from pathlib import Path
from datetime import datetime
from hashlib import sha256
import json,re
root=Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6');work=root/'seed_20261007'
def read(p):return json.loads(p.read_bytes())
def sha(p):return sha256(p.read_bytes()).hexdigest()
def active(r):
    p=Path('/proc')/str(r['pid'])
    try:
        args=[v.decode() for v in (p/'cmdline').read_bytes().split(b'\0') if v]
        ticks=(p/'stat').read_text().split(') ',1)[1].split()[19]
        return args==r['command'] and ('pid_start_ticks' not in r or ticks==str(r['pid_start_ticks']))
    except FileNotFoundError:return False
launch=read(work/'S07_SCOPE.launch.json')
assert launch['seed']==20261007 and launch['scope_controller_sha256']==sha(work/'run_s07_missing_20261205.py')=='bd12392ae6bfbaf6afcd9f1ac74197d35b50921646a17798502abb30447ba47d','scope identity differs'
records={}
for n in ('S07_SCOPE.terminal.json','initial.launch.json','initial.terminal.json','final_checkpoint.json','model_check.step.json','formal.step.json','model_check.gpu.before.json','formal.gpu.before.json','S07_FORMAL_READY.json','DELIVERY.json'):
    p=work/n
    if p.is_file():records[n]=read(p)
for n in ('model_check.json','formal/HEADER.json','formal/INDEX.json','formal/COMPLETE.json'):
    p=work/n
    if p.is_file():
        records[n]=dict(path=str(p),sha256=sha(p),bytes=p.stat().st_size)
        if p.stat().st_size<20000:records[n]['record']=read(p)
formal=work/'formal';windows=[]
if formal.is_dir():windows=[p for p in formal.glob('*.json') if re.fullmatch('[a-f0-9]{64}\.json',p.name) and p.with_suffix('.npz').is_file()]
attempts=[]
for d in sorted(work.glob('certificate_r7_*')):
    r=dict(path=str(d),durable_windows=sum(1 for p in (d/'ledger').glob('*.json') if re.fullmatch('[a-f0-9]{64}\.json',p.name) and p.with_suffix('.npz').is_file()))
    for n in ('launch.json','terminal.json','CERTIFICATE_RESULT.json','SERIAL_AUDIT.json','access_check.json','compare/RECEIPT.json'):
        p=d/n
        if p.is_file():r[n]=read(p)
    attempts.append(r)
native=records.get('initial.launch.json');native_alive=active(native) if native else None
result=dict(at=datetime.now().astimezone().isoformat(timespec='milliseconds'),seed=20261007,controller_launch=launch,controller_alive=active(launch),initial_alive=native_alive,records=records,formal_durable_windows=len(windows),formal_total_windows=2915,latest_formal_commit=datetime.fromtimestamp(max(p.stat().st_mtime for p in windows)).astimezone().isoformat(timespec='milliseconds') if windows else None,certificate_attempts=attempts,seed08_directory_exists=(root/'seed_20261008').exists())
print('CL788_S07_SCOPE_PROGRESS',json.dumps(result,sort_keys=True),flush=True)
if 'S07_SCOPE.terminal.json' in records or 'initial.terminal.json' in records and records['initial.terminal.json']['status']!='completed':
    for n in ('S07_SCOPE.stderr.txt','initial.runner.stderr.txt','model_check.stderr.txt','formal.stderr.txt'):
        p=work/n
        if p.is_file() and p.stat().st_size:print('CL788_S07_STOP_STDERR',n,p.read_text(errors='replace')[-12000:],flush=True)
print('CL788_S07_SCOPE_STDOUT_TAIL',(work/'S07_SCOPE.stdout.txt').read_text(errors='replace')[-5000:],flush=True)
print('CL788_S07_INITIAL_STDOUT_TAIL',(work/'initial.runner.stdout.txt').read_text(errors='replace')[-5000:] if (work/'initial.runner.stdout.txt').is_file() else '',flush=True)
PY
