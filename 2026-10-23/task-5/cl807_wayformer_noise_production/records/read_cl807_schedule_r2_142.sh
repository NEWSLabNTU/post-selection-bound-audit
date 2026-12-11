#!/usr/bin/env bash
set -eu
nvidia-smi -L
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
df -B1 /tmp3
exec /usr/bin/python3 -I -S -B - <<'CL807_PY'
from datetime import datetime
import json
from pathlib import Path

project = Path('/tmp3/thsxw_wf')
run = project / 'cl807/r4_20261130_a01'
sequence = project / 'cl788/full02_20261130_r6'

def load(path):
    if not path.is_file():
        return None
    data = path.read_bytes()
    return json.loads(data) if data.endswith(b'\n') else None

def live_receipt(path):
    entry = load(path)
    if entry is None:
        return None
    try:
        proc = (Path('/proc')/str(entry['pid'])/'cmdline').read_bytes().split(b'\x00')
    except FileNotFoundError:
        return dict(pid=entry['pid'], active=False)
    argv = [str(value).encode() for value in entry['command']]
    return dict(pid=entry['pid'], active=proc[:len(argv)] == argv)

clock = datetime.now().astimezone().isoformat(timespec='seconds')
print('CL807_SCHEDULE_TIME', clock, flush=True)
train = json.loads((project/'formal_v3_2/daemon_state.json').read_bytes())['runs']['formal-s20261008-v1']
lineage = (project/'train/formal-s20261008-v1/RUN_LINEAGE.jsonl').read_bytes().splitlines()
latest = json.loads(lineage[-1])
print('CL807_SCHEDULE_TRAIN', json.dumps(dict(state=train['state'], pid=train.get('pid'),
      card=train.get('card'), last_logged_epoch=latest['epoch']), sort_keys=True), flush=True)
active_sequence = live_receipt(sequence/'sequence_env_r2.launch.json')
terminal = load(sequence/'sequence.terminal.json')
print('CL807_SCHEDULE_SEQUENCE', json.dumps(dict(launch=active_sequence, status=(terminal or {}).get('status'),
       reason=(terminal or {}).get('reason')), sort_keys=True), flush=True)
for seed in (20261006, 20261007, 20261008):
    root = sequence/f'seed_{seed}'
    certificate = root/'certificate_r7_a01'
    state = load(certificate/'terminal.json')
    own = certificate/'ledger'
    n = sum(1 for p in own.iterdir() if p.name.endswith('.json') and len(p.stem)==64) if own.is_dir() else 0
    print('CL807_SCHEDULE_CERTIFICATE', json.dumps(dict(seed=seed, formal=(root/'formal/COMPLETE.json').is_file(),
         r7=live_receipt(certificate/'launch.json'), r7_status=(state or {}).get('status'),
         r7_reason=(state or {}).get('reason'), serial=live_receipt(root/'serial.launch.json'),
         committed_windows=n), sort_keys=True), flush=True)
baseline = load(run/'records/cpu_training_baseline.json')
if baseline is not None:
    print('CL807_CPUBASELINE', json.dumps(baseline, sort_keys=True), flush=True)
CL807_PY
