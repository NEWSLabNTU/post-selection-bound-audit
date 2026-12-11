set -euo pipefail
date -Iseconds
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
vmstat 1 2
/usr/bin/python3 -I -S -B - <<'CL829_QUICK_PROGRESS'
import json,os,time
from datetime import datetime,timezone
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241')
work=root/'formal_training_nas_retry_20261205'
def read(p):return json.loads(p.read_bytes()) if p.is_file() else None
def tail(p,n=16000):
    if not p.is_file():return None
    with p.open('rb') as f:f.seek(max(0,p.stat().st_size-n));raw=f.read()
    return raw.decode('utf8','replace')
def proc(record):
    if not record:return None
    p=Path('/proc')/str(record['pid'])
    try:
        fields=(p/'stat').read_text().rsplit(')',1)[1].split()
        return {'pid':record['pid'],'same_start_ticks':fields[19]==str(record['start_ticks']),
            'state':fields[0],'wchan':(p/'wchan').read_text().strip(),'io':(p/'io').read_text(),
            'status':[x for x in (p/'status').read_text().splitlines() if x.startswith(('VmRSS:','Threads:','State:'))]}
    except (OSError,ProcessLookupError):return {'pid':record['pid'],'present':False}
def snapshot():
    now=time.time();result={'observed_utc':datetime.now(timezone.utc).isoformat(),'serial_exit':read(work/'serial_exit.json'),
        'serial_process':proc(read(work/'serial_launch.json')),'seeds':[]}
    for seed,attempt in ((20261006,'a0006'),(20261007,'a0001'),(20261008,'a0001')):
        w=work/('s'+str(seed));out=root/'runs'/f'cl829-mtr-womd-s{seed}-{attempt}'
        launch=read(w/'launch.json');item={'seed':seed,'launched':launch is not None,'process':proc(launch),'exit':read(w/'exit.json')}
        runs=list((out/'runs').glob('*')) if (out/'runs').is_dir() else []
        if len(runs)==1:
            run=runs[0];steps=run/'step_log_rank0.jsonl';raw=tail(steps)
            item.update(last_step=json.loads(raw.splitlines()[-1]) if raw else None,
                step_age_seconds=now-steps.stat().st_mtime if steps.is_file() else None,
                recent_events=tail(run/'run_events.jsonl'),end_record=read(run/'run_end_record.json'))
        item.update(stdout_tail=tail(w/'stdout.txt',4000),stderr_tail=tail(w/'stderr.txt',7000))
        lineage=out/'RUN_LINEAGE.jsonl'
        item['lineage']=[json.loads(line) for line in lineage.read_bytes().splitlines()] if lineage.is_file() else []
        item['local_checkpoints']=[{'name':p.name,'bytes':p.stat().st_size,'age_seconds':now-p.stat().st_mtime} for p in sorted((out/'checkpoints').glob('*'))] if (out/'checkpoints').is_dir() else []
        result['seeds'].append(item)
    return result
print('CL829_QUICK_SAMPLE_1',json.dumps(snapshot(),sort_keys=True),flush=True)
time.sleep(20)
print('CL829_QUICK_SAMPLE_2',json.dumps(snapshot(),sort_keys=True),flush=True)
CL829_QUICK_PROGRESS
