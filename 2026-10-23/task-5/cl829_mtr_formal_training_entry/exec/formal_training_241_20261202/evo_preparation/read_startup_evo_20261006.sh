set -euo pipefail
date -Iseconds
nvidia-smi --query-gpu=index,uuid,pci.bus_id,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
vmstat 1 2
/usr/bin/python3 -I -S -B - <<'CL829_STARTUP_READBACK'
import base64,hashlib,json,os,shutil
from datetime import datetime,timezone
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241')
work=root/'formal_training_evo_20261202/s20261006'
output=root/'runs/cl829-mtr-womd-s20261006-a0002'
run=output/'runs/ce4b35368e6840d9924353fbc17e76af'
names={'run_record.json':run/'run_record.json',
       'launch.json':work/'launch.json',
       'run.sh':work/'run.sh',
       'MTR_WOMD_S20261006_EVO_CANDIDATE.json':root/'evo_preparation_20261202/MTR_WOMD_S20261006_EVO_CANDIDATE.json',
       'run_events.jsonl':run/'run_events.jsonl',
       'TARGET_PARSE_RECEIPT.json':root/'evo_preparation_20261202/TARGET_PARSE_RECEIPT.json',
       'stderr.txt':work/'stderr.txt'}
bundle={}
for name,path in names.items():
    raw=path.read_bytes()
    bundle[name]={'path':str(path),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),
                  'base64':base64.b64encode(raw).decode('ascii')}
samples={}
for name in ('step_log_rank0.jsonl','timing_rank0.jsonl'):
    path=run/name
    with path.open('rb') as stream:
        first=[stream.readline().decode('utf-8').strip() for _ in range(4)]
        stream.seek(max(0,path.stat().st_size-8192))
        tail=stream.read().splitlines()[-1].decode('utf-8')
    samples[name]={'path':str(path),'first_four':[json.loads(s) for s in first if s],
                   'last_at_read':json.loads(tail),'file_bytes_at_read':path.stat().st_size}
proc=Path('/proc/3100164')
result={'observed_utc':datetime.now(timezone.utc).isoformat(),'seed':20261006,
        'run_dir':str(run),'files':bundle,'step_samples':samples,
        'training_pid':3100164,'cmdline':[s.decode() for s in (proc/'cmdline').read_bytes().split(b'\0') if s],
        'status':(proc/'status').read_text(),'io':(proc/'io').read_text(),
        'free_bytes':shutil.disk_usage(root).free,'exit_record_present':(work/'exit.json').exists()}
print('CL829_STARTUP_BUNDLE',json.dumps(result,sort_keys=True))
CL829_STARTUP_READBACK
