#!/usr/bin/env bash
# CL807 seed 08: install the gate package (37 members) and the tools archive (6 members) into both seed-08 roots.
# Each member is checked against the pinned manifests before and after an exclusive write; then records, tmp, cache.
set -eu
echo "=== date"; date -Iseconds
exec /usr/bin/python3 -I -S -B - <<'CL807_PY'
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path, PurePosixPath
import re
from shutil import disk_usage
import tarfile

reserve = 10**12
GATES = dict(name='s08gates.tar.gz', sha256='646c25af869fb57bb1bc16811d185b7b136ed7c2932ca4828ff2144143c6019d', bytes=683913,
             members=37, manifest='BUNDLE_SHA256.txt', manifest_sha256='0d5f7db357eeb641fc709a11b8d326bba4c1779d98ac7cdcf552df47d11b9afe',
             prefix='bundle/', pins={'WAVE.json': 'df238b6f0d7b119aa1b567859d988041f6d17275dc6af85d098b8b7e6b5fae16',
                                     'B10_ORDERS.json': 'f24504915c7e316937a41d7c9450a6c74de3d9ad0c16acd906c77f45d2ad39d6'})
TOOLS = dict(name='s08tools.tar.gz', sha256='9ef1c52cb789094daabcc4e04f06981a32b33184ab2690c775d1af431a682752', bytes=10170,
             members=6, manifest='tools/TOOLS_SHA256.txt', manifest_sha256='0d61b6f4ea80a1107680786a3ca33bbaa0e7c400b041f547683a34227655bb21',
             prefix='', pins={})


def install(root, spec):
    incoming = root / 'inbox' / spec['name']
    data = incoming.read_bytes()
    observed = sha256(data).hexdigest()
    print('CL807_TRANSFER_SHA', json.dumps(dict(root=str(root), name=spec['name'], sha256=observed, expected=spec['sha256'],
          bytes=len(data)), sort_keys=True), flush=True)
    if observed != spec['sha256'] or len(data) != spec['bytes']:
        raise ValueError('received archive differs from the built bytes')
    with tarfile.open(fileobj=BytesIO(data), mode='r:gz') as archive:
        members = {}
        for item in archive.getmembers():
            name = PurePosixPath(item.name)
            if (not item.isfile() or name.is_absolute() or '..' in name.parts or item.name != name.as_posix()
                    or item.name in members):
                raise ValueError('unexpected archive member name or type')
            members[item.name] = item
        manifest = archive.extractfile(members[spec['manifest']]).read()
        if sha256(manifest).hexdigest() != spec['manifest_sha256']:
            raise ValueError('inner digest manifest differs')
        expected = dict(spec['pins'])
        expected[spec['manifest']] = spec['manifest_sha256']
        for line in manifest.decode('utf-8').splitlines():
            want, name = line.split('  ', 1)
            path = spec['prefix'] + name
            if path in expected or not re.fullmatch('[0-9a-f]{64}', want):
                raise ValueError('invalid manifest entry')
            expected[path] = want
        if len(expected) != spec['members'] or set(expected) != set(members):
            raise ValueError(f'expected the {spec["members"]} locked archive members')
        if disk_usage(root).free - sum(i.size for i in members.values()) < reserve:
            raise ValueError('write-after 1 TB admission failed')
        for name, item in sorted(members.items()):
            contents = archive.extractfile(item).read()
            if sha256(contents).hexdigest() != expected[name]:
                raise ValueError(f'archive member SHA differs: {name}')
            target = root / name
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open('xb') as handle:
                handle.write(contents)
                handle.flush()
                os.fsync(handle.fileno())
            reread = sha256(target.read_bytes()).hexdigest()
            if reread != expected[name]:
                raise ValueError(f'extracted file SHA differs: {name}')
            print('CL807_MEMBER', json.dumps(dict(root=root.name, path=name, sha256=reread, bytes=len(contents)), sort_keys=True),
                  flush=True)
    return len(members)


for root in (Path('/tmp3/thsxw_wf/cl807/s08_gates_r1'), Path('/tmp3/thsxw_wf/cl807/s08_shard_test_r1')):
    if (root.resolve() != root or root.stat().st_dev != Path('/tmp3').stat().st_dev
            or {p.name for p in root.iterdir()} != {'inbox'}
            or {p.name for p in (root / 'inbox').iterdir()} != {GATES['name'], TOOLS['name']}):
        raise ValueError(f'unexpected receive destination or files: {root}')
    counts = dict(gates=install(root, GATES), tools=install(root, TOOLS))
    for name in ('records', 'tmp', 'cache'):
        (root / name).mkdir()
    available = disk_usage(root).free
    if available < reserve:
        raise ValueError('write-after 1 TB floor reached after receipt')
    print('CL807_S08_INSTALL', json.dumps(dict(root=str(root), files=counts, wave_sha256=GATES['pins']['WAVE.json'],
          manifest_sha256=GATES['manifest_sha256'], available=available), sort_keys=True), flush=True)
CL807_PY
