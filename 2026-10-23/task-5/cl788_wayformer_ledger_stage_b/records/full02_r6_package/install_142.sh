#!/usr/bin/env bash
set -eu
nvidia-smi -L
umask 077
exec /usr/bin/python3 -I -S -B - <<'CL788_PY'
from hashlib import sha256
from pathlib import Path, PurePosixPath
import shutil
import tarfile

root = Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6')
source = root / 'CL788_FULL02_R6.tar'
destination = root / 'bundle'
observed = sha256(source.read_bytes()).hexdigest()
expected = '6934865bbc312877016188100590bf1b928591e6e5b2bfd2e211f690f6c2ee71'
print('FULL02_INSTALL_BUNDLE observed=' + observed + ' expected=' + expected, flush=True)
if observed != expected:
    raise ValueError('uploaded r6 bundle does not match')
with tarfile.open(source, 'r:') as archive:
    members = archive.getmembers()
    if len(members) != 53 or len({member.name for member in members}) != 53 or any(
            not member.isfile() or PurePosixPath(member.name).is_absolute()
            or '..' in PurePosixPath(member.name).parts for member in members):
        raise ValueError('unexpected package member')
    destination.mkdir(mode=0o700)
    for member in members:
        output = destination / member.name
        output.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        with archive.extractfile(member) as src, output.open('xb') as dst:
            shutil.copyfileobj(src, dst)
for name, digest in ('run_full_ledger02.py', 'af9c4aa2d19e32ee067dc50833e553f60f18f8bcfed8510a089c15e898da9b6a'), ('cl788_wayformer_ledger_stage_b/SHA256SUMS_CL788_CODE_r6.txt', '34551f9eec3174c182845e417817951e713e6173e904177e01411bc87ce1af4a'):
    actual = sha256((destination / name).read_bytes()).hexdigest()
    if actual != digest:
        raise ValueError('installed code identity differs: ' + name)
    print('FULL02_INSTALL_FILE observed=' + actual + ' expected=' + digest + ' path=' + name, flush=True)
print('FULL02_INSTALL_PASS', flush=True)
CL788_PY
