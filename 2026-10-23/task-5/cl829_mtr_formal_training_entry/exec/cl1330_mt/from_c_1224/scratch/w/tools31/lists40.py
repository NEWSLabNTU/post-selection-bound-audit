import json, sys
from pathlib import Path
def walk(x, at=''):
    if isinstance(x, dict):
        for k, v in x.items():
            yield from walk(v, at + '/' + str(k))
    elif isinstance(x, list):
        if len(x) > 5: yield at, len(x), str(x[:3])[:200]
        for v in x: yield from walk(v, at + '[]')
seen = set()
for f in sys.argv[1:]:
    for p in Path(f).glob('*.json'):
        for w in walk(json.loads(p.read_bytes())):
            if w[0] not in seen: seen.add(w[0]); print(p.name, *w)
