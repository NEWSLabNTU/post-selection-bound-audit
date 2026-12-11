#!/usr/bin/env bash
set -eu
exec /usr/bin/python3 -I -S -B - <<'CL807_PY'
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path, PurePosixPath
import re
from shutil import disk_usage
import tarfile

root = Path('/tmp3/thsxw_wf/cl807/r4_20261130_a01')
volume = Path('/tmp3')
reserve = 10**12
incoming = root / 'inbox/cl807.tar.gz'
pins = {
    'BUNDLE_SHA256.txt': '76833ba60dfcea089346f73f8bd60f182b504f085f0f330d5e54d072f3b33f88',
    'WAVE.json': '7f386439d2a860f411686b9c66eca46e391aab066d387a40ed069bb4e146edb1',
    'B10_ORDERS.json': 'f24504915c7e316937a41d7c9450a6c74de3d9ad0c16acd906c77f45d2ad39d6',
}
expected = 'f964659bc4cb2ce91fcec16e1060edd7de181557df0255a484b7aa5dde02d7a9'
if (root.resolve() != root or incoming.resolve() != incoming or root.stat().st_dev != volume.stat().st_dev
        or {p.name for p in root.iterdir()} != {'inbox'} or {p.name for p in incoming.parent.iterdir()} != {incoming.name}):
    raise ValueError('unexpected receive destination or files')
data = incoming.read_bytes()
observed = sha256(data).hexdigest()
print('CL807_TRANSFER_SHA', json.dumps(dict(sha256=observed, expected=expected, bytes=len(data)), sort_keys=True), flush=True)
if observed != expected or len(data) != 781262:
    raise ValueError('received archive differs from approved bytes')

with tarfile.open(fileobj=BytesIO(data), mode='r:gz') as archive:
    members = {}
    for item in archive.getmembers():
        name = PurePosixPath(item.name)
        if (not item.isfile() or name.is_absolute() or '..' in name.parts or item.name != name.as_posix()
                or item.name in members):
            raise ValueError('unexpected archive member name or type')
        members[item.name] = item
    expected_members = dict(pins)
    manifest = archive.extractfile(members['BUNDLE_SHA256.txt']).read()
    if sha256(manifest).hexdigest() != pins['BUNDLE_SHA256.txt']:
        raise ValueError('inner digest manifest differs')
    for line in manifest.decode('utf-8').splitlines():
        expected_sha, name = line.split('  ', 1)
        path = 'bundle/' + name
        if path in expected_members or not re.fullmatch('[0-9a-f]{64}', expected_sha):
            raise ValueError('invalid bound manifest entry')
        expected_members[path] = expected_sha
    if len(expected_members) != 32 or set(expected_members) != set(members):
        raise ValueError('expected the 32 locked archive members')
    remaining = sum(item.size for item in members.values())
    if disk_usage(root).free - remaining < reserve:
        raise ValueError('write-after 1 TB admission failed')
    for name, item in sorted(members.items()):
        contents = archive.extractfile(item).read()
        if sha256(contents).hexdigest() != expected_members[name]:
            raise ValueError(f'archive member SHA differs: {name}')
        target = root / name
        if disk_usage(root).free - len(contents) < reserve:
            raise ValueError('write-after 1 TB floor reached')
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open('xb') as handle:
            handle.write(contents)
            handle.flush()
            os.fsync(handle.fileno())
        reread = target.read_bytes()
        reread_sha = sha256(reread).hexdigest()
        if reread_sha != expected_members[name]:
            raise ValueError(f'extracted file SHA differs: {name}')
        print('CL807_MEMBER', json.dumps(dict(path=name, sha256=reread_sha, bytes=len(reread)), sort_keys=True), flush=True)

for name in ('records','tmp','cache'):
    (root/name).mkdir()
available = disk_usage(root).free
if available < reserve:
    raise ValueError('write-after 1 TB floor reached after receipt')
print('CL807_INSTALL', json.dumps(dict(root=str(root), archive_sha256=observed, files=32, manifest_sha256=pins['BUNDLE_SHA256.txt'],
      wave_sha256=pins['WAVE.json'], available=available, reserve_bytes=reserve), sort_keys=True), flush=True)
CL807_PY
