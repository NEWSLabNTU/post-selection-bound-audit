"""Every field in which two candidates differ. Usage: cand_diff.py <one> <other>"""
import json, sys
from pathlib import Path
def flat(x, p=''):
    if isinstance(x, dict):
        for k, v in x.items():
            yield from flat(v, p + '/' + k)
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from flat(v, '%s[%d]' % (p, i))
    else:
        yield p, x
a, b = (dict(flat(json.loads(Path(q).read_text('utf-8')))) for q in sys.argv[1:3])
d = [k for k in sorted(set(a) | set(b)) if a.get(k, 'none') != b.get(k, 'none')]
print('fields', len(a), len(b), 'differ', len(d))
for k in d:
    print(k, '|', str(a.get(k, 'not there'))[:12], '|', str(b.get(k, 'not there'))[:12])
