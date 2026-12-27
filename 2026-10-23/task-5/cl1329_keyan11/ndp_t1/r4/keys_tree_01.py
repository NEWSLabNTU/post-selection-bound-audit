"""Print the key tree (names and value types, no values) of JSON files in one of my own synthetic output folders
(research 11, 2026-12-23, PC only; window ids 'fixture...', no real data).
usage: keys_tree_01.py <folder> <relative json path> [<depth>]"""
import json, sys
from pathlib import Path


def walk(x, depth, pad, limit):
    if isinstance(x, dict):
        for k in x:
            v = x[k]
            kind = type(v).__name__ + ('[%d]' % len(v) if isinstance(v, (list, dict)) else '')
            print('%s%s: %s' % (pad, k, kind))
            if depth < limit and isinstance(v, dict):
                walk(v, depth + 1, pad + '  ', limit)
            if depth < limit and isinstance(v, list) and v and isinstance(v[0], dict):
                print(pad + '  [0]:')
                walk(v[0], depth + 1, pad + '    ', limit)


root = Path(sys.argv[1])
doc = json.loads((root / sys.argv[2]).read_bytes())
walk(doc, 0, '', int(sys.argv[3]) if len(sys.argv) > 3 else 3)
