#!/usr/bin/env bash
set -eu
nvidia-smi -L
exec /usr/bin/python3 -I -S -B - <<'CL788_PY'
from datetime import datetime
import json
import os
from pathlib import Path
import re
import subprocess

def output(*args):
    p = subprocess.run(args, capture_output=True, text=True, timeout=10)
    if p.returncode or p.stderr.strip():
        raise ValueError(f'{args[0]} status={p.returncode} stderr={p.stderr!r}')
    return p.stdout

rows = output('nvidia-smi', '--query-compute-apps=gpu_uuid,pid', '--format=csv,noheader')
pids = sorted({int(row.split(',')[1]) for row in rows.splitlines() if row.strip()})
result = []
for pid in pids:
    path = Path('/proc') / str(pid)
    try:
        cmd = (path / 'cmdline').read_bytes().decode('utf-8', 'replace').strip('\0').split('\0')
    except FileNotFoundError:
        continue
    flags = []
    positional = 0
    for i, value in enumerate(cmd):
        if '/mnt/evo' not in value:
            continue
        prev = cmd[i - 1] if i else ''
        flag = value.partition('=')[0] if '=' in value else prev
        if re.fullmatch(r'--?[A-Za-z0-9_-]+', flag):
            flags.append(flag)
        else:
            positional += 1
    timing = [a.partition('=')[0] for a in cmd if re.match(r'^--(?:timing|step[-_]log|metrics[-_]log)', a)]
    stdout = {}
    for fd in ('1', '2'):
        try:
            link = os.readlink(path / 'fd' / fd)
            stdout[fd] = 'on_mount' if link.startswith('/mnt/evo/') else 'pipe' if link.startswith('pipe:') else 'other'
        except (PermissionError, FileNotFoundError) as exc:
            stdout[fd] = type(exc).__name__
    try:
        age = output('ps', '-p', str(pid), '-o', 'etimes=,stat=,comm=').split(maxsplit=2)
    except ValueError:
        age = []
    result.append(dict(pid=pid, age_seconds=int(age[0]) if age else None,
                       observed_state=age[1] if age else None, command=age[2].strip() if age else None,
                       evo_option_names=flags, evo_positional_arguments=positional,
                       timing_option_names=timing, stdout_stderr_metadata=stdout))
print('CL788_241_SHARED_JOB_ROLES', json.dumps(dict(taipei=datetime.now().astimezone().isoformat(),
          tasks=result), sort_keys=True))
CL788_PY
