"""Print the keys under one dotted path of a JSON file in one of my own synthetic output folders, with the type and,
for strings only, the value (research 11, 2026-12-23, PC only; synthetic data, window ids 'fixture...').
usage: keys_sub_01.py <folder> <relative json path> <dotted path or ''> [<depth>]"""
import json, sys
from pathlib import Path

doc = json.loads((Path(sys.argv[1]) / sys.argv[2]).read_bytes())
for part in [p for p in sys.argv[3].split('.') if p]:
    doc = doc[int(part)] if isinstance(doc, list) else doc[part]
limit = int(sys.argv[4]) if len(sys.argv) > 4 else 1


def show(x, pad, depth):
    if isinstance(x, dict):
        for k, v in x.items():
            extra = (' = %r' % v[:120]) if isinstance(v, str) else ''
            kind = type(v).__name__ + ('[%d]' % len(v) if isinstance(v, (list, dict)) else '')
            print('%s%s: %s%s' % (pad, k, kind, extra))
            if depth < limit:
                show(v, pad + '  ', depth + 1)


if isinstance(doc, str):
    print(repr(doc[:300]))
else:
    show(doc, '', 1)
