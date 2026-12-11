set -u
date -Iseconds
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
/usr/bin/python3 -I -S -B - <<'CL829_POLL'
import json,time
from datetime import datetime,timezone
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241');work=root/'fr16';control=root/'nas_cuda_recovery16'
seed=20261007;nxt=20261008;prev=20261006;attempt='cl829-mtr-womd-s20261007-a0001'
def read(p):
    try:return json.loads(p.read_bytes()) if p.is_file() else None
    except Exception as e:return {'unreadable':repr(e)}
def alive(r):
    if not r or 'pid' not in r or 'start_ticks' not in r:return None
    try:
        f=(Path('/proc')/str(r['pid'])/'stat').read_text().rsplit(')',1)[1].split()
        return f[19]==str(r['start_ticks'])
    except (OSError,IndexError):return False
def lastrow(p):
    with p.open('rb') as f:f.seek(max(0,p.stat().st_size-16384));lines=f.read().splitlines()
    for raw in reversed(lines):
        try:return json.loads(raw)
        except ValueError:continue
    return {}
def lastline(p):
    if not p.is_file():return None
    with p.open('rb') as f:f.seek(max(0,p.stat().st_size-4096));lines=f.read().splitlines()
    return lines[-1].decode('utf-8','replace')[:300] if lines else ''
out={'observed_utc':datetime.now(timezone.utc).isoformat(),'attempt':attempt,'work':str(work),'seed':seed}
serial=read(work/'serial_launch.json');child=read(work/('s%d/launch.json'%seed))
out['serial_launch_present']=serial is not None;out['child_launch_present']=child is not None
out['serial_exit']=read(work/'serial_exit.json');out['child_exit']=read(work/('s%d/exit.json'%seed))
out['driver_alive']=alive(serial);out['child_alive']=alive(child)
out['prev_seed_exit']=read(work/('s%d/exit.json'%prev));out['prev_seed_complete']=(work/('s%d/seed_complete.json'%prev)).is_file()
out['next_seed_launched']=(work/('s%d/launch.json'%nxt)).is_file()
out['driver_last_line']=lastline(control/'serial_stdout.txt')
if isinstance(child,dict) and child.get('observed_utc'):
    out['child_launch_age_s']=int(time.time()-datetime.fromisoformat(child['observed_utc']).timestamp())
runs=list((root/'runs'/attempt/'runs').glob('*/step_log_rank0.jsonl'))
out['step_logs']=len(runs)
if len(runs)==1:
    last=lastrow(runs[0])
    out['last_step']={k:last.get(k) for k in ('epoch','batch_idx','global_step')};out['step_age_s']=int(time.time()-runs[0].stat().st_mtime)
lin=root/'runs'/attempt/'RUN_LINEAGE.jsonl'
if lin.is_file():
    last=lastrow(lin);out['lineage_last']={k:last.get(k) for k in ('kind','epoch','global_step')}
print('CL829_POLL',json.dumps(out,sort_keys=True,default=str),flush=True)
CL829_POLL
echo CL829_POLL_END
