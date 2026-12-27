"""Print the key structure (no values) of one seed's projection product (seed.json 'projection') and of the joint
projection record (joint.json extension.projection) from a PC walk output on invented data (research 11, 2026-12-23).
Leaves: type only; a list shows its length and its first item's structure.  usage: shape_proj_01.py <out> <seed>"""
import json, sys
from pathlib import Path

out, seed = Path(sys.argv[1]), sys.argv[2]


def walk(x, path, depth):
    if isinstance(x, dict):
        if depth > 7:
            print(path, 'dict(%d)' % len(x)); return
        if not x:
            print(path, '{}')
        for k in sorted(x):
            walk(x[k], path + '/' + str(k), depth + 1)
    elif isinstance(x, list):
        print(path, 'list(%d)' % len(x), type(x[0]).__name__ if x else '-')
        if x and isinstance(x[0], dict):
            walk(x[0], path + '[0]', depth + 1)
    else:
        print(path, type(x).__name__)


doc = json.loads((out / seed / 'seed.json').read_bytes())
p = dict(doc['projection'])
p.pop('replicates', None)
walk(p, 'seed.projection', 0)
j = json.loads((out / 'joint.json').read_bytes())
walk(j.get('extension', {}).get('projection'), 'joint.extension.projection', 0)
