set -u
# CL829 WOMD 241 (template r1, 2026-12-07 21:1x): read-only readback after a seed-07/08 attempt stopped.
# Filled by make_s0708_probe.py: f704 (driver work root), 20261007, cl829-mtr-womd-s20261007-a0004 (failed attempt id).
# Reads records only; no writes, no signals, nothing restarted.
date -Iseconds
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
vmstat 1 2
uptime
df -B1 /home/thsxw/mtr_formal_241
/usr/bin/python3 -I -S -B - <<'CL829_S0708_PROBE'
import json,os
from datetime import datetime,timezone
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241');work=root/'f704';seed=20261007;attempt='cl829-mtr-womd-s20261007-a0004'
out_dir=root/'runs'/attempt
def read(p):
    try:return json.loads(p.read_bytes()) if p.is_file() else None
    except Exception as e:return {'unreadable':repr(e)}
def rows(p):
    if not p.is_file():return None
    r=[]
    for l in p.read_bytes().splitlines():
        try:r.append(json.loads(l))
        except ValueError:r.append({'unparsed':l[:200].decode('utf8','replace')})
    return r
def alive(r):
    if not isinstance(r,dict) or 'pid' not in r or 'start_ticks' not in r:return None
    try:
        f=(Path('/proc')/str(r['pid'])/'stat').read_text().rsplit(')',1)[1].split()
        return f[19]==str(r['start_ticks'])
    except (OSError,IndexError):return False
res={'observed_utc':datetime.now(timezone.utc).isoformat(),'work':str(work),'seed':seed,'attempt':attempt,
     'boot_id':Path('/proc/sys/kernel/random/boot_id').read_text().strip()}
sd=work/('s%d'%seed)
for name in ('admission.json','launch.json','exit.json','seed_complete.json'):res[name]=read(sd/name)
res['serial_launch']=read(work/'serial_launch.json');res['serial_exit']=read(work/'serial_exit.json')
res['driver_alive']=alive(res['serial_launch']);res['child_alive']=alive(res['launch.json'])
res['other_seed_dirs']=sorted(p.name for p in work.iterdir() if p.is_dir()) if work.is_dir() else None
runs=sorted(p.name for p in (out_dir/'runs').iterdir()) if (out_dir/'runs').is_dir() else []
res['native_runs']=runs
if len(runs)==1:
    run=out_dir/'runs'/runs[0]
    ev=rows(run/'run_events.jsonl') or []
    res['run_failed']=[e for e in ev if e.get('kind')=='run_failed']
    res['event_kinds']=[e.get('kind') for e in ev]
    res['nas_archive_complete']=[{k:e.get(k) for k in ('checkpoint','attempts','source_bytes','checkpoint_replica')} for e in ev if e.get('kind')=='nas_archive_complete']
    steps=run/'step_log_rank0.jsonl'
    if steps.is_file() and steps.stat().st_size:
        with steps.open('rb') as f:first=json.loads(f.readline())
        with steps.open('rb') as f:f.seek(max(0,steps.stat().st_size-8192));last=json.loads(f.read().splitlines()[-1])
        res['first_step']={k:first.get(k) for k in ('epoch','batch_idx','global_step')};res['last_step']={k:last.get(k) for k in ('epoch','batch_idx','global_step')}
    else:res['first_step']=res['last_step']=None
    res['run_end_record']=read(run/'run_end_record.json')
lin=rows(out_dir/'RUN_LINEAGE.jsonl')
res['lineage_rows']=None if lin is None else len(lin)
res['lineage_checkpoints']=None if lin is None else [{k:r.get(k) for k in ('epoch','global_step','checkpoint_path','checkpoint_sha256','run_id','root_id','branch_id')} for r in lin if r.get('kind')=='checkpoint_complete']
ck=out_dir/'checkpoints'
res['checkpoint_files']=sorted(p.name for p in ck.iterdir()) if ck.is_dir() else None
err=sd/'stderr.txt'
res['stderr_tail']=err.read_bytes()[-3000:].decode('utf8','replace') if err.is_file() else None
print('CL829_S0708_PROBE',json.dumps(res,sort_keys=True,default=str))
CL829_S0708_PROBE
echo CL829_S0708_PROBE_END
