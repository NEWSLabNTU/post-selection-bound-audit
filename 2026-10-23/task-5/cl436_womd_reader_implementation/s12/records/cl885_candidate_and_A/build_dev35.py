"""Stage the pinned archive, then package the reviewed dev35 source once."""
import argparse
import ast
import difflib
import io
from pathlib import Path
import sys
import tarfile

HERE = Path(__file__).resolve().parent
PREP = HERE.with_name('cl875_a_prep')
sys.path.insert(0, str(PREP))
from build_candidate import patch, require, safe, sha, write

BASE = PREP / 'candidate/dev34.tar'
MEMBERS = PREP / 'candidate/dev34.tar.sha256'
BASE_SHA = 'b7777a7916129f632863bd9d16067c01054069a46f1ded9c67981c009ea7b815'
MEMBERS_SHA = '57a9908d588a1d3e2a92eb1c3a52951a9460b8f898f399f8a26be98019ae4ea3'
FROZEN = {
    'cl298/cl298_core.py': 'a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6',
    'cl298/cl259_core.py': '1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68',
}
CHANGE = frozenset('womdr/' + n + '.py' for n in ('arms', 'endpoints', 'joint_main', 'scoring', 'seed_main', 'writers'))
ADDED = 'womdr/endpoints.py'
TREE = HERE / 'candidate/dev35'


def baseline():
    raw, manifest = BASE.read_bytes(), MEMBERS.read_bytes()
    require(sha(raw) == BASE_SHA and sha(manifest) == MEMBERS_SHA, 'baseline and member manifest bounds')
    lines = manifest.decode().splitlines()
    require(lines[0] == f'{BASE_SHA}  dev34.tar', 'manifest archive line')
    entries = {safe(line[66:]): line[:64] for line in lines[1:]}
    with tarfile.open(fileobj=io.BytesIO(raw), mode='r:') as f:
        members = f.getmembers()
        require(len(members) == len(entries) == 98 and {m.name for m in members} == set(entries)
                and all(m.isfile() for m in members), 'bound archive member set')
        result = {m.name: f.extractfile(m).read() for m in members}
    require({k: sha(v) for k, v in result.items()} == entries, 'baseline member bytes')
    return result


def package(base):
    tree = {k: (TREE / k).read_bytes() for k in (*base, ADDED)}
    changed = {k for k, v in tree.items() if v != base.get(k)}
    require(changed == CHANGE, 'authorized changes differ')
    for path, digest in FROZEN.items():
        require(sha(tree[path]) == digest and tree[path] == base[path], 'frozen kernel identity')
        print('frozen', digest, path)
    for name in sorted(changed):
        ast.parse(tree[name], filename=name)
    delta = ''.join(line for k in sorted(changed) for line in difflib.unified_diff(
        base.get(k, b'').decode().splitlines(keepends=True), tree[k].decode().splitlines(keepends=True),
        'a/' + k if k in base else '/dev/null', 'b/' + k))
    require(patch(dict(base), delta) == tree, 'complete diff round-trip')
    target = TREE.parent / 'dev35.tar'
    with tarfile.open(target, 'x', format=tarfile.USTAR_FORMAT) as f:
        for k, v in sorted(tree.items()):
            info = tarfile.TarInfo(k)
            info.size, info.mode, info.mtime = len(v), 0o644, 1700000000
            f.addfile(info, io.BytesIO(v))
    with tarfile.open(target, 'r:') as f:
        check = {m.name: f.extractfile(m).read() for m in f.getmembers()}
    require(check == tree, 'archive member readback')
    digest = sha(target.read_bytes())
    write(TREE.parent / 'dev35.tar.sha256', (f'{digest}  dev35.tar\n' +
          ''.join(f'{sha(v)}  {k}\n' for k, v in sorted(tree.items()))).encode())
    write(TREE.parent / 'dev35_vs_dev34.diff', delta.encode())
    print('baseline', BASE_SHA, '| candidate', digest, '| members', len(tree))
    print('changed', ', '.join(sorted(changed)))
    print('RESULT: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('mode', choices=('stage', 'package'))
    a = p.parse_args()
    base = baseline()
    if a.mode == 'stage':
        TREE.mkdir(parents=True)
        for name, data in sorted(base.items()):
            write(TREE / name, data)
        print('staged members:', len(base))
    else:
        package(base)
