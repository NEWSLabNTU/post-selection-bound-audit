"""Diagnose compare_r6q P6 failure: per file, whether a flag name occurs and where lists longer than 3 sit."""
import json, sys
from pathlib import Path
FIELDS = ('N6_abstain', 'S_eligible')
def lists(x, path, out):
    if isinstance(x, dict):
        for k, v in x.items(): lists(v, path + '/' + str(k), out)
    elif isinstance(x, list):
        if len(x) > 3: out.append((path, len(x)))
        for i, v in enumerate(x): lists(v, path + '[%d]' % i, out)
for name in ('joint.json', 'restricted_summary.json'):
    b = (Path(sys.argv[1]) / name).read_bytes()
    found = []
    lists(json.loads(b), '', found)
    print(name, '| flag names present:', [f for f in FIELDS if f.encode() in b], '| lists > 3:', len(found))
    for p, n in found[:12]: print('   ', p, n)
