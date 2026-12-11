nvidia-smi -L
set -euo pipefail
date -Ins
/usr/bin/python3 -I -S -B - <<'PY'
import json
import os
import statistics
import subprocess
from pathlib import Path


root = Path('/tmp3/thsxw_wf')
run = 'formal-s20261008-v1'
record = json.loads((root / 'formal_v3_2/daemon_state.json').read_bytes())['runs'][run]
pid = record.get('pid')
process = {}
for line in subprocess.check_output(['ps', '-u', str(os.getuid()), '-o', 'pid=,ppid=,state=,comm='], text=True).splitlines():
    number, parent, state, command = line.split(None, 3)
    process[int(number)] = {'pid': int(number), 'parent': int(parent), 'state': state, 'command': command}
trainer = process.get(pid)
daemon = process.get(trainer['parent']) if trainer else None
if daemon:
    args = Path(f"/proc/{daemon['pid']}/cmdline").read_bytes().decode(errors='replace').split('\0')
    daemon['daemon_entry'] = next((item for item in args if 'daemon' in item and item.endswith('.py')), None)
path = root / 'train/formal-s20261008-v1/runs/38af0583069d4375a18e7f356c61f25f/timing_rank0.jsonl'
assert path.resolve(strict=True) == path
with path.open('rb') as stream:
    stat = os.fstat(stream.fileno())
    stream.seek(max(0, stat.st_size - 256 * 1024))
    tail = stream.read(stat.st_size - stream.tell())
assert (stat.st_dev, stat.st_ino) == (2080, 147861876)
lines = tail.split(b'\n')[1:-1][-96:]
assert len(lines) == 96
values = [json.loads(line)['batch_s'] for line in lines]
median = statistics.median(values)
print('SUPP07_WF_NOW', json.dumps({'run': run, 'reported_state': record['state'], 'trainer': trainer,
      'parent_daemon': daemon, 'expected_steps': 96, 'steps': len(values), 'median_step_s': median,
      'guard_multiple': 1.1, 'step_s_at_increase_threshold': 1.1 * median,
      'timing_inode': stat.st_ino, 'sample_cutoff_bytes': stat.st_size}, sort_keys=True))
PY
date -Ins
