#!/usr/bin/env bash
set -eu
nvidia-smi -L
exec /usr/bin/python3 -I -S -B - <<'CL788_PY'
from datetime import datetime
import hashlib
import json
from pathlib import Path
import re

root = Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6')
cache = root.parent / 'full01_20261130_s05/full/receive/INDEX.json'
cache_sha = '7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d'


def emit(name, data):
    print(name, json.dumps(data, sort_keys=True), flush=True)


def ready(path):
    try:
        data = path.read_bytes()
    except FileNotFoundError:
        return None
    return json.loads(data) if data.endswith(b'\n') else None


def active(launch):
    if launch is None:
        return None
    path = Path('/proc') / str(int(launch['pid'])) / 'cmdline'
    try:
        observed = path.read_bytes().split(b'\x00')
    except FileNotFoundError:
        return False
    expected = [value.encode() for value in launch['command']]
    return observed[:len(expected)] == expected


def progress(directory, counts):
    if not directory.is_dir():
        return None
    wids = {p.stem for p in directory.iterdir() if re.fullmatch('[a-f0-9]{64}\\.json', p.name)}
    if not wids <= counts.keys():
        raise ValueError('work directory contains an unexpected window receipt name')
    return dict(windows_observed=len(wids), actions_for_observed_windows=sum(counts[x] for x in wids),
                complete=ready(directory / 'COMPLETE.json'))


def stage_status(work, phase):
    launch = ready(work / (phase + '.launch.json'))
    terminal = ready(work / (phase + '.terminal.json'))
    return dict(terminal=terminal, active=active(launch), pid=launch.get('pid') if launch else None)


def workflow_status():
    rebound = ready(root/'sequence_env_r2.launch.json')
    if rebound is None:
        return stage_status(root, 'sequence')
    present = active(rebound)
    expected = rebound['cuda_visible']
    actual = None
    if present:
        key = b'CUDA_VISIBLE_DEVICES='
        proc = Path('/proc')/str(int(rebound['pid']))/'environ'
        actual, = [pair[len(key):].decode() for pair in proc.read_bytes().split(b'\x00') if pair.startswith(key)]
        if actual != expected:
            raise ValueError('coordinator active environment differs from its replacement receipt')
    return dict(terminal=ready(root/'sequence.terminal.json'), active=present, pid=rebound['pid'], cuda_visible=actual)


doc = cache.read_bytes()
if hashlib.sha256(doc).hexdigest() != cache_sha:
    raise ValueError('full cache index changed')
index = json.loads(doc)
counts = {r['window_id']:1+(sum(v is not None for v in r['slot_ids'])-1)*(1+len(r['candidate_ids']))
          for r in index['windows']}
clock = datetime.now().astimezone().isoformat(timespec='seconds')
trainer = json.loads(Path('/tmp3/thsxw_wf/formal_v3_2/daemon_state.json').read_bytes())['runs']['formal-s20261008-v1']
lineage = Path('/tmp3/thsxw_wf/train/formal-s20261008-v1/RUN_LINEAGE.jsonl')
completed = [json.loads(row) for row in lineage.read_bytes().split(b'\n')[:-1] if row]
epochs = [row['epoch'] for row in completed if row.get('kind') == 'checkpoint_complete']
emit('FULL02_PROGRESS_SYSTEM', dict(time=clock, trainer_state=trainer['state'], trainer_completed_epoch=max(epochs),
                                   workflow=workflow_status(), expected_windows=len(counts),
                                   expected_actions=sum(counts.values())))
for seed in (20261006, 20261007, 20261008):
    work = root / f'seed_{seed}'
    r7 = work / 'certificate_r7_a01'
    initial = stage_status(work, 'initial')
    serial = stage_status(work, 'serial')
    parallel = dict(terminal=ready(r7/'terminal.json'), active=active(ready(r7/'launch.json')))
    formal_step = ready(work/'formal.step.json')
    key = ready(work/'model_check.step.json')
    emit('FULL02_PROGRESS_SEED', dict(time=clock, seed=seed, initial=initial, r7=parallel, serial=serial,
             model_check=dict(status=key['status'], permutation_hold=key.get('fixed_permutation_hold')) if key else None,
             formal=progress(work/'formal',counts), certificate_r7=progress(r7/'ledger',counts),
             certificate_r6=progress(work/'certificate',counts), audit=ready(r7/'SERIAL_AUDIT.json'),
             formal_gate=dict(status=formal_step['status'], reason=formal_step['reason'],gpu=formal_step.get('gpu')) if formal_step else None))
    deliver = work/'DELIVERY.json'
    result = ready(deliver)
    if result is not None:
        emit('FULL02_DELIVERY', dict(data=result, path=str(deliver), sha256=hashlib.sha256(deliver.read_bytes()).hexdigest()))
CL788_PY
