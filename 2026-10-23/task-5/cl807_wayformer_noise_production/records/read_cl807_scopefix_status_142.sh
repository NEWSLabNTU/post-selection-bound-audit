#!/usr/bin/env bash
set -eu
exec /usr/bin/python3 -I -S -B - <<'CL807_PY'
from datetime import datetime
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess

root=Path('/tmp3/thsxw_wf/cl807/r4_scopefix_a03')
trace=root/'records/gpu_chain_01'
pid=int((trace/'pid.txt').read_text())
try:args=(Path('/proc')/str(pid)/'cmdline').read_bytes()
except FileNotFoundError:args=b''
out=(trace/'stdout.txt').read_bytes()
err=(trace/'stderr.txt').read_bytes()
latest={}
begins=[]
ends=[]
phases=[]
for line in out.splitlines():
    tag,sep,body=line.partition(b' ')
    if tag==b'CL807_ZERO_WINDOW':
        row=json.loads(body)
        latest[row['scope']]=row
    elif tag==b'CL807_BEGIN':begins.append(json.loads(body))
    elif tag==b'CL807_END':ends.append(json.loads(body))
    elif tag in (b'CL807_CHAIN_PHASE_START',b'CL807_CHAIN_PHASE_DONE'):phases.append(line.decode())
exit_path=trace/'exit.txt'
children=[]
processes=subprocess.check_output(['ps','-eo','pid=,ppid=,args='],text=True)
for line in processes.splitlines():
    if str(root) in line and ('run_cl807_r2.py' in line or 'cl807_scopefix' in line):
        children.append(line.strip())
status=dict(at=datetime.now().astimezone().isoformat(timespec='seconds'),pid=pid,
    parent_matches=b'cl807_scopefix' in args,exit_code=int(exit_path.read_text()) if exit_path.is_file() else None,
    latest=latest,begins=begins,ends=ends,phases=phases,processes=children,
    stderr=err.decode('utf-8','replace'),disk_free=os.statvfs(root).f_bavail*os.statvfs(root).f_frsize,
    launch=json.loads((trace/'launch.json').read_bytes()),stdout_tail=out.decode('utf-8','replace').splitlines()[-5:])
print('CL807_SCOPEFIX_STATUS',json.dumps(status,sort_keys=True),flush=True)
for scope in ('rehearsal','production'):
    for gate in ('R','V','B10','RANK'):
        path=root/f'records/{scope}_{gate}.json'
        if path.is_file():
            raw=path.read_bytes()
            print('CL807_SCOPEFIX_RECEIPT',json.dumps(dict(path=str(path),sha256=sha256(raw).hexdigest(),data=json.loads(raw)),sort_keys=True),flush=True)
for purpose in ('zero_rehearsal','zero_production'):
    path=root/f'records/{purpose}.gpu.json'
    if path.is_file():
        print('CL807_SCOPEFIX_GPU',json.dumps(dict(path=str(path),data=json.loads(path.read_bytes())),sort_keys=True),flush=True)
print(subprocess.check_output(['nvidia-smi','--query-compute-apps=gpu_uuid,pid,used_memory','--format=csv,noheader,nounits'],text=True),flush=True)
CL807_PY
