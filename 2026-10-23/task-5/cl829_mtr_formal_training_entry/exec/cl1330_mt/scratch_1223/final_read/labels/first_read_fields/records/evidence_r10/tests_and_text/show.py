import json, sys
from pathlib import Path
f = Path(sys.argv[1])
def shape(x, k='', depth=0):
    if depth > 3: return
    if isinstance(x, dict):
        for q, v in list(x.items())[:14]:
            print('  ' * depth + q, '' if isinstance(v, (dict, list)) else repr(v)[:70], len(v) if isinstance(v, (dict, list)) else '')
            shape(v, q, depth + 1)
for a in sys.argv[2:]:
    h = json.loads((f / a).read_bytes().split(b'\n', 1)[0])
    print('=====', a); shape(h)
