"""Pairs for with_without49.py: of every scenario the last run whose release names exactly the code of <new>, and the last one that names exactly that of <old>. Runs without a
hand-over are left out and counted. Usage: pairs49.py <new code folder> <old code folder> <base folder of the runs>"""
import json
import re
import sys
from hashlib import sha256
from pathlib import Path
code = lambda d: {p.relative_to(d).as_posix(): sha256(p.read_bytes()).hexdigest() for p in Path(d).rglob('*') if p.is_file() and '__pycache__' not in p.parts}
new, old, base = code(sys.argv[1]), code(sys.argv[2]), Path(sys.argv[3])
found, none = {}, []
for run in sorted(base.iterdir(), key=lambda p: (len(p.name), p.name)):
    m = re.fullmatch(r'(.+)_(\d\d)', run.name)
    release = run / 'root/admin/RELEASE.json'
    if not m or not release.exists():
        continue
    named = {k: v if isinstance(v, str) else v['sha256'] for k, v in json.loads(release.read_bytes())['code'].items()}
    which = 'new' if named == new else 'old' if named == old else None
    if which and not list((run / 'root/admin').glob('HANDED_*')):
        none.append(run.name)
    elif which:
        found.setdefault(m[1], {})[which] = run.name
print(' '.join('%s=%s' % (x['new'], x['old']) for k, x in sorted(found.items()) if len(x) == 2))
print('only one of the two:', {k: x for k, x in found.items() if len(x) < 2}, '| without a hand-over:', none, file=sys.stderr)
