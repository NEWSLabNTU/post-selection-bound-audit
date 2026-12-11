#!/usr/bin/env bash
nvidia-smi || exit 30
set -euo pipefail
cd /mnt/evo/thsxw/womd_eval/formal_v1
python3 -B - <<'PY'
import hashlib
import json
import re
import shutil
import subprocess
from pathlib import Path

root = Path.cwd()
summaries = (
    'CONVERSION_SUMMARY.json', 'WINDOW_SCHEMA_CHECK.json', 'stage0/tensor_crosscheck_summary.json',
    'A4_INPUT_SUMMARY.json', 'ANNOTATION_COVERAGE.json', 'INPUT_SUMMARY.json', 'STORAGE_POLICY.json',
    'DONE_gate_20261006', 'DONE_gate_20261007', 'DONE_ledger_20261006', 'DONE_ledger_20261007',
    'B0_READY.json',
)
result = dict(available_bytes=shutil.disk_usage('/mnt/evo').free,
              formal_bytes=int(subprocess.check_output(['du', '-sB1', root], text=True).split()[0]),
              markers={p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                       for glob in ('DONE_*', 'STOP_*') for p in sorted(root.glob(glob))},
              summaries={name: json.loads((root/name).read_text()) for name in summaries if (root/name).is_file()})
result['workers'] = {}
for name in ('a2_a3', 'input', 'phase_b'):
    path = root/f'{name}_pid.txt'
    if path.exists():
        pid = int(path.read_text().strip())
        state = subprocess.run(['ps', '-o', 'stat=', '-p', str(pid)], capture_output=True, text=True).stdout.strip()
        result['workers'][name] = dict(pid=pid, active=bool(state) and not state.startswith('Z'))
access = root/'INPUT_PROCESS_ACCESS.jsonl'
if access.exists():
    data = access.read_bytes()
    result['input_access_text'] = data.decode('utf-8')
    result['input_access_sha256'] = hashlib.sha256(data).hexdigest()
result['root_files'] = sorted(p.name for p in root.iterdir() if p.is_file())
run_state = (root/'RUN_STATE.md').read_text()
result['phase_b_state'] = [line for line in run_state.splitlines() if ' B0 ' in line][-1:]
if result['phase_b_state'] and not (root/'B0_READY.json').exists():
    train = Path('/home/thsxw/womd_training/cl213/restart_v2')
    result['training_epochs'] = {}
    for seed in (20261006, 20261007):
        name = f'womd-s{seed}-v2'
        lineage = train/name/'runtime'/name/'RUN_LINEAGE.jsonl'
        rows = [json.loads(row) for row in lineage.read_bytes().splitlines(keepends=True) if row.endswith(b'\n')]
        epoch = [row['epoch'] for row in rows if row.get('kind') == 'checkpoint_complete']
        terminal = train/name/'job/terminal.json'
        result['training_epochs'][seed] = dict(checkpoints=len(epoch), epoch=epoch[-1] if epoch else None,
                                               terminal_state=json.loads(terminal.read_text())['state'] if terminal.exists() else None)
    third = train/'womd-s20261008-v2'
    result['third_seed_launch_exists'] = (third/'launch.json').exists()
    if result['third_seed_launch_exists']:
        launch = json.loads((third/'launch.json').read_text())
        state = subprocess.run(['ps', '-o', 'stat=', '-p', str(launch['job_pid'])], capture_output=True, text=True).stdout.strip()
        result['third_seed_job_active'] = bool(state) and not state.startswith('Z')
if list(root.glob('STOP_*')):
    result['error_locations'] = {}
    for p in sorted(root.glob('*_console.log')):
        with p.open('rb') as f:
            f.seek(max(0, p.stat().st_size - 16384))
            tail = f.read().decode(errors='replace')
        frames = re.findall(r'File "([/\w. -]+)", line (\d+), in ([\w<>]+)', tail)
        kinds = re.findall(r'^([A-Za-z_][A-Za-z_0-9]*(?:Error|Exception))(?=:|$)', tail, flags=re.MULTILINE)
        if frames or kinds:
            result['error_locations'][p.name] = dict(frames=frames[-8:], types=kinds[-4:])
    stop_b = root/'STOP_phase_b'
    if stop_b.exists():
        outcome = json.loads(stop_b.read_text())
        reason = outcome['reason']
        if re.fullmatch(r'(?:[\w .-]+)(?:\{[\w :,.\\\x27-]+\})?', reason):
            result['stop_b_reason'] = reason
        result['stop_b_type'] = outcome['type']
print('CL250_OBSERVATION '+json.dumps(result, ensure_ascii=False, sort_keys=True))
PY
