"""Where do the records of the entry and of the direct route differ? Prints key paths, count and largest difference."""
import json, sys
from pathlib import Path
A, B = Path(sys.argv[1]), Path(sys.argv[2])
def walk(a, b, at=''):
    if type(a) is dict and type(b) is dict and set(a) == set(b):
        for k in a: yield from walk(a[k], b[k], at + '/' + str(k))
    elif type(a) is list and type(b) is list and len(a) == len(b):
        for i, (x, y) in enumerate(zip(a, b)): yield from walk(x, y, at + '/' + str(i))
    elif a != b: yield at, a, b
for seed, arm in ((20261006, 'F_profile'), (20261006, 'F_statistics'), (20261008, 'C_profile'), (20261008, 'F_statistics')):
    x, y = (A / ('records_%d/stage_01' % seed) / arm).read_bytes(), (B / str(seed) / arm).read_bytes()
    try:
        x, y = ([json.loads(k) for k in z.splitlines() if k[:1] in b'{['] for z in (x, y))
    except ValueError as e:
        print(seed, arm, 'not json', x[:80]); continue
    d = list(walk(x, y))
    print(seed, arm, 'differences', len(d), 'largest', max((abs(a - b) for _, a, b in d if type(a) is float and type(b) is float), default=None))
    for at, a, b in d[:6]: print('   ', at, a, b)
