"""Puts the candidate into code/ and rehearsal/ of this folder: edits 10 to 22 are applied here in their order, then every file must be the same
as in the candidate, and the programs of the read taken over from first_read_fields must be the registered ones.
Usage: merge41.py <candidate folder>"""
import hashlib, subprocess, sys
from pathlib import Path
Q, new = Path(__file__).resolve().parents[1], Path(sys.argv[1])
H = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
files = lambda r: {p.relative_to(r).as_posix(): H(p) for x in ('code', 'rehearsal') for p in (r / x).rglob('*') if p.is_file() and '__pycache__' not in p.parts}
before = files(Q)
for k in range(10, 23):
    x = subprocess.run([sys.executable, '-B', '-X', 'utf8', str(Q / 'records' / ('edit%d.py' % k)), str(Q)], capture_output=True, text=True)
    print('edit%d' % k, x.returncode, x.stdout.strip()[-60:], x.stderr.strip()[-300:])
    assert x.returncode == 0
now, want = files(Q), files(new)
print('files here', len(now), 'candidate', len(want), 'different', [k for k in sorted(set(now) | set(want)) if now.get(k) != want.get(k)])
print('changed against before:', [k for k in sorted(now) if before.get(k) != now[k]])
assert now == want
F = Q.parent / 'first_read_fields'
same = [k for k in now if k.startswith('code/') and not k.endswith('41.py')]
other = [k for k in same if not (F / k[5:]).exists() or H(F / k[5:]) != now[k]]
print('registered programs taken over unchanged:', len(same) - len(other), 'not the same bytes in first_read_fields:', other)
