#!/usr/bin/env bash
set -eu
nvidia-smi -L
umask 077
exec /usr/bin/python3 -I -S -B - <<'CL788_PY'
from hashlib import sha256
from pathlib import Path, PurePosixPath
import shutil
import tarfile

root = Path('/tmp3/thsxw_wf/cl788/full01_20261130_s05')
archive = root / 'incoming_full_code.tar'
expected = 'e1d3902afd924f26ca7e9a4b33b8f951a849a03decc5d51debb1f22431ecef1c'
actual = sha256(archive.read_bytes()).hexdigest()
print(f'FULL_BUNDLE observed={actual} expected={expected}', flush=True)
if actual != expected:
    raise ValueError('full cache package digest differs')
dest = root / 'bundle'
with tarfile.open(archive, 'r:') as bundle:
    members = bundle.getmembers()
    print(f'FULL_BUNDLE_MEMBERS observed={len(members)} expected=55', flush=True)
    if len(members) != 55 or len({m.name for m in members}) != 55:
        raise ValueError('full cache package count differs')
    if any(PurePosixPath(m.name).is_absolute() or '..' in PurePosixPath(m.name).parts or not m.isfile() for m in members):
        raise ValueError('invalid full cache package member')
    dest.mkdir(mode=0o700)
    for member in members:
        path = dest / PurePosixPath(member.name)
        path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        with bundle.extractfile(member) as source, path.open('xb') as target:
            shutil.copyfileobj(source, target)
operator = sha256((dest / 'run_full_s05.py').read_bytes()).hexdigest()
print(f'FULL_OPERATOR observed={operator} expected=22cf75867c7eafd7cda5c4d5700daa4d3f1ff4f2837d0fd3a774446c27a3150f')
if operator != '22cf75867c7eafd7cda5c4d5700daa4d3f1ff4f2837d0fd3a774446c27a3150f':
    raise ValueError('full cache operator digest differs')
CL788_PY
