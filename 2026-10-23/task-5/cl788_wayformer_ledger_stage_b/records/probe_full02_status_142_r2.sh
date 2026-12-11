#!/usr/bin/env bash
set -eu
nvidia-smi -L
exec /usr/bin/python3 -I -S -B - <<'CL788_PY'
from datetime import datetime
import json
from pathlib import Path
import re

root = Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6')
runner = root / 'bundle/run_full_ledger02.py'


def emit(name, data):
    print(name, json.dumps(data, sort_keys=True), flush=True)


def read(path):
    return json.loads(path.read_bytes())


def attached(pid, path):
    try:
        arguments = (Path('/proc') / str(int(pid)) / 'cmdline').read_bytes().split(b'\x00')
    except FileNotFoundError:
        return False
    return str(path).encode() in arguments


def slots(work, role):
    path = work / role
    if not path.is_dir():
        return None
    parts = sum(1 for entry in path.iterdir() if re.fullmatch('[0-9a-f]{64}\\.json', entry.name))
    return dict(path=str(path), windows_with_durable_receipts=parts, complete=(path / 'COMPLETE.json').is_file())


clock = datetime.now().astimezone().isoformat(timespec='seconds')
status_path = Path('/tmp3/thsxw_wf/formal_v3_2/daemon_state.json')
trainer = read(status_path)['runs']['formal-s20261008-v1']
emit('FULL02_TRAINER', dict(time=clock, seed=20261008, state=trainer['state'], result=trainer.get('result')))
for seed in (20261006, 20261007, 20261008):
    work = root / f'seed_{seed}'
    for phase in ('initial', 'serial', 'finish'):
        launch_file = work / (phase + '.launch.json')
        if not launch_file.is_file():
            if phase == 'initial':
                emit('FULL02_STATUS', dict(time=clock, seed=seed, phase=phase, state='not_started'))
            continue
        launch = read(launch_file)
        terminal = work / (phase + '.terminal.json')
        # Output admission and child-start lines, plus final step summaries when present.
        stdout = work / (phase + '.runner.stdout.txt')
        progress = []
        for line in stdout.read_bytes().split(b'\n')[:-1]:
            tag, marker, payload = line.partition(b' ')
            if marker and tag in (b'FULL02_CHILD', b'FULL02_STEP_END', b'FULL02_PREFLIGHT_ERROR'):
                event = json.loads(payload)
                if tag == b'FULL02_CHILD':
                    event['alive'] = attached(event['child'], root / 'bundle/cl788_wayformer_ledger_stage_b/code/run_stage_b_r6.py')
                progress.append((tag.decode(), event))
        terminal_status = read(terminal) if terminal.is_file() else None
        state = terminal_status['status'] if terminal_status else ('active' if attached(launch['pid'], runner) else 'lost')
        emit('FULL02_STATUS', dict(time=clock, seed=seed, phase=phase, state=state, pid=launch['pid'],
                                  terminal=terminal_status, formal=slots(work, 'formal'), certificate=slots(work, 'certificate'),
                                  steps=progress))
        if state in ('stopped', 'lost'):
            for suffix in (phase + '.runner.stderr.txt', 'model_check.stderr.txt', 'formal.stderr.txt', 'certificate.stderr.txt'):
                raw = work / suffix
                if raw.is_file() and raw.stat().st_size:
                    with raw.open('rb') as stream:
                        stream.seek(max(0,raw.stat().st_size-8192))
                        tail = stream.read().decode(errors='replace').splitlines()[-14:]
                    emit('FULL02_STOP_TRACE', dict(seed=seed, file=suffix, stderr=tail))
CL788_PY
