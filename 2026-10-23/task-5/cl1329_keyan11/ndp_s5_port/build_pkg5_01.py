"""PC only, research 11, 2026-12-22. Package build: a numeric tree (num02 or pc02) plus the runner files of src/,
minus the named files of the old scheduler.  Output folder is created exclusively; FILES.json regenerated
(same format as build_num_02.write: sorted keys, compact, sha256 of every file except itself).  Writes BUILD_<out>.json.
usage: python -I -B build_pkg5_01.py <base: num02|pc02> <out name> --add a.py b.py ... [--drop x.py ...]"""
import hashlib, json, sys
from pathlib import Path
HOME = Path(__file__).resolve().parent
base, out = sys.argv[1], sys.argv[2]
add, drop, cur = [], [], None
for a in sys.argv[3:]:
    if a in ('--add', '--drop'):
        cur = add if a == '--add' else drop
    else:
        cur.append(a)
src = HOME / base / 'code'
dst = HOME / out / 'code'
sha = lambda b: hashlib.sha256(b).hexdigest()
old = json.loads((src / 'FILES.json').read_bytes())
files = {}
for p in sorted(src.rglob('*')):
    k = p.relative_to(src).as_posix()
    if p.is_file() and k != 'FILES.json':
        b = p.read_bytes()
        assert old[k] == sha(b), k
        files[k] = b
assert set(files) == set(old)
for k in drop:
    assert k in files, k
    del files[k]
for k in add:
    assert k not in files, k
    files[k] = (HOME / 'src' / k).read_bytes()
dst.mkdir(parents=True)
for k, b in files.items():
    q = dst / k
    q.parent.mkdir(parents=True, exist_ok=True)
    with q.open('xb') as f:
        f.write(b)
man = json.dumps({k: sha(b) for k, b in sorted(files.items())}, sort_keys=True, separators=(',', ':')).encode()
fmt = (src / 'FILES.json').read_bytes()
assert fmt == json.dumps(old, sort_keys=True, separators=(',', ':')).encode(), 'manifest format differs'
with (dst / 'FILES.json').open('xb') as f:
    f.write(man)
rec = dict(base=base, base_package=sha(fmt), out=out, package=sha(man), files=len(files),
           added={k: sha(files[k]) for k in add}, dropped=drop)
with (HOME / ('BUILD_' + out + '.json')).open('x', encoding='utf8') as f:
    f.write(json.dumps(rec, indent=1, sort_keys=True) + '\n')
print(json.dumps(rec, indent=1, sort_keys=True))
