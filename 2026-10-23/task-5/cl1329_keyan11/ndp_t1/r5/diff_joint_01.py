"""Show where two joint.json files differ (research 11, 2026-12-23, PC only; diagnosis of plan row W1 on walk r10q).
usage: diff_joint_01.py <out a> <out b>
Prints the key paths whose values differ (paths only), and for 'receipts' whether each side equals the sha256 of its own
<seed>/seed.json.  Invented data only."""
import hashlib, json, sys
from pathlib import Path

a, b = Path(sys.argv[1]), Path(sys.argv[2])
ja, jb = json.loads((a / 'joint.json').read_bytes()), json.loads((b / 'joint.json').read_bytes())
paths = []


def walk(x, y, path):
    if type(x) != type(y):
        paths.append(path + ' (type)')
    elif isinstance(x, dict):
        for k in sorted(set(x) | set(y)):
            if k not in x or k not in y:
                paths.append(path + '/' + k + ' (missing on one side)')
            else:
                walk(x[k], y[k], path + '/' + k)
    elif isinstance(x, list):
        if len(x) != len(y):
            paths.append(path + ' (length)')
        else:
            for i, (u, v) in enumerate(zip(x, y)):
                walk(u, v, path + '[%d]' % i)
    elif x != y:
        paths.append(path)


walk(ja, jb, '')
print('differing paths:', paths)
for side, j, root in (('a', ja, a), ('b', jb, b)):
    own = {s: hashlib.sha256((root / s / 'seed.json').read_bytes()).hexdigest() for s in j['receipts']}
    print('receipts %s equal the sha256 of its own seed.json files: %s' % (side, own == j['receipts']))
