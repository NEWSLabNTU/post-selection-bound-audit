"""Progress reading, two items, read-only.

1. who is on the GPUs, and does any match the CL417 pattern: one logged call of launcher/s75_guard_coverage.sh;
2. how long the stages still ahead took in wave 1: start / end lines of the locally fetched stages.log.
"""
import datetime
import hashlib
import pathlib
import re
import subprocess
import sys

W = pathlib.Path(__file__).resolve().parent.parent
S = W / 'launcher' / 's75_guard_coverage.sh'
print('remote script sha256 before', hashlib.sha256(S.read_bytes()).hexdigest(), flush=True)
p = subprocess.run([sys.executable, str(W / 'ssh' / 'run_ssh.py'), str(S), '--timeout', '120'],
                   stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
sys.stdout.buffer.write(p.stdout)
sys.stdout.flush()
print('remote script sha256 after', hashlib.sha256(S.read_bytes()).hexdigest())

L = W.parent / 'wave1' / 'fetched' / 'final' / 'status' / 'stages.log'
print('--- wave-1 stage durations from', L.relative_to(W.parent).as_posix(), hashlib.sha256(L.read_bytes()).hexdigest())
start = {}
for line in L.read_text(encoding='utf-8').splitlines():
    m = re.match(r'(\S{19}),\d+\+08:00 (\S+) (start mode=\S+|end rc=(\d+))', line)
    if not m:
        continue
    t, name = datetime.datetime.strptime(m.group(1), '%Y-%m-%dT%H:%M:%S'), m.group(2)
    if m.group(3).startswith('start'):
        start[name] = t
    elif name in start:
        print('%-28s %s rc=%s %8.1f min' % (name, m.group(1), m.group(4), (t - start.pop(name)).total_seconds() / 60))
