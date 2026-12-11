nvidia-smi -L
set -euo pipefail
date -Ins
/usr/bin/python3 -I -S -B - <<'PY'
"""Read stable owned process metadata for CL739 ancestry classification."""

import hashlib
import json
import os
import re
import subprocess
from pathlib import Path


def process_metadata(pid, uid, boot_id):
    path = Path('/proc') / str(pid)
    if path.stat().st_uid != uid:
        raise PermissionError('Process belongs to another account')
    first = (path / 'stat').read_text().rpartition(')')[2].split()
    command = (path / 'cmdline').read_bytes()
    second = (path / 'stat').read_text().rpartition(')')[2].split()
    if first[19] != second[19] or first[1] != second[1] or command != (path / 'cmdline').read_bytes():
        raise ProcessLookupError('Process identity changed during observation')
    return {'pid': pid, 'ppid': int(second[1]), 'uid': uid, 'boot_id': boot_id,
            'start_ticks': int(second[19]), 'state': second[0],
            'argv': [arg.decode(errors='replace') for arg in command.rstrip(b'\0').split(b'\0') if arg],
            'cmdline_sha256': hashlib.sha256(command).hexdigest()}


def collect_snapshot():
    uid = os.getuid()
    boot_id = Path('/proc/sys/kernel/random/boot_id').read_text().strip()
    gpu_text = subprocess.check_output(['nvidia-smi', '--query-compute-apps=pid', '--format=csv,noheader,nounits'],
                                       text=True, timeout=10)
    gpu = {int(line.strip()) for line in gpu_text.splitlines() if line.strip().isdigit()}
    own = subprocess.check_output(['ps', '-u', str(uid), '-o', 'pid='], text=True, timeout=10)
    rows = {}
    incomplete = []
    for value in own.split():
        pid = int(value)
        try:
            row = process_metadata(pid, uid, boot_id)
        except (OSError, ProcessLookupError) as exc:
            incomplete.append({'pid': pid, 'reason': type(exc).__name__, 'gpu_compute': pid in gpu})
            continue
        row['gpu_compute'] = pid in gpu
        rows[pid] = row
    relevant = {pid for pid, row in rows.items() if row['gpu_compute'] or re.search(
        r'/cl131/planted_signal_cl739/|\bcl162\.(?:driver|run)_planted\b|train_entry\.py|\btorchrun\b',
        ' '.join(row['argv']))}
    descendants = set(relevant)
    while True:
        more = {pid for pid, row in rows.items() if row['ppid'] in descendants}
        if more <= descendants:
            break
        descendants.update(more)
    included = set(descendants)
    for pid in list(included):
        seen = set()
        while pid in rows and pid not in seen:
            seen.add(pid)
            included.add(pid)
            pid = rows[pid]['ppid']
    return {'uid': uid, 'boot_id': boot_id, 'processes': [rows[pid] for pid in sorted(included)],
            'incomplete': incomplete, 'missing_gpu_pids': sorted(gpu.intersection(map(int, own.split())) - rows.keys())}


if __name__ == '__main__':
    print('SUPP11_PROCESS_SNAPSHOT', json.dumps(collect_snapshot(), sort_keys=True))

PY
date -Ins
