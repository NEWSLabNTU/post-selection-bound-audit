set -euo pipefail
date -Iseconds
nvidia-smi --query-gpu=index,uuid,pci.bus_id,name,memory.total,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
vmstat 1 2
/usr/bin/python3 -I -S -B - <<'CL829_GPU1_SITE'
import json,os,subprocess
from datetime import datetime,timezone
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241')
gpu1=subprocess.check_output(['nvidia-smi','-i','1','--query-gpu=uuid','--format=csv,noheader'],text=True).strip()
apps=subprocess.check_output(['nvidia-smi','--query-compute-apps=gpu_uuid,pid,used_memory','--format=csv,noheader,nounits'],text=True)
processes=[]
for line in apps.splitlines():
    fields=[part.strip() for part in line.split(',')]
    if len(fields)!=3 or fields[0]!=gpu1:continue
    pid=int(fields[1]); proc=Path('/proc')/str(pid)
    item={'pid':pid,'gpu_uuid':gpu1,'used_memory_mib':fields[2]}
    try:
        item['uid']=proc.stat().st_uid
        if item['uid']==os.getuid():
            item['arguments']=[s.decode('utf-8','replace') for s in (proc/'cmdline').read_bytes().split(b'\0') if s]
            item['cwd']=os.readlink(proc/'cwd')
            item['stat']=(proc/'stat').read_text()
            item['memory']={line.split(':',1)[0]:line.split(':',1)[1].strip() for line in (proc/'status').read_text().splitlines() if line.split(':',1)[0] in ('VmRSS','VmHWM','Threads')}
    except (FileNotFoundError,PermissionError,ProcessLookupError) as exc:item['read_error']=type(exc).__name__
    processes.append(item)
paths=['evo_memory_recovery_20261203','formal_training_memory_20261203','runs/cl829-mtr-womd-s20261006-a0003','evo_memory_gpu1_20261204','formal_training_memory_gpu1_20261204']
print('CL829_GPU1_SITE',json.dumps({'observed_utc':datetime.now(timezone.utc).isoformat(),'gpu1_uuid':gpu1,'gpu1_processes':processes,'task_path_exists':{str(root/path):(root/path).exists() for path in paths},'meminfo':{line.split(':',1)[0]:line.split(':',1)[1].strip() for line in Path('/proc/meminfo').read_text().splitlines() if line.split(':',1)[0] in ('MemTotal','MemAvailable','SwapTotal','SwapFree')}},sort_keys=True))
CL829_GPU1_SITE
