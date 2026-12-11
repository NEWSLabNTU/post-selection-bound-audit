#!/usr/bin/env bash
set -eu
nvidia-smi -L
nvidia-smi --query-gpu=uuid,memory.used,memory.free --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
exec /usr/bin/python3 -I -S -B - <<'CL807_PY'
from datetime import datetime
import json
from pathlib import Path

root=Path('/tmp3/thsxw_wf')
sequence=root/'cl788/full02_20261130_r6'
def read(p):
    return json.loads(p.read_bytes()) if p.is_file() else None
def launch(p):
    doc=read(p)
    if doc is None:
        return None
    try:
        args=(Path('/proc')/str(doc['pid'])/'cmdline').read_bytes().split(b'\0')
    except FileNotFoundError:
        args=[]
    command=doc['command']
    return dict(pid=doc['pid'],active=args[:len(command)]==[x.encode() for x in command])
print('RESOURCE_SEQUENCE',json.dumps(dict(time=datetime.now().astimezone().isoformat(timespec='seconds'),
      launch=launch(sequence/'sequence_env_r2.launch.json'),terminal=read(sequence/'sequence.terminal.json')),sort_keys=True))
for seed in (20261006,20261007,20261008):
    base=sequence/f'seed_{seed}'
    print('RESOURCE_SEED',json.dumps(dict(seed=seed,initial=launch(base/'initial.launch.json'),
          serial=launch(base/'serial.launch.json'),a01=launch(base/'certificate_r7_a01/launch.json'),
          a02=launch(base/'certificate_r7_a02/launch.json'),
          a02_terminal=read(base/'certificate_r7_a02/terminal.json')),sort_keys=True))
trace=root/'cl807/r4_s04_a02/records/cpu_exec_01'
lines=(trace/'stdout.txt').read_text().splitlines()
latest=[json.loads(x.partition(' ')[2]) for x in lines if x.startswith('CL807_CPU_WINDOW ')][-1]
print('RESOURCE_CL807',json.dumps(dict(latest=latest,exit=read(trace/'exit.txt'),
     zero_stage_exists=(trace.parent/'zero_exec_01').exists()),sort_keys=True))
CL807_PY
