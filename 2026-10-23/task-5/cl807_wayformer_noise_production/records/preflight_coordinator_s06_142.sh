#!/usr/bin/env bash
set -eu
nvidia-smi -L
nvidia-smi --query-gpu=index,uuid,memory.total,memory.free --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
exec /usr/bin/python3 -I -S -B - <<'PY'
from datetime import datetime
from hashlib import sha256
import json,os,subprocess
from pathlib import Path
from shutil import disk_usage

base=Path('/tmp3/thsxw_wf')
task=base/'cl807'
stage=task/'final_prepare_20261203'
target=task/'production_s20261006_r1'
read=lambda p:json.loads(p.read_bytes())
def receipt(path):
    if not path.is_file():return dict(path=str(path),exists=False,active=False)
    raw=path.read_bytes();doc=json.loads(raw)
    pid=doc.get('pid');command=doc.get('command')
    actual=[]
    if pid:
        try:actual=(Path('/proc')/str(pid)/'cmdline').read_bytes().split(b'\0')
        except FileNotFoundError:pass
    active=bool(command and actual[:len(command)]==[a.encode() for a in command])
    return dict(path=str(path),exists=True,pid=pid,active=active,sha256=sha256(raw).hexdigest())
certificates=[]
for seed in (20261006,20261007,20261008):
    root=base/f'cl788/full02_20261130_r6/seed_{seed}'
    for rel in ('certificate_r7_a01/launch.json','serial.launch.json'):
        certificates.append(receipt(root/rel))
certificates.append(receipt(base/'cl788/full02_20261130_r6/seed_20261006/certificate_r7_a02/launch.json'))
terminal=base/'cl788/full02_20261130_r6/seed_20261006/certificate_r7_a02/terminal.json'
third=read(base/'formal_v3_2/daemon_state.json')['runs']
apps=subprocess.check_output(['nvidia-smi','--query-compute-apps=gpu_uuid,pid,used_memory','--format=csv,noheader,nounits'],text=True)
app_info=[]
for row in apps.splitlines():
    if not row.strip():continue
    uuid,pid,mem=[s.strip() for s in row.split(',')]
    info=dict(gpu_uuid=uuid,pid=int(pid),used_memory=mem)
    if uuid=='GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe':
        try:
            cmd=(Path('/proc')/pid/'cmdline').read_bytes().replace(b'\0',b' ').decode('utf-8','replace').strip()
            info['command']=cmd
            info['cwd']=str((Path('/proc')/pid/'cwd').resolve())
        except (PermissionError,FileNotFoundError) as exc:info['identity_error']=type(exc).__name__
        info['process_metrics']=subprocess.check_output(['ps','-p',pid,'-o','pid=,ppid=,etimes=,pcpu=,pmem=,stat=,comm='],text=True).strip()
    app_info.append(info)
processes=subprocess.check_output(['ps','-eo','pid=,ppid=,args='],text=True)
parents=[r.strip() for r in processes.splitlines() if 'run_cl807_production_candidate.py' in r or str(target) in r]
pins={}
for name in ('run_cl807_production_candidate.py','PRODUCTION_RELEASE_TEMPLATE_CL807_S06.json'):
    p=stage/name
    pins[name]=dict(path=str(p),exists=p.is_file(),sha256=sha256(p.read_bytes()).hexdigest() if p.is_file() else None)
template=read(stage/'PRODUCTION_RELEASE_TEMPLATE_CL807_S06.json')
free=disk_usage(task).free
pidfiles={}
for path in (stage/'formal_launch_s06_r1/pid.txt',target/'records/pid.txt',target/'PRODUCTION_RELEASE.json'):
    pidfiles[str(path)]=dict(exists=path.is_file(),sha256=sha256(path.read_bytes()).hexdigest() if path.is_file() else None)
doc=dict(at=datetime.now().astimezone().isoformat(timespec='seconds'),applications=app_info,
    certificates=certificates,certificate_a02_terminal=read(terminal),
    wayformer_runs={name:dict(state=r['state'],completed_epochs=(r.get('result') or {}).get('completed_epochs'),pid=r.get('pid')) for name,r in third.items()},
    original_guard_training_run='formal-s20261008-v1',original_guard_baseline_none_when_finished=True,
    MTR_baseline_collected=False,MTR_timing_files_read=False,
    available_bytes=free,estimated_s06_bytes=141615557121,estimated_three_seeds_bytes=424846671362,
    after_s06_estimate_bytes=free-141615557121,after_three_estimate_bytes=free-424846671362,reserve_bytes=10**12,
    output=dict(path=str(target),exists=target.exists(),parent_process_matches=parents,pidfiles=pidfiles),
    staging=pins,template_status=template['status'],template_approval_record=template['approval_record'],
    host_load=Path('/proc/loadavg').read_text().strip(),cpu_count=os.cpu_count(),
    memory=[r for r in Path('/proc/meminfo').read_text().splitlines() if r.startswith(('MemTotal:','MemAvailable:'))],
    readonly=True,production_submitted=False)
print('CL807_COORDINATOR_PREFLIGHT',json.dumps(doc,sort_keys=True),flush=True)
PY
