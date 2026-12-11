set -u
# Read-only poll of MTR WOMD seed 08 on 241 (12-11, r1). Follows the newest f08a000N work folder, so an attempt
# started by the extra watcher is picked up without a new script. Keys match judge_poll_r3.py. No writes, no signals.
date -Iseconds
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
/usr/bin/python3 -I -S -B - <<'CL829_POLL'
import json,time,re
from datetime import datetime,timezone
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241');seed=20261008
def read(p):
    try:return json.loads(p.read_bytes()) if p.is_file() else None
    except Exception as e:return {'unreadable':repr(e)}
def alive(r):
    if not isinstance(r,dict) or 'pid' not in r or 'start_ticks' not in r:return None
    try:
        f=(Path('/proc')/str(r['pid'])/'stat').read_text().rsplit(')',1)[1].split()
        return f[0]!='Z' and f[19]==str(r['start_ticks'])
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
works=sorted((w for w in root.glob('f08a[0-9][0-9][0-9][0-9]') if (w/'serial_launch.json').is_file()),key=lambda w:int(w.name[4:]))
work=works[-1];n=int(work.name[4:]);attempt='cl829-mtr-womd-s20261008-a%04d'%n;control=root/('nas_s08_a%04d'%n)
out={'observed_utc':datetime.now(timezone.utc).isoformat(),'attempt':attempt,'work':str(work),'seed':seed,'works':[w.name for w in works]}
serial=read(work/'serial_launch.json');child=read(work/('s%d/launch.json'%seed))
out['serial_launch_present']=serial is not None;out['child_launch_present']=child is not None
out['serial_exit']=read(work/'serial_exit.json');out['child_exit']=read(work/('s%d/exit.json'%seed))
out['seed_complete']=(work/('s%d/seed_complete.json'%seed)).is_file()
out['driver_alive']=alive(serial);out['child_alive']=alive(child)
out['prev_seed_complete']=None;out['next_seed_launched']=False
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
out['extra_claim_present']=(root/'nas_s08_a0002'/'once_s08_extra.claim').is_file()
out['extra_watch_last']=lastline(root/'nas_s08_a0002'/'s08_extra_watch.log')
print('CL829_POLL',json.dumps(out,sort_keys=True,default=str),flush=True)
CL829_POLL
echo CL829_POLL_END
