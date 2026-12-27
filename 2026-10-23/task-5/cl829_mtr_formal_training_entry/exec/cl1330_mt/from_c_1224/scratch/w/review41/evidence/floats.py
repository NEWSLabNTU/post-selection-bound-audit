"""Which keys of the administrative files hold a number that is not a whole one? Reads only."""
import json, re, sys
from pathlib import Path
def walk(x, at):
    if isinstance(x, dict):
        for k, v in x.items(): yield from walk(v, at + '/' + re.sub(r'2026100\d', '<seed>', str(k)))
    elif isinstance(x, list):
        for v in x: yield from walk(v, at + '/*')
    elif isinstance(x, float): yield at
for run in sys.argv[1:]:
    seen = {}
    for p in sorted((Path(run) / 'root/admin').iterdir()):
        if p.name in ('LOCK', 'RELEASE.json') or p.suffix == '.err' or p.name.startswith('ALIVE'): continue
        for line in p.read_text('utf-8').splitlines():
            try: x = json.loads(line)
            except ValueError: seen.setdefault('not json ' + p.name, 0); continue
            for at in walk(x, re.sub(r'[_\d]+', '_', p.name)): seen[at] = seen.get(at, 0) + 1
    print(Path(run).parts[-3:], json.dumps(seen, indent=1))
