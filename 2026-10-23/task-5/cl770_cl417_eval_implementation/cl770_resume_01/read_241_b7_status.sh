nvidia-smi --query-gpu=index,pci.bus_id,memory.free --format=csv,noheader,nounits </dev/null || exit "$?"
set -eu
test "$(hostname -s)" = newslab-server-241
test "$(id -u)" = 1000090
exec python3 -I -B -S - <<'B7_STATUS'
from datetime import datetime, timedelta, timezone
import hashlib
import json
import os
from pathlib import Path
import re

base = Path('/home/thsxw/cl417_exposure')
code = base / 'cl770_b7_code_20261129_01'
run = base / 'cl770_b7_run_20261129_01'
fixture = base / 'cl770_b7_synthetic_20261129_01'
names = ('prepare', 'edge_f3', 'mx_f3', 'my_f3', 'mx_score', 'my_score', 'mx_reconcile', 'my_reconcile', 'trigger', 'p6')
known_public = {'stage', 'status', 'counts'}
count_keys = {'windows', 'actions', 'recordings', 'days', 'truth_windows', 'files', 'checked', 'invalid_windows', 'missing_days'}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def get(path, maximum=4 * 1024**2):
    if not path.is_file():
        return None
    assert path.resolve(strict=True) == path and path.stat().st_size <= maximum, 'unbound status file'
    return path.read_bytes()


status = {'at': datetime.now(timezone(timedelta(hours=8))).isoformat(timespec='seconds')}
pidfile = get(code / 'worker.pid')
file = get(code / 'exit.rc')
status['pid'] = int(pidfile) if pidfile is not None else None
status['rc'] = int(file) if file is not None else None
status['fixture_exists'] = fixture.is_dir()
status['run_exists'] = run.is_dir()
public = get(code / 'public.log')
status['public_sha256'] = digest(public) if public is not None else None
status['public'] = []
for line in public.splitlines() if public else ():
    row = json.loads(line)
    assert isinstance(row, dict) and set(row) <= known_public, 'restricted field'
    assert set(row.get('counts', {})) <= count_keys
    assert all(type(count) is int and count >= 0 for count in row.get('counts', {}).values()), 'restricted count'
    status['public'].append(row)
status['steps'] = {}
for name in names:
    path = run / name
    if not path.is_dir():
        continue
    meta = get(path / 'process.json')
    failed = False
    if meta:
        data = json.loads(meta)
        status['steps'][name] = {key: data[key] for key in ('pid', 'rc', 'stdout_sha256', 'stderr_sha256')}
        failed = data['rc'] != 0
    elif name == 'edge_f3':
        edge = get(path / 'control.json')
        if edge:
            status['steps'][name] = json.loads(edge)
            failed = status['steps'][name]['status'] == 'fail'
    if failed:
        stderr = get(path / 'stderr.txt')
        if stderr:
            tail = stderr.decode(errors='replace').splitlines()[-1]
            code_name = re.match(r'^([A-Za-z_.]+):', tail)
            frames = re.findall(r'File "([^"]+)", line (\d+), in ([A-Za-z_<>]+)', stderr.decode(errors='replace'))
            status['steps'][name]['exception'] = code_name.group(1) if code_name else 'unknown'
            status['steps'][name]['frames'] = [[Path(frame[0]).name, int(frame[1]), frame[2]] for frame in frames[-4:]]
            allowed = ('terminal ledger binding mismatch', 'cache H5 group bijection', 'arm ledger provenance differs',
                       'F3 module bound digest differs', 'incomplete truth fixture missing', 'F3 list SHA mismatch',
                       'request split differs', 'same-arm cache/action ancestry differs', 'synthetic support roster differs',
                       'T6 identity differs', 'candidate support differs', 'action count differs', 'action identity differs',
                       'window identity differs', 'window N_w differs', 'window summary differs')
            status['steps'][name]['registered_reason'] = next((item for item in allowed if tail.endswith(': ' + item)), None)
print('CL770_B7_STATUS ' + json.dumps(status, sort_keys=True), flush=True)
B7_STATUS
