set -euo pipefail
date -Iseconds
nvidia-smi --query-gpu=index,uuid,pci.bus_id,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
vmstat 1 2
/usr/bin/python3 -I -S -B - <<'CL829_QUEUE_READBACK'
import base64,hashlib,json
from datetime import datetime,timezone
from pathlib import Path
ctl=Path('/home/thsxw/mtr_formal_241/gpu1_queue_20261204')
target=Path('/home/thsxw/mtr_formal_241/evo_memory_recovery_20261203')
def read(path):return json.loads(path.read_bytes()) if path.is_file() else None
def tail(path):
    if not path.is_file():return None
    with path.open('rb') as stream:
        stream.seek(max(0,path.stat().st_size-8192));lines=stream.read().splitlines()
    return [line.decode('utf-8','replace') for line in lines[-3:]]
launch=read(ctl/'queue_launch.json');process=None
if launch:
    proc=Path('/proc')/str(launch['pid'])
    try:process={'pid':launch['pid'],'cmdline':[v.decode('utf-8','replace') for v in (proc/'cmdline').read_bytes().split(b'\0') if v],'status':(proc/'status').read_text(),'io':(proc/'io').read_text()}
    except (FileNotFoundError,PermissionError,ProcessLookupError):pass
bundle={}
for name,path in [('queue_launch.json',ctl/'queue_launch.json'),('QUEUE_SPEC.json',ctl/'QUEUE_SPEC.json'),('TARGET_PARSE_RECEIPT.json',target/'TARGET_PARSE_RECEIPT.json')]:
    if path.is_file():
        raw=path.read_bytes();bundle[name]={'path':str(path),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),'base64':base64.b64encode(raw).decode()}
configs=[]
for seed in (20261006,20261007,20261008):
    path=target/f'MTR_WOMD_S{seed}_EVO_CANDIDATE.json';raw=path.read_bytes();fields=json.loads(raw)['fields']
    configs.append({'seed':seed,'sha256':hashlib.sha256(raw).hexdigest(),'gpu_bus_id':fields['gpu_bus_id']['value'],'cuda_visible_devices':fields['required_process_env']['value']['CUDA_VISIBLE_DEVICES'],'logical_devices':fields['devices']['value']})
print('CL829_QUEUE_READBACK',json.dumps({'observed_utc':datetime.now(timezone.utc).isoformat(),'launch':launch,'process':process,'exit':read(ctl/'queue_exit.json'),'start_conditions':read(ctl/'queue_start_conditions.json'),'stdout_tail':tail(ctl/'queue_stdout.txt'),'stderr_tail':tail(ctl/'queue_stderr.txt'),'files':bundle,'installed_configs':configs,'a0003_runner_exists':Path('/home/thsxw/mtr_formal_241/formal_training_memory_20261203').exists()},sort_keys=True))
CL829_QUEUE_READBACK
