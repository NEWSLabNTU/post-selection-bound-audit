#!/usr/bin/env bash
set -eu
nvidia-smi -L
umask 077
exec /usr/bin/python3 -I -S -B - <<'CL788_PY'
from hashlib import sha256
from pathlib import Path
import shutil
import tarfile
root = Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6')
source = root / 'CL788_FULL02_R7.tar'
target = root / 'bundle_r7'
value = sha256(source.read_bytes()).hexdigest()
if value != '6f2e30f62c8edde742e47d2e61039ecc07b6dd9b2426665c05f8bb119d5d9950':
    raise ValueError('r7 bundle SHA differs')
with tarfile.open(source, 'r:') as archive:
    names = archive.getmembers()
    if len(names) != 3 or {m.name for m in names} != set(['SHA256SUMS_CL788_CODE_r7.txt', 'code/certificate_parallel_r7.py', 'run_full_ledger02_r7.py']) or any(not m.isfile() for m in names):
        raise ValueError('r7 archive scope differs')
    target.mkdir(mode=0o700)
    for m in names:
        path = target / m.name
        path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        with archive.extractfile(m) as push, path.open('xb') as out:
            shutil.copyfileobj(push, out)
print('FULL02_R7_INSTALL sha256=' + value, flush=True)
CL788_PY
