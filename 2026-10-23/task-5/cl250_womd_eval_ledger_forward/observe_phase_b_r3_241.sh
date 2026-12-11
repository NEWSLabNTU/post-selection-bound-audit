#!/usr/bin/env bash
nvidia-smi || exit 30
set -euo pipefail
python3 -B - <<'PY'
import json
import shutil
import subprocess
from pathlib import Path

root = Path('/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3')
result = dict(available_bytes=shutil.disk_usage('/mnt/evo').free, summaries={}, windows={})
for name in ('START_SNAPSHOT.json', 'B0_READY.json', 'DONE_gate_20261006', 'DONE_gate_20261007',
             'DONE_ledger_20261006', 'DONE_ledger_20261007', 'DONE_phase_b_r3', 'STOP_phase_b_r3'):
    path = root/name
    if path.is_file():
        result['summaries'][name] = json.loads(path.read_text())
for seed in (20261006, 20261007):
    result['windows'][seed] = dict(gate=sum(1 for _ in root.glob(f'gate_{seed}/*.npz')),
                                   ledger=sum(1 for _ in root.glob(f'ledger_{seed}/w/*.npz')))
pid = int((root/'controller_pid.txt').read_text())
state = subprocess.run(['ps', '-o', 'stat=', '-p', str(pid)], capture_output=True, text=True).stdout.strip()
result['controller'] = dict(pid=pid, active=bool(state) and not state.startswith('Z'))
if list(root.glob('STOP_*')):
    result['errors'] = {}
    for log in root.glob('*_console.log'):
        with log.open('rb') as stream:
            stream.seek(max(0, log.stat().st_size-8192))
            tail = stream.read().decode(errors='replace')
        result['errors'][log.name] = [line for line in tail.splitlines()
                                     if line.startswith(('FileNotFoundError:', 'AssertionError:', 'RuntimeError:',
                                                         'torch.OutOfMemoryError:', 'KeyError:', 'TypeError:', 'AttributeError:'))]
print('CL250_R3_OBSERVATION '+json.dumps(result, ensure_ascii=True, separators=(',', ':')))
PY
