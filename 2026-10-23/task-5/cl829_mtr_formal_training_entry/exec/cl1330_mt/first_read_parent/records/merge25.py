"""Puts edit25 into code/. What was there (edit24), and the outputs of its last tests, is kept in records/before25. After merge24.py.
Usage: merge25.py <folder with the changed code/ and rehearsal/>"""
import hashlib
import shutil
import sys
from pathlib import Path

Q, NEW = Path(__file__).resolve().parents[1], Path(sys.argv[1])
H = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
keep = Q / 'records/before25'
keep.mkdir()
for part in ('code', 'rehearsal'):
    a, b = ({str(p.relative_to(r / part)).replace('\\', '/'): p for p in (r / part).rglob('*') if p.is_file()} for r in (Q, NEW))
    assert set(a) == set(b), set(a) ^ set(b)
    for k in sorted(a):
        if H(a[k]) != H(b[k]):
            (keep / part / k).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(a[k], keep / part / k)
            print(part + '/' + k, H(a[k]), '->', H(b[k]))
            shutil.copyfile(b[k], a[k])
(Q / 'records/final').rename(keep / 'final')
(Q / 'records/final').mkdir()
for f in ('RELEASE_DRAFT_MTR_WOMD_20261223.json', 'RELEASE_DRAFT_OPEN_FIELDS_20261223.txt', 'records/check_draft41.txt', 'records/make_draft41.txt', 'records/final24.sh', 'records/state24.py', 'records/unit24.py'):
    (Q / f).rename(keep / Path(f).name)
    print('kept aside', f)
