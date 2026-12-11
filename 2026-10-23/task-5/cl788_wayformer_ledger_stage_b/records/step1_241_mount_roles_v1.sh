#!/usr/bin/env bash
set -eu
nvidia-smi -L
exec /usr/bin/python3 -I -S -B - <<'CL788_PY'
from datetime import datetime
import json
from pathlib import Path
import subprocess

q = subprocess.run(['nvidia-smi', '--query-compute-apps=gpu_uuid,pid', '--format=csv,noheader'],
                   capture_output=True, text=True, timeout=10)
if q.returncode or q.stderr.strip():
    raise ValueError(f'compute apps status {q.returncode}: {q.stderr!r}')
rows = []
for pid in sorted({int(x.split(',')[1]) for x in q.stdout.splitlines() if x.strip()}):
    p = Path('/proc') / str(pid)
    try:
        args = (p / 'cmdline').read_bytes().decode('utf-8','replace').strip('\0').split('\0')
    except FileNotFoundError:
        continue
    script = next((i for i, a in enumerate(args[1:], 1) if a.endswith('.py')), None)
    mount_args = [i for i, arg in enumerate(args) if '/mnt/evo' in arg]
    row = dict(pid=pid, script=Path(args[script]).name if script is not None else None,
               mount_arguments_count=len(mount_args), program_located_on_mount=script in mount_args,
               nonprogram_mount_arguments_count=sum(i != script for i in mount_args))
    try:
        row['parent_scope'] = (p / 'cgroup').read_text().splitlines()[0].partition(':')[1] != ''
        row['per_process_io_accessible'] = (p / 'io').is_file() and bool((p / 'io').read_bytes())
    except (PermissionError, FileNotFoundError):
        row['per_process_io_accessible'] = False
    rows.append(row)
print('CL788_241_MOUNT_ROLES', json.dumps(dict(taipei=datetime.now().astimezone().isoformat(), tasks=rows), sort_keys=True))
CL788_PY
