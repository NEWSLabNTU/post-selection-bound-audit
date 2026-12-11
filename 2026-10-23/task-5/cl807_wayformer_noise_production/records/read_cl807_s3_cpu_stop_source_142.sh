#!/usr/bin/env bash
set -eu
exec /usr/bin/python3 -I -S -B - <<'CL807_PY'
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path
import sys

root = Path('/tmp3/thsxw_wf/cl807/r4_20261130_a01')
trace = root / 'records/cpu_exec_01'
expected = {
    'stdout.txt': 'baba897a1233c49d60e64ad9473cbee943c2a501ec53a4e7071870ded409552f',
    'stderr.txt': '79757bb8513cd62d3a8d8013e9282d3937b77240a7ee95579d5f1ed8113dc661',
    'exit.txt': '4355a46b19d348dc2f57c046f8ef63d4538ebb936000f3c9ee954a27460dd865',
}
gates = ('P', 'T', 'U', 'K', 'PREFIX', 'PSEUDO', 'CONSTRUCTED_LOCAL', 'ZERO_RS', 'RECON')


def time_at(epoch):
    return datetime.fromtimestamp(epoch).astimezone().isoformat(timespec='milliseconds')


def match_proc(pid):
    try:
        data = (Path('/proc') / str(pid) / 'cmdline').read_bytes()
    except FileNotFoundError:
        return False
    entry = str(root / 'bundle/cl807_wayformer_noise_production/code/run_cl807.py')
    return entry.encode() in data and str(root).encode() in data


files, payloads = {}, {}
for name, want in expected.items():
    path = trace / name
    with path.open('rb') as stream:
        data = stream.read()
        mtime = path.stat().st_mtime
    actual = sha256(data).hexdigest()
    if actual != want:
        raise ValueError(f'{path} changed, expected {want}, observed {actual}')
    payloads[name] = data
    files[name] = dict(sha256=actual, bytes=len(data), mtime=time_at(mtime))
if payloads['exit.txt'] != b'1\n' or b'CPU 10% training guard failed:' not in payloads['stderr.txt']:
    raise ValueError('expected the existing CL807 training guard terminal records')
states = {
    scope: [gate for gate in gates if (root / f'records/{scope}_{gate}.json').is_file()]
    for scope in ('rehearsal', 'production')
}
doc = dict(time=time_at(datetime.now().timestamp()), files=files, receipts=states,
           expected_production_gates=list(gates), expected_rehearsal_gates=list(gates),
           original_shell_live=match_proc(1580063), original_worker_live=match_proc(1580064),
           zero_stage_path_exists=(root/'records/zero_exec_01').exists(),
           positive_stage_path_exists=(root/'data_rehearsal').exists())
print('CL807_S3_STOP_SOURCE', json.dumps(doc, sort_keys=True), flush=True)
print('CL807_S3_ORIGINAL_STDOUT_BEGIN', flush=True)
sys.stdout.buffer.write(payloads['stdout.txt'])
sys.stdout.buffer.flush()
sys.stderr.buffer.write(payloads['stderr.txt'])
sys.stderr.buffer.flush()
CL807_PY
