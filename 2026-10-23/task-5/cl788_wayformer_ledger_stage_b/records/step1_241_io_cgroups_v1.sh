#!/usr/bin/env bash
set -eu
nvidia-smi -L
exec /usr/bin/python3 -I -S -B - <<'CL788_PY'
import datetime
import json
import os
from pathlib import Path
import re
import subprocess
import time

cgroups = Path('/sys/fs/cgroup').resolve()
evo = os.stat('/mnt/evo').st_dev
mounted = f'{os.major(evo)}:{os.minor(evo)}'
block = (Path('/sys/dev/block') / mounted).resolve()
raw = (block.parent / 'dev').read_text().strip() if (block / 'partition').exists() else mounted
devices = {mounted, raw}
print('CL788_EVO_DEVICES', json.dumps(sorted(devices)), flush=True)

def pids():
    r = subprocess.run(['nvidia-smi', '--query-compute-apps=gpu_uuid,pid', '--format=csv,noheader'], capture_output=True, text=True, timeout=8)
    if r.returncode or r.stderr.strip():
        raise ValueError(f'process lookup status={r.returncode} stdout={r.stdout!r} stderr={r.stderr!r}')
    out = []
    for line in r.stdout.splitlines():
        data = re.fullmatch(r'\s*((?:GPU|MIG)-[0-9a-f-]+)\s*,\s*(\d+)\s*', line)
        if not data:
            raise ValueError('unrecognized process telemetry')
        out.append(int(data[2]))
    return sorted(set(out))

def read_proc(pid):
    proc = Path('/proc') / str(pid)
    out = dict(pid=pid)
    try:
        args = (proc / 'cmdline').read_bytes().split(b'\0')
        out['mount_reference_in_arguments'] = any(b'/mnt/evo' in a for a in args)
        out['script_basename'] = next((Path(a.decode('utf-8', 'replace')).name for a in args[1:] if a.endswith(b'.py')), None)
    except (PermissionError, FileNotFoundError):
        out['mount_reference_in_arguments'] = None
    try:
        spec = (proc / 'cgroup').read_text().splitlines()
        v2 = next(row[3:] for row in spec if row.startswith('0::'))
        node = (cgroups / v2.lstrip('/')).resolve()
        if cgroups not in node.parents:
            raise ValueError('process cgroup is not a specific scoped directory')
        raw = (node / 'io.stat').read_text().splitlines()
        # A second device is included to show whether per-cgroup accounting is active.
        counts = {line.split()[0]: {k: int(v) for k, v in (x.split('=', 1) for x in line.split()[1:])} for line in raw if line.strip()}
        out.update(cgroup=str(node.relative_to(cgroups)), per_evo={k: v for k, v in counts.items() if k in devices},
                   other_accounted_devices=sorted(set(counts) - devices))
    except (PermissionError, FileNotFoundError, StopIteration) as exc:
        out['io_stats'] = type(exc).__name__
    return out

for n in range(2):
    print('CL788_241_WORKLOAD', json.dumps(dict(sample=n, taipei=datetime.datetime.now().astimezone().isoformat(),
                                         tasks=[read_proc(i) for i in pids()]), sort_keys=True), flush=True)
    if n == 0:
        time.sleep(8)
CL788_PY
