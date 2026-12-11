"""Read the named local delivery, without extracting archives or running candidate code."""
from pathlib import Path, PurePosixPath
import difflib
import hashlib
import re
import tarfile

root = Path(__file__).resolve().parents[3]
s12 = root / 'cl436_womd_reader_implementation/s12'
p = s12 / 'records/cl875_a_prep'


def safe(name):
    q = PurePosixPath(name)
    assert q.parts and q.as_posix() == name and not q.is_absolute() and '..' not in q.parts
    assert not re.search(r'truth|真值|sealed|封存|confirmation|judgement|[:\\]', name, re.I)
    return name


def sha(data):
    return hashlib.sha256(data).hexdigest()


def members(path):
    with tarfile.open(path) as t:
        rows = t.getmembers()
        assert all(r.isfile() and safe(r.name) for r in rows)
        assert len(rows) == len({r.name for r in rows})
        return {r.name: t.extractfile(r).read() for r in rows}


def check(label, actual, expected):
    print(f'{label}: observed={actual} expected={expected}')
    assert actual == expected


manifest = (p / 'PACKAGE_SHA256SUMS.txt').read_text().splitlines()
for row in manifest:
    h, name = row.split('  ', 1)
    check(safe(name), sha((p / name).read_bytes()), h)
base = s12 / 'stage/dev33.tar'
check('baseline', sha(base.read_bytes()), '07f382a5455e6d9dfb0d0a4fa60fc4378c7d222369ccb7917a6163ecd0e78d7e')
old = members(base)
new = members(p / 'candidate/dev34.tar')
check('base members', len(old), 97)
check('candidate members', len(new), 98)
check('deleted members', sorted(old.keys() - new.keys()), [])
for name, data in new.items():
    assert data == (p / 'candidate/dev34' / name).read_bytes()
changed = sorted(n for n in new if old.get(n) != new[n])
diff = ''.join(line for n in changed for line in difflib.unified_diff(
    old.get(n, b'').decode().splitlines(True), new[n].decode().splitlines(True),
    'a/' + n if n in old else '/dev/null', 'b/' + n))
check('regenerated difference', sha(diff.encode()), sha((p / 'candidate/dev34_vs_dev33.diff').read_bytes()))
print('changed', changed)
print('package rows', len(manifest))
print('RESULT: PASS')
