set -euo pipefail
date -Iseconds
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
vmstat 1 2
/usr/bin/python3 -I -S -B - <<'CL829_DISK_TIMING'
import json,statistics,subprocess
from datetime import datetime,timezone
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241')
run=root/'runs/cl829-mtr-womd-s20261006-a0001/runs/b7e5a1cd197f4354bc32b67d9f6978ff'
config=root/'formal_preparation_20261202/final/MTR_WOMD_S20261006_FINAL.json'
values=json.loads(config.read_bytes())['fields']
paths=[Path(values['train_roots']['value'][0]['h5_dir'])/'0.h5',Path(values['output_dir']['value'])]
mounts=[]
for path in paths:
    resolved=path.resolve(strict=True)
    result=json.loads(subprocess.check_output(['findmnt','-J','-T',str(resolved),'-o','TARGET,SOURCE,FSTYPE']))
    item={'configured_path':str(path),'resolved_path':str(resolved),'mount':result}
    source=result['filesystems'][0]['source'].split('[')[0]
    if source.startswith('/dev/'):
        got=subprocess.run(['lsblk','-J','-s','-o','NAME,TYPE,MODEL,SIZE,ROTA,TRAN,MOUNTPOINTS',source],capture_output=True,text=True)
        item['device_inventory']={'returncode':got.returncode,'stdout':got.stdout,'stderr':got.stderr}
    mounts.append(item)
timing=[]
with (run/'timing_rank0.jsonl').open('r') as stream:
    for line in stream:
        if line.endswith('\n'):
            timing.append(json.loads(line))
steps=[]
with (run/'step_log_rank0.jsonl').open('r') as stream:
    for line in stream:
        if line.endswith('\n'):
            steps.append(json.loads(line))
def summarize(rows):
    totals={name:sum(row[name] for row in rows) for name in ('batch_s','before_batch_s')}
    return {'microbatches':len(rows),'first':rows[0] if rows else None,'last':rows[-1] if rows else None,
            'seconds_sum':totals,
            'seconds_mean':{name:statistics.mean(row[name] for row in rows) for name in totals},
            'seconds_median':{name:statistics.median(row[name] for row in rows) for name in totals}}
print('CL829_DISK_TIMING',json.dumps({'observed_utc':datetime.now(timezone.utc).isoformat(),
      'mounts':mounts,'timing_all':summarize(timing),'timing_last_100':summarize(timing[-100:]),
      'last_step':steps[-1] if steps else None,'training_pid':1352964,
      'training_process_io':Path('/proc/1352964/io').read_text()},sort_keys=True))
CL829_DISK_TIMING
