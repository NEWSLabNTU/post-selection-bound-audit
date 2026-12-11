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
archive = root / 'incoming_r5.tar'
data = archive.read_bytes()
got = sha256(data).hexdigest()
if got != '42375da72f0c26d30e1b39498d650b4af5992bb426290886954f4102bce5321a':
    raise ValueError('deployed archive identity differs')
dest = root / 'bundle_r5'
dest.mkdir(mode=0o700)
with tarfile.open(archive, 'r:') as bundle:
    members = bundle.getmembers()
    if len(members) != 51 or len({m.name for m in members}) != 51:
        raise ValueError('bundle member count differs')
    for member in members:
        rel = PurePosixPath(member.name)
        if rel.is_absolute() or '..' in rel.parts or not member.isfile():
            raise ValueError('unsafe bundle member')
        path = dest / rel
        path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        with bundle.extractfile(member) as source, path.open('xb') as target:
            shutil.copyfileobj(source, target)
operator = dest / 'run_rehearsal_step_r5.py'
if sha256(operator.read_bytes()).hexdigest() != 'ff5c98a9b51ac7392572920357af549f62ac79bcabd9e37968e47ad97a1748e3':
    raise ValueError('step operator identity differs')
print('CL788_BUNDLE_INSTALLED', dest, got, 'members=51')
CL788_PY
