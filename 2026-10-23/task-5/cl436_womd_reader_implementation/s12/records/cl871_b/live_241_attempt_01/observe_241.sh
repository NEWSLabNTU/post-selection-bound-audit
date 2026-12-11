nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader || exit $?
set -eu
run=/home/thsxw/cl436_womd_reader/cl871_b/attempt_01
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
"$py" -B - "$run" <<'PY'
import datetime
import json
from pathlib import Path
import subprocess
import sys

run = Path(sys.argv[1])
script = str(run.parent / 'count_tie_exposure.py')
seeds = ('20261006', '20261007', '20261008')


def read_optional(path):
    try:
        return path.read_text()
    except FileNotFoundError:
        return None


def active(pid):
    try:
        args = (Path('/proc') / str(pid) / 'cmdline').read_bytes().split(b'\0')
    except FileNotFoundError:
        return None
    if script.encode() not in args or str(run).encode() not in args or b'b-count' not in args:
        return None
    stats = subprocess.run(['ps', '-p', str(pid), '-o', 'pid=,ppid=,sid=,ni=,stat=,lstart='],
                           capture_output=True, text=True).stdout.strip()
    return stats or None


def children(pid):
    tool = subprocess.run(['ps', '--ppid', str(pid), '-o', 'pid=,ppid=,sid=,ni=,stat='],
                          capture_output=True, text=True)
    result = []
    for line in tool.stdout.splitlines():
        try:
            child = line.split()[0]
            proc = Path('/proc') / child
            argv = (proc / 'cmdline').read_bytes().split(b'\0')
            seed = next((s for s in seeds if s.encode() in argv and script.encode() in argv), None)
            if seed:
                metrics = dict((row.split(':', 1)[0], row.split(':', 1)[1].strip())
                               for row in (proc / 'io').read_text().splitlines())
                priority = subprocess.run(['ionice', '-p', child], capture_output=True, text=True).stdout.strip()
                result.append(dict(seed=seed, process=line.strip(), rchar=metrics['rchar'],
                                   read_bytes=metrics['read_bytes'], io_priority=priority))
        except (FileNotFoundError, ProcessLookupError):
            continue
    return result


pid = int((run / 'launch.pid').read_text().strip())
process = active(pid)
controller_exit = read_optional(run / 'controller.exit')
out = dict(observed_at=datetime.datetime.now().astimezone().isoformat(), attempt='attempt_01',
           pid=pid, controller=process, children=children(pid) if process else [],
           controller_exit=controller_exit, seeds={})
for seed in seeds:
    exit_text = read_optional(run / (seed + '.exit'))
    row = dict(started=(run / (seed + '.stdout')).is_file(), exit_text=exit_text)
    if exit_text is not None:
        for key, name in [('stdout', seed + '.stdout'), ('stderr', seed + '.stderr'),
                          ('receipt', seed + '/receipt.json')]:
            row[key] = read_optional(run / name)
    out['seeds'][seed] = row
if controller_exit is not None or not process:
    out['controller_stdout'] = read_optional(run / 'controller.stdout')
    out['controller_stderr'] = read_optional(run / 'controller.stderr')
print('B_OBSERVATION ' + json.dumps(out, sort_keys=True))
PY
