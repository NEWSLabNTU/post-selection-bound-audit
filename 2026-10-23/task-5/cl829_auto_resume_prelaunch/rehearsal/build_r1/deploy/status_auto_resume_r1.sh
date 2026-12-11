set -u
# CL829 auto-resume: read-only status (supervisor state, live pointer, current attempt progress). No writes.
date -Iseconds
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
vmstat 1 2
/usr/bin/python3 -I -S -B - <<'CL829_AUTO_STATUS'
import json,time
from datetime import datetime,timezone
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241');state=root/'auto_resume_s06'
def read(p):return json.loads(p.read_bytes()) if p.is_file() else None
def alive(r):
    if not r:return None
    try:
        f=(Path('/proc')/str(r['pid'])/'stat').read_text().rsplit(')',1)[1].split()
        return f[19]==str(r['start_ticks'])
    except OSError:return False
out={'observed_utc':datetime.now(timezone.utc).isoformat(),'state_exists':state.is_dir()}
if state.is_dir():
    hb=state/'heartbeat.json'
    out.update(current=read(state/'CURRENT.json'),heartbeat=read(hb),heartbeat_age_s=time.time()-hb.stat().st_mtime if hb.is_file() else None,
        stopped=read(state/'STOPPED.json'),lock=read(state/'lock.json'),
        log_tail=[json.loads(l) for l in (state/'log.jsonl').read_bytes().splitlines()[-30:]] if (state/'log.jsonl').is_file() else [],
        records=sorted(p.name for p in (state/'records').glob('*.json')))
    out['supervisor_alive']=alive(out['lock'])
    cur=out['current'] or read(state/'INIT.json')['pointer']
    work=Path(cur['server_work_root']);attempt=cur['active_attempt']
    serial=read(work/'serial_launch.json');child=read(work/'s20261006/launch.json')
    item={'attempt':attempt,'serial_exit':read(work/'serial_exit.json'),'child_exit':read(work/'s20261006/exit.json'),
        'driver_alive':alive(serial),'child_alive':alive(child)}
    runs=list((root/'runs'/attempt/'runs').glob('*/step_log_rank0.jsonl'))
    if len(runs)==1:
        with runs[0].open('rb') as f:f.seek(max(0,runs[0].stat().st_size-8192));last=json.loads(f.read().splitlines()[-1])
        item.update(last_step={k:last[k] for k in ('epoch','batch_idx','global_step')},step_age_s=time.time()-runs[0].stat().st_mtime)
    out['progress']=item
print('CL829_AUTO_STATUS',json.dumps(out,sort_keys=True,default=str),flush=True)
CL829_AUTO_STATUS
echo CL829_AUTO_STATUS_END
