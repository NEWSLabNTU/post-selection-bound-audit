"""Key names and types of a JSON file, no values except those whose key path matches the given regex."""
import json, re, sys
sys.stdout.reconfigure(encoding='utf-8', errors='backslashreplace')
d = json.load(open(sys.argv[1], encoding='utf-8'))
show = re.compile(sys.argv[2]) if len(sys.argv) > 2 else None
depth = int(sys.argv[3]) if len(sys.argv) > 3 else 4
def go(x, at, n):
    if isinstance(x, dict):
        for k, v in list(x.items())[:60]:
            p = at + '/' + k
            if isinstance(v, (dict, list)):
                print(p, type(v).__name__, len(v))
                if n: go(v, p, n - 1)
            else: print(p, repr(v)[:300] if show and show.search(p) else type(v).__name__)
    elif isinstance(x, list):
        for i, v in enumerate(x[:4]):
            p = at + '/%d' % i
            if isinstance(v, (dict, list)): go(v, p, n - 1) if n else None
            else: print(p, repr(v)[:300] if show and show.search(p) else type(v).__name__)
go(d, '', depth)
