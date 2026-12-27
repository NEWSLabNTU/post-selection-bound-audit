"""KEYS33.txt: every name a complete seed must have. Taken from what NDPNet's program (projected.py 5fb6d2b0, registered
dev35 files) returns for the cells MTR has: point, companion of top1 and min6 over deletions, intervals. No arguments."""
import sys
from pathlib import Path

from ndpnet33 import d, theirs


def leaves(x, at):
    if isinstance(x, dict) and x:
        for k, v in x.items():
            yield from leaves(v, at + '/' + k)
    else:
        yield at


pairs = [[(i + j) % d.n for j in range(1, 21)] for i in range(d.n)]
x = theirs(d.SEEDS[0], 6, True, pairs)[0]
x = dict(point=x['point'], intervals=x['intervals'],
         companion={m: {g: x['companion'][m][g] for g in ('delete', 'legal_delete')} for m in ('top1', 'min6')})
names = sorted(p for k in x for p in leaves(x[k], k))
(Path(__file__).resolve().parent / 'KEYS33.txt').write_text('\n'.join(names) + '\n', 'utf-8', newline='\n')
print(len(names), 'names')
sys.exit(0)
