#!/usr/bin/env bash
set -eu
exec /usr/bin/python3 -I -S -B - <<'CL807_PY'
from datetime import datetime
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess

root=Path('/tmp3/thsxw_wf/cl807/r4_s04_a02')
trace=root/'records/zero_exec_02'
pid=int((trace/'pid.txt').read_text())
try:
    args=(Path('/proc')/str(pid)/'cmdline').read_bytes()
except FileNotFoundError:
    args=b''
terminal=trace/'exit.txt'
exit_code=int(terminal.read_text()) if terminal.is_file() else None
out=(trace/'stdout.txt').read_bytes()
err=(trace/'stderr.txt').read_bytes()
lines=out.decode('utf-8','replace').splitlines()
status=dict(time=datetime.now().astimezone().isoformat(timespec='seconds'),pid=pid,
    parent_matches=b'cl807_zero' in args,exit_code=exit_code,stdout_tail=lines[-4:],
    stderr=err.decode('utf-8','replace'),available=os.statvfs(root).f_bavail*os.statvfs(root).f_frsize)
if exit_code is not None:
    status['files']={name:dict(bytes=len(raw),sha256=sha256(raw).hexdigest()) for name,raw in
        (('stdout.txt',out),('stderr.txt',err),('exit.txt',terminal.read_bytes()))}
print('CL807_ZERO_STATUS',json.dumps(status,sort_keys=True),flush=True)
for scope in ('rehearsal','production'):
    for name in ('R','V'):
        path=root/f'records/{scope}_{name}.json'
        if path.is_file():
            raw=path.read_bytes()
            print('CL807_ZERO_RECEIPT',json.dumps(dict(scope=scope,gate=name,
                  sha256=sha256(raw).hexdigest(),data=json.loads(raw)),sort_keys=True),flush=True)
print(subprocess.check_output(['nvidia-smi','--query-gpu=uuid,memory.used,memory.free',
      '--format=csv,noheader,nounits'],text=True),flush=True)
CL807_PY
