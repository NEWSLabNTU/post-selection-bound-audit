set -euo pipefail
nvidia-smi -L
date -Ins
/usr/bin/python3 -I -S -B - <<'PY'
import json
import os
import pwd
import shlex
import subprocess
from pathlib import Path

CARD = 'GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581'
UID = pwd.getpwnam('thsxw').pw_uid


def command(argv):
    result = subprocess.run(argv, capture_output=True, text=True, check=True, timeout=12)
    if result.stderr:
        raise ValueError(f'Unexpected diagnostic for {argv[0]}: {result.stderr}')
    return result.stdout.strip()


def smi(params):
    raw = command(['nvidia-smi', params, '--format=csv,noheader,nounits'])
    return [tuple(field.strip() for field in line.split(',')) for line in raw.splitlines()]


def proc_state(pid):
    raw = (Path('/proc') / str(pid) / 'stat').read_text()
    fields = raw.rpartition(') ')[2].split()
    return {'parent': int(fields[1]), 'start_ticks': int(fields[19])}


def parent_chain(pid):
    seen, chain = {pid}, []
    current = proc_state(pid)['parent']
    while current:
        if current in seen:
            raise ValueError('Process parent chain cycles')
        seen.add(current)
        state = proc_state(current)
        line = command(['ps', '-ww', '-p', str(current), '-o', 'pid=,ppid=,user:28=,lstart=,args='])
        if proc_state(current) != state:
            raise ValueError(f'Parent PID {current} changed while sampling')
        chain.append({'pid': current, 'ps': line, **state})
        current = state['parent']
    return chain


cards = smi('--query-gpu=index,uuid,name,memory.used,memory.total')
if len([row for row in cards if row[:2] == ('1', CARD)]) != 1 or os.getuid() != UID:
    raise ValueError('Bound GPU 1 or account differs')
print('SUPP05_GPU1_BINDING', json.dumps({'card': CARD, 'account': 'thsxw', 'uid': UID, 'cards': cards}), flush=True)
rows = smi('--query-compute-apps=gpu_uuid,pid,used_gpu_memory')
matching = []
for uuid, pid, memory in rows:
    if uuid != CARD:
        continue
    proc = Path('/proc') / pid
    pid = int(pid)
    state = proc_state(pid)
    if proc.stat().st_uid != UID:
        continue
    raw = (proc / 'cmdline').read_bytes()
    argv = [os.fsdecode(arg) for arg in raw.rstrip(b'\0').split(b'\0')]
    if not argv or not argv[0]:
        raise ValueError(f'Compute PID {pid} has no command line')
    result = {'pid': pid, 'owner': pwd.getpwuid(UID).pw_name, 'gpu_uuid': uuid, 'memory_mib': int(memory),
              'lstart': command(['ps', '-p', str(pid), '-o', 'lstart=']),
              'elapsed': command(['ps', '-p', str(pid), '-o', 'etime=']),
              'elapsed_seconds': int(command(['ps', '-p', str(pid), '-o', 'etimes='])),
              'cwd': os.readlink(proc / 'cwd'), 'argv': argv, 'command': shlex.join(argv),
              'parent_chain': parent_chain(pid), **state}
    if proc_state(pid) != state:
        raise ValueError(f'Compute PID {pid} changed while sampling')
    matching.append(pid)
    print('SUPP05_GPU1_PROCESS', json.dumps(result, sort_keys=True), flush=True)

last = smi('--query-compute-apps=gpu_uuid,pid,used_gpu_memory')
bound = sorted(int(pid) for uuid, pid, _ in last if uuid == CARD and (Path('/proc') / pid).stat().st_uid == UID)
if bound != sorted(matching):
    raise ValueError(f'GPU 1 account PID set changed during the readback: {matching} -> {bound}')
print('SUPP05_GPU1_COMPLETE', json.dumps({'matching_pids': bound, 'account': 'thsxw'}), flush=True)
PY
date -Ins
