"""PC-only request renderer. The approved layout and its independent pin are external.
No real locations, SSH, allocation, signing or execution here.
"""
import hashlib
import json
from pathlib import Path, PurePosixPath
import re

EXTRA = {
    "DEPLOY29I.json": "34d4aad6b6757ea15d1e44764febdcdd1092ad0c0e9c00bbf91454aef9df59d7",
    "writer29i.py": "a18b0efb3ffcf22493dca0eed2c0d2dbb961a19d583d269d28a90c63ec09fd7e",
    "producer29i.py": "ae6ea17f37f6341559a1850064d3c526bec769790de6d64ed71351eab9c77bd4",
    "live29j.py": "3a7a76306ecbb4e457ffbc5cec4da46541dfbf47bf479d7b47279a90186859b8",
    "cursor29k.py": "d9440c4dcf77c086121fa5bcbff373bc5e1397ac1194e90c962ff4883136ce29",
    "reservation29l.py": "2eb884796c862338652709a0c494e17f95b9f157fcca3f93d0077edccfddc797",
    "entry29n.py": "7b698185726c2079735efd14bb32459387bdffda5ba605a0e6b20949c1473ae3"
}
PROBE = '3b5f821bd0047161b69e6b827e5963fd18fad22797c34b602e16b96d01ded13c'


def require(ok):
    if not ok:
        raise ValueError('request not bound')


def unique(pairs):
    d = dict(pairs)
    require(len(d)==len(pairs))
    return d


def inventory():
    src = Path(__file__).resolve().parent.parent/'next/DEPLOY29I.json'
    raw = src.read_bytes()
    require(hashlib.sha256(raw).hexdigest()==EXTRA['DEPLOY29I.json'])
    spec = json.loads(raw,object_pairs_hook=unique)
    items = [spec['versions'],*spec['modules']]
    expected = unique([(i['member'],i['sha256']) for i in items])
    require(len(expected)==49 and not expected.keys() & EXTRA.keys())
    return {**expected,**EXTRA}


def canonical(value):
    require(type(value) is str and re.fullmatch(r'/[A-Za-z0-9_.+/-]+',value))
    p = PurePosixPath(value)
    require(not value.startswith('//') and p.as_posix()==value and '..' not in p.parts)
    return p


def render(layout_bytes, approved_sha256):
    """Return plaintext bytes for review, not a shell invocation."""
    require(type(layout_bytes) is bytes
            and hashlib.sha256(layout_bytes).hexdigest()==approved_sha256)
    spec = json.loads(layout_bytes,object_pairs_hook=unique)
    require(type(spec) is dict and set(spec)=={'host','roots','software'}
            and spec['host']=='10.4.42.241')
    roots, software = spec['roots'],spec['software']
    require(type(roots) is dict and set(roots)=={'source','objects','mutex'})
    for row in roots.values():
        require(type(row) is list and len(row)==3 and type(row[1]) is type(row[2]) is int
                and row[2]!=0)
    paths = [canonical(row[0]) for row in roots.values()]
    require(len({tuple(v[1:]) for v in roots.values()})==3 and len(set(paths))==3
            and not any(a in b.parents for a in paths for b in paths))
    expected = inventory()
    require(type(software) is dict and set(software)==set(expected))
    files = [canonical(software[k]) for k in expected]
    require(len(set(files))==len(expected))
    # Keep every software read outside both private work roots and the lock directory.
    for path in files:
        for excluded in paths+[canonical(roots['mutex'][0]).parent]:
            require(path!=excluded and excluded not in path.parents and path not in excluded.parents)
    body = Path(__file__).with_name('probe29n.py').read_bytes()
    require(hashlib.sha256(body).hexdigest()==PROBE)
    records = [(software[k],expected[k]) for k in expected]
    prefix = ("nvidia-smi --help >/dev/null 2>&1 || exit 70\n"
              "exec /usr/bin/python3 -IBS -X utf8 - <<'P09_READONLY_29N'\n")
    command = 'raise SystemExit(main('+repr(roots)+', '+repr(records)+'))'
    return (prefix+body.decode('ascii')+'\n'+command+'\nP09_READONLY_29N\n').encode('ascii')
