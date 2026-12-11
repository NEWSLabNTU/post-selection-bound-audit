"""CL992 design page: AutoBot WOMD registered readings (opened 2026-12-06 12:58) read from READINGS.json; writes nothing.
usage: python -I -B design_numbers.py <READINGS.json> [--keys]
--keys prints the key tree (depth 3) only. Without it, prints every leaf whose path names W1-W4 or Delta,
then the 95% band half-widths and their ratio to Delta_W for W4 and W2 when those leaves are found.
"""
import json, sys

d = json.load(open(sys.argv[1], encoding='utf-8'))

def tree(o, p='', depth=0):
    if depth > 3:
        return
    if isinstance(o, dict):
        for k, v in o.items():
            print('  ' * depth + str(k), type(v).__name__)
            tree(v, p + '/' + str(k), depth + 1)

if '--keys' in sys.argv:
    tree(d)
    raise SystemExit(0)

hits = []
def walk(o, p):
    if isinstance(o, dict):
        for k, v in o.items():
            walk(v, p + '/' + str(k))
    elif isinstance(o, list) and all(not isinstance(x, (dict, list)) for x in o):
        hits.append((p, o))
    elif isinstance(o, list):
        for i, v in enumerate(o):
            walk(v, p + '/' + str(i))
    else:
        hits.append((p, o))
walk(d, '')
for p, v in hits:
    if any(t in p for t in ('W1', 'W2', 'W3', 'W4', 'delta', 'Delta')):
        print('LEAF', p, json.dumps(v))
