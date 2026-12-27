import json, sys
from pathlib import Path
d = json.loads(Path(sys.argv[1]).read_bytes())
def show(x, name, depth):
    if isinstance(x, dict) and depth < int(sys.argv[2]):
        for k, v in x.items():
            show(v, name + '/' + k, depth + 1)
    else:
        print(name, '=', str(x)[:230])
for k, v in d.items():
    if k != 'seeds':
        show(v, k, 0)
show(d['seeds']['20261006'], 'seeds/06', 0)
