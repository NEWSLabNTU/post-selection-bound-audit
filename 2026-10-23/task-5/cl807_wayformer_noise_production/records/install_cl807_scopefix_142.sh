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

root = Path('/tmp3/thsxw_wf/cl807/r4_scopefix_a03')
volume = Path('/tmp3')
reserve = 10**12
incoming = root / 'inbox/scopefix.tar.gz'
pins = {
    'BUNDLE_SHA256.txt': 'cf19c196b68c41521d037c19abaa5f71982ff756860e10215fe757761ec1c8bf',
    'WAVE.json': '46b3ad57e28ae9006cc328195465a5c5ebeda946e75d6938bf5c65d23afa3f7c',
    'B10_ORDERS.json': 'f24504915c7e316937a41d7c9450a6c74de3d9ad0c16acd906c77f45d2ad39d6',
}
expected = 'b6939dcd65c92a6cf137356c3bb00cb187b49f28d223be4dfd74aef46167783b'
if (root.resolve() != root or incoming.resolve() != incoming or root.stat().st_dev != volume.stat().st_dev
        or {p.name for p in root.iterdir()} != {'inbox'} or {p.name for p in incoming.parent.iterdir()} != {incoming.name}):
    raise ValueError('unexpected receive destination or files')
data = incoming.read_bytes()
observed = sha256(data).hexdigest()
print('CL807_TRANSFER_SHA', json.dumps(dict(sha256=observed, expected=expected, bytes=len(data)), sort_keys=True), flush=True)
if observed != expected or len(data) != 663884:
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
    if len(expected_members) != 33 or set(expected_members) != set(members):
        raise ValueError('expected the 33 locked archive members')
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
print('CL807_INSTALL', json.dumps(dict(root=str(root), archive_sha256=observed, files=33, manifest_sha256=pins['BUNDLE_SHA256.txt'],
      wave_sha256=pins['WAVE.json'], available=available, reserve_bytes=reserve), sort_keys=True), flush=True)
CL807_PY
