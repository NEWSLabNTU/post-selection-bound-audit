#!/usr/bin/env bash
set -eu
nvidia-smi -L
umask 077
exec /usr/bin/python3 -I -S -B - <<'CL788_PY'
from hashlib import sha256
from pathlib import Path, PurePosixPath
import shutil
import tarfile

root = Path('/tmp3/thsxw_wf/cl788/rehearsal01_20261130_r4')
archive = root / 'incoming_code.tar'
data = archive.read_bytes()
got = sha256(data).hexdigest()
if got != '7b19932cf2bb95f8a5ab77a4ecf0a7b781766f7f8b2e42644c8e0e4c7414c9fb':
    raise ValueError('deployed archive identity differs')
dest = root / 'bundle'
dest.mkdir(mode=0o700)
with tarfile.open(archive, 'r:') as bundle:
    members = bundle.getmembers()
    if len(members) != 50 or len({m.name for m in members}) != 50:
        raise ValueError('bundle member count differs')
    for member in members:
        rel = PurePosixPath(member.name)
        if rel.is_absolute() or '..' in rel.parts or not member.isfile():
            raise ValueError('unsafe bundle member')
        path = dest / rel
        path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        with bundle.extractfile(member) as source, path.open('xb') as target:
            shutil.copyfileobj(source, target)
operator = dest / 'run_rehearsal_step_r4.py'
if sha256(operator.read_bytes()).hexdigest() != 'ee751986b4a9625483210f909032eecb64ed609134b1142a8eb640843694ae27':
    raise ValueError('step operator identity differs')
print('CL788_BUNDLE_INSTALLED', dest, got, 'members=50')
CL788_PY
