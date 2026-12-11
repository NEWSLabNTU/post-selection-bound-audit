set -euo pipefail
date -Iseconds
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
vmstat 1 2
/usr/bin/python3 -I -S -B - <<'CL829_PARALLEL_PROGRESS'
import json,os,shutil
from datetime import datetime,timezone
from pathlib import Path
ctl=Path('/home/thsxw/mtr_formal_241/evo_switch_20261202')
def read(path):
    return json.loads(path.read_bytes()) if path.is_file() else None
def tail(path):
    if not path.is_file():return None
    with path.open('rb') as stream:
        stream.seek(max(0,path.stat().st_size-16384)); rows=stream.read().splitlines()
    return [line.decode('utf-8','replace') for line in rows[-6:]]
result={'observed_utc':datetime.now(timezone.utc).isoformat(),
        'wrapper_launch':read(ctl/'io_parallel_r2_wrapper_launch.json'),
        'launch':read(ctl/'io_parallel_r2_launch.json'),
        'wrapper_exit':read(ctl/'io_parallel_r2_wrapper_exit.json'),
        'exit':read(ctl/'io_parallel_r2_exit.json'),
        'stdout_tail':tail(ctl/'io_parallel_r2_stdout.txt'),
        'stderr_tail':tail(ctl/'io_parallel_r2_stderr.txt'),
        'evo_free_bytes':shutil.disk_usage('/mnt/evo/thsxw').free,
        'home_free_bytes':shutil.disk_usage('/home/thsxw').free}
manifest=read(ctl/'MTR_INPUT_COPY_MANIFEST.json')
finals=[]; parts=[]
for row in manifest['files']:
    path=Path(row['destination']); part=Path(str(path)+'.part')
    if path.is_file():finals.append({'path':str(path),'bytes':path.stat().st_size})
    if part.is_file():parts.append({'path':str(part),'logical_bytes':part.stat().st_size,'allocated_bytes':part.stat().st_blocks*512})
result['incoming_completed_files']=len(finals)
result['incoming_completed_bytes']=sum(row['bytes'] for row in finals)
result['incoming_part_files']=len(parts)
result['incoming_part_allocated_bytes']=sum(row['allocated_bytes'] for row in parts)
result['incoming_parts_note']='Allocated extents are not proof of copied or verified payload bytes'
result['relocation']={name:{'ledger':read(ctl/name/'reloc_ledger.json'),'log_tail':tail(ctl/name/'reloc.log')}
                      for name in ('reloc_data','reloc_womd_train')}
processes=[]; seeds=set()
if result['launch']:seeds.add(result['launch']['pid'])
if result['wrapper_launch']:seeds.add(result['wrapper_launch']['runner_pid'])
inventory={}
for proc in Path('/proc').iterdir():
    if not proc.name.isdecimal():continue
    try:
        if proc.stat().st_uid!=os.getuid():continue
        status=dict(line.split(':',1) for line in (proc/'status').read_text().splitlines() if ':' in line)
        inventory[int(proc.name)]={'ppid':int(status['PPid']),'proc':proc}
    except (OSError,ProcessLookupError,ValueError):continue
changed=True
while changed:
    changed=False
    for pid,row in inventory.items():
        if pid not in seeds and row['ppid'] in seeds:seeds.add(pid);changed=True
for pid in sorted(seeds):
    if pid not in inventory:continue
    proc=inventory[pid]['proc']
    try:
        item={'pid':pid,'ppid':inventory[pid]['ppid'],'arguments':[s.decode('utf-8','replace') for s in (proc/'cmdline').read_bytes().split(b'\0') if s],
              'io':(proc/'io').read_text().splitlines(),'state':next(line for line in (proc/'status').read_text().splitlines() if line.startswith('State:'))}
        writing=[]; data_files=[]
        for fd in (proc/'fd').iterdir():
            try:
                target=os.readlink(fd)
                if target.startswith(('/home/thsxw/cl829_evo_relocated_20261202/','/mnt/evo/thsxw/unitraj_av2_v1/data/','/mnt/evo/thsxw/womd_train/')):
                    info=dict(line.split(':',1) for line in (proc/'fdinfo'/fd.name).read_text().splitlines() if ':' in line)
                    data_files.append({'path':target,'fd_position_bytes':int(info['pos'])})
                if target.endswith('.part') and target.startswith('/mnt/evo/thsxw/mtr_formal_241_evo_20261202/'):
                    info=dict(line.split(':',1) for line in (proc/'fdinfo'/fd.name).read_text().splitlines() if ':' in line)
                    writing.append({'path':target,'fd_position_bytes':int(info['pos'])})
            except OSError:pass
        item['unverified_part_offsets']=writing
        item['open_relocation_files']=data_files
        processes.append(item)
    except (OSError,ProcessLookupError):continue
result['processes']=processes
result['device_counters']=[line for line in Path('/proc/diskstats').read_text().splitlines() if line.split()[2] in ('sdb','nvme1n1')]
receipt=read(ctl/'MTR_INPUT_COPY_RECEIPT.json')
result['copy_receipt_summary']=None if receipt is None else {key:value for key,value in receipt.items() if key!='files'}
print('CL829_PARALLEL_PROGRESS',json.dumps(result,sort_keys=True))
CL829_PARALLEL_PROGRESS
