nvidia-smi || exit 30
# CL250 supplement 04: read-only progress observation of phase_b_s3 (interval >= 20 min). Writes nothing.
set -euo pipefail
python3 -B - <<'PY'
import json
import re
import shutil
import subprocess
from pathlib import Path

root = Path('/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3')
result = dict(available_bytes=shutil.disk_usage('/mnt/evo').free, summaries={}, windows={})
for name in ('START_SNAPSHOT.json', 'DONE_gate_20261008', 'DONE_ledger_20261008', 'DONE_phase_b_s3', 'STOP_phase_b_s3'):
    path = root/name
    if path.is_file():
        result['summaries'][name] = json.loads(path.read_text())
for name in ('CONFIG_BIND_20261008.json', 'B0_READY.json'):
    result['summaries'][name + '_exists'] = (root/name).is_file()
if (root/'B0_READY.json').is_file():
    ready = json.loads((root/'B0_READY.json').read_text())
    result['b0'] = {k: ready.get(k) for k in ('gpu', 'uuid', 'free_mib', 'same_gpu_processes', 'entry_pid', 'entry_pid_alive', 'waiting_seconds')}
for seed in (20261008,):
    result['windows'][seed] = dict(gate=sum(1 for _ in root.glob(f'gate_{seed}/*.npz')),
                                   ledger=sum(1 for _ in root.glob(f'ledger_{seed}/w/*.npz')))
pid = int((root/'controller_pid.txt').read_text())
state = subprocess.run(['ps', '-o', 'stat=', '-p', str(pid)], capture_output=True, text=True).stdout.strip()
result['controller'] = dict(pid=pid, active=bool(state) and not state.startswith('Z'))
result['run_state_tail'] = (root/'RUN_STATE.md').read_text().splitlines()[-4:]
if list(root.glob('STOP_*')):
    result['errors'] = {}
    for log in list(root.glob('*_console.log')) + [root/'controller_console.log']:
        if not log.is_file():
            continue
        with log.open('rb') as stream:
            stream.seek(max(0, log.stat().st_size-8192))
            tail = stream.read().decode(errors='replace')
        result['errors'][log.name] = [line[:400] for line in tail.splitlines()
                                     if re.match(r'^[A-Za-z_][\w.]*(Error|Exception|Failed|Refused|Interrupt)\b', line)]
        result['tails'] = result.get('tails', {})
        result['tails'][log.name] = [line[:400] for line in tail.splitlines()[-3:]]
print('CL250_S3_OBSERVATION '+json.dumps(result, ensure_ascii=True, separators=(',', ':')))
PY
echo "=== end"
