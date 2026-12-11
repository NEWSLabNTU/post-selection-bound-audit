set -euo pipefail
date -Iseconds
nvidia-smi --query-gpu=index,uuid,pci.bus_id,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
vmstat 1 2
/usr/bin/python3 -I -S -B - <<'CL829_CURRENT'
import json,os,time
from datetime import datetime,timezone
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241')

def tail(path):
    if not path.is_file():
        return None
    with path.open('rb') as stream:
        stream.seek(max(0,path.stat().st_size-8192))
        rows=stream.read().splitlines()
    return rows[-1].decode('utf-8','replace') if rows else None

for seed in (20261006,20261007,20261008):
    work=root/'formal_training_memory_20261203'/f's{seed}'
    output=root/'runs'/(f'cl829-mtr-womd-s{seed}-a0003' if seed==20261006 else f'cl829-mtr-womd-s{seed}-a0001')
    if not work.is_dir():
        continue
    result={'observed_utc':datetime.now(timezone.utc).isoformat(),'perf_counter_at_read':time.perf_counter(),
            'seed':seed,'launch':json.loads((work/'launch.json').read_bytes()),
            'exit':json.loads((work/'exit.json').read_bytes()) if (work/'exit.json').exists() else None,
            'stdout_tail':tail(work/'stdout.txt'),'stderr_tail':tail(work/'stderr.txt')}
    config=root/'evo_memory_recovery_20261203'/f'MTR_WOMD_S{seed}_EVO_CANDIDATE.json'
    fields=json.loads(config.read_bytes())['fields']
    result['bound_h5_bytes']=sum((Path(row['h5_dir'])/'0.h5').stat().st_size for row in fields['train_roots']['value'])
    result['host_meminfo']={line.split(':',1)[0]:line.split(':',1)[1].strip() for line in Path('/proc/meminfo').read_text().splitlines() if line.split(':',1)[0] in ('MemTotal','MemAvailable','SwapTotal','SwapFree')}
    processes=[]
    for proc in Path('/proc').iterdir():
        if not proc.name.isdecimal() or int(proc.name)==os.getpid():
            continue
        try:
            if proc.stat().st_uid!=os.getuid():
                continue
            args=(proc/'cmdline').read_bytes().split(b'\0')
            if any(arg.startswith((str(work)+'/').encode()) for arg in args) or (b'--mode' in args and b'train' in args and any(str(seed).encode() in arg and b'MTR_WOMD' in arg for arg in args)):
                item={'pid':int(proc.name),'arguments':[arg.decode('utf-8','replace') for arg in args if arg]}
                item['io']=(proc/'io').read_text().splitlines()
                item['memory_status']={line.split(':',1)[0]:line.split(':',1)[1].strip() for line in (proc/'status').read_text().splitlines() if line.split(':',1)[0] in ('VmRSS','VmHWM','RssAnon','RssFile','Threads')}
                processes.append(item)
        except (FileNotFoundError,PermissionError,ProcessLookupError):
            continue
    result['processes']=processes
    runs=list((output/'runs').glob('*')) if (output/'runs').exists() else []
    if len(runs)==1:
        run=runs[0]
        result['run_dir']=str(run)
        result['last_step']=tail(run/'step_log_rank0.jsonl')
        result['last_event']=tail(run/'run_events.jsonl')
        result['end_record']=json.loads((run/'run_end_record.json').read_bytes()) if (run/'run_end_record.json').is_file() else None
        for name in ('run_record.json','config_used.json','import_report.json'):
            if (run/name).is_file():
                result[name+'_path']=str(run/name)
    requests=root/'control'/f'cl829-mtr-womd-s{seed}'/'requests'
    acks=requests.parent/'acks'
    pending=[]
    for marker in sorted(requests.glob('*.archive_request.json.ready')):
        request=marker.with_name(marker.name.removesuffix('.ready'))
        ack=acks/request.name.replace('.archive_request.','.archive_ack.')
        if not ack.exists():
            pending.append({'path':str(request),**json.loads(marker.read_bytes())})
    result['pending_archives']=pending
    print('CL829_FORMAL_CURRENT',json.dumps(result,sort_keys=True))
CL829_CURRENT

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
