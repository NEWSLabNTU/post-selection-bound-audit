set -eu
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
"$py" -I -B - <<'PYEOF'
from collections import Counter
from pathlib import Path
import hashlib
import json
import re

root = Path('/mnt/evo/thsxw/cl436_a_dev35')
plan = (root / 'bindings/source_plan.json').read_bytes()
if hashlib.sha256(plan).hexdigest() != '4b5b6f6b7af64df70d64a603accdae9d57291fbef4f9ec5c4bade3d2b597bf31':
    raise SystemExit('source plan digest')
cfg = json.loads(plan)['inputs']
name, expected = cfg['excluded']
p = Path(cfg['formal_root']) / name
if p.resolve(strict=True) != p:
    raise SystemExit('source path alias')
raw = p.read_bytes()
if hashlib.sha256(raw).hexdigest() != expected:
    raise SystemExit('source metadata digest')
counts = Counter()
for line in raw.splitlines():
    r = json.loads(line)
    f = r.get('function')
    token = f if isinstance(f, str) and re.fullmatch(r'[A-Za-z_][A-Za-z0-9_]{0,63}|<[A-Za-z_][A-Za-z0-9_]{0,63}>', f) else '<unreported>'
    src = r.get('file')
    basename = (Path(src).name if isinstance(src, str) else '')
    origin = basename if re.fullmatch(r'[A-Za-z_][A-Za-z0-9_.]{0,48}', basename) else '<unreported>'
    number = r.get('line')
    if type(number) is not int or not 0 < number < 10000:
        number = 0
    counts[(token, origin, number)] += 1
print(json.dumps({'frames': [{'function': f, 'producer_file_basename': src, 'line': n, 'count': count}
                             for (f, src, n), count in sorted(counts.items())]}, sort_keys=True))
PYEOF
