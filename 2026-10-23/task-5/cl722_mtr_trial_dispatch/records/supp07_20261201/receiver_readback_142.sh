nvidia-smi -L
set -euo pipefail
date -Ins
export LC_ALL=C
cd /tmp3/thsxw_cl722_supp06_20261129
/usr/bin/python3 -I -S -B - <<'PY'
import hashlib
import json
import os
import re
import subprocess
from datetime import datetime
from pathlib import Path


root = Path('/tmp3/thsxw_cl722_supp06_20261129')
trial = Path('/tmp3/thsxw_cl722_mtr_trial_20261128')
formal = Path('/tmp3/thsxw_wf/formal_v3_2')
run = 'formal-s20261008-v1'
files = {'0.h5', 'file_list.pkl', 'record_digests.jsonl'}
chunk = 128 * 2**20


def output(marker, value):
    print(marker, json.dumps(value, sort_keys=True), flush=True)


def read(path):
    assert path.resolve(strict=True) == path and path.is_file()
    return path.read_bytes()


def cert(path):
    raw = read(path)
    return json.loads(raw), hashlib.sha256(raw).hexdigest()


assert Path.cwd() == root and root.resolve(strict=True) == root
program_sha = hashlib.sha256(read(root / 'supp06_relay_142.py')).hexdigest()
output('SUPP07_RECEIVER_PROGRAM', {'observed': program_sha,
       'expected': 'db02ae95d5dd368cdd78f7001703c05b5547483a06ae19d5783942d1f03f3c91', 'uid': os.getuid()})
assert program_sha == 'db02ae95d5dd368cdd78f7001703c05b5547483a06ae19d5783942d1f03f3c91'
for n in range(1, 21):
    label = f'train-s02-batch-{n:04d}'
    folder = root / label
    if not folder.exists():
        output('SUPP07_DEST', {'label': label, 'status': 'absent'})
        continue
    assert folder.resolve(strict=True) == folder
    complete = folder / 'complete.json'
    binding_file = folder / 'binding.json'
    if not binding_file.is_file():
        output('SUPP07_DEST', {'label': label, 'status': 'directory_without_binding'})
        continue
    binding, binding_sha = cert(binding_file)
    assert set(binding['files']) == files
    for name, props in binding['files'].items():
        path = folder / name
        assert path.resolve(strict=True) == path and path.is_file() and path.stat().st_size == props['bytes']
        assert re.fullmatch(r'[0-9a-f]{64}', props['sha256'])
    if complete.is_file():
        receipt, complete_sha = cert(complete)
        assert receipt['files'] == binding['files'] and receipt['formal'] == binding['formal']
        output('SUPP07_DEST', {'label': label, 'status': 'whole_file_verified', 'files': receipt['files'],
               'formal': receipt['formal'], 'certificate_sha256': complete_sha,
               'certificate_mtime': datetime.fromtimestamp(complete.stat().st_mtime).astimezone().isoformat(timespec='seconds'),
               'preceding': receipt['preceding'], 'during': receipt['during'], 'verification': receipt['verification']})
        continue
    chunks = folder / 'chunks'
    assert chunks.resolve(strict=True) == chunks
    receipts = {}
    for path in sorted(chunks.glob('*.json')):
        data, _ = cert(path)
        name, offset, length = data['name'], data['offset'], data['bytes']
        assert name in files and offset >= 0 and offset % chunk == 0 and path.name == f'{name}.{offset}.json'
        assert 0 < length == min(chunk, binding['files'][name]['bytes'] - offset)
        assert re.fullmatch(r'[0-9a-f]{64}', data['sha256'])
        receipts[(name, offset)] = length
    first_missing = {name: next((o for o in range(0, props['bytes'], chunk) if (name, o) not in receipts), None)
                     for name, props in sorted(binding['files'].items())}
    output('SUPP07_DEST', {'label': label, 'status': 'partial', 'files': binding['files'], 'formal': binding['formal'],
           'binding_sha256': binding_sha, 'receipts': len(receipts), 'certified_chunk_bytes': sum(receipts.values()),
           'first_missing_offsets': first_missing, 'baseline': binding['baseline']})

state, state_sha = cert(formal / 'daemon_state.json')
current = state['runs'][run]
plan, plan_sha = cert(trial / 'trial_input_plan.json')
assert plan_sha == 'b4d7746b16f46fa8a164b593b9c5ed7d8b87d816f68464e2f0376625a0cd9acc'
timing = Path(plan['wayformer_timing_path'])
timing_root = Path('/tmp3/thsxw_wf/train') / run / 'runs'
assert timing.resolve(strict=True) == timing and timing_root in timing.parents
st = timing.stat()
found = []
guard_pids = {i for i in (state.get('pid'), state.get('daemon_pid'), current.get('pid')) if type(i) is int}
for line in subprocess.check_output(['ps', '-u', str(os.getuid()), '-o', 'pid=,ppid=,stat=,etime=,args='], text=True).splitlines():
    pid, parent, status, elapsed, args = line.split(None, 4)
    if int(pid) == os.getpid() or int(parent) == os.getpid():
        continue
    if str(root / 'supp06_relay_142.py') in args or int(pid) in guard_pids or (str(formal) in args and
            ('daemon' in args or run in args)):
        found.append({'pid': int(pid), 'ppid': int(parent), 'state': status, 'elapsed': elapsed, 'command': args})
output('SUPP07_WF_STATE', {'run': run, 'record': {k: current.get(k) for k in ('state', 'card', 'pid', 'start_time',
       'end_time', 'started_at', 'ended_at', 'exit_code')}, 'daemon_declared_pids': sorted(guard_pids),
       'state_sha256': state_sha, 'state_mtime': datetime.fromtimestamp((formal/'daemon_state.json').stat().st_mtime).astimezone().isoformat(timespec='seconds'),
       'timing': {'path': str(timing), 'device': st.st_dev, 'inode': st.st_ino, 'bytes': st.st_size,
       'mtime': datetime.fromtimestamp(st.st_mtime).astimezone().isoformat(timespec='seconds')}, 'own_related_processes': found})
PY
date -Ins
