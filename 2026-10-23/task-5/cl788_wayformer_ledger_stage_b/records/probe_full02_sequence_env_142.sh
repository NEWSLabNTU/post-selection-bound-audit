#!/usr/bin/env bash
set -eu
nvidia-smi -L
exec /usr/bin/python3 -I -S -B - <<'CL788_PY'
from datetime import datetime
import json
from pathlib import Path

root = Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6')
launch = json.loads((root/'sequence.launch.json').read_bytes())
target = Path('/proc')/str(int(launch['pid']))
proc = (target/'cmdline').read_bytes().split(b'\x00')
if proc[:-1] != [token.encode() for token in launch['command']]:
    raise ValueError('PID does not belong to the recorded coordinator')
key = b'CUDA_VISIBLE_DEVICES='
values = [pair[len(key):].decode() for pair in (target/'environ').read_bytes().split(b'\x00') if pair.startswith(key)]
seed = root/'seed_20261006'
record = dict(time=datetime.now().astimezone().isoformat(timespec='seconds'), pid=launch['pid'],
              coordinator_cuda_visible=values, formal_terminal=(seed/'initial.terminal.json').is_file(),
              certificate_started=(seed/'certificate_r7_a01/launch.json').is_file())
print('FULL02_SEQUENCE_ENV', json.dumps(record,sort_keys=True),flush=True)
CL788_PY
