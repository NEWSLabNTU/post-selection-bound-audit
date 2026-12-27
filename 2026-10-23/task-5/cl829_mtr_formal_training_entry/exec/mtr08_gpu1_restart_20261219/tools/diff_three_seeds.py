"""Print every key whose value differs between the configurations of seed 06 (a0002), 07 (a0001) and the new 08 (a0002).  No judgement.  usage: python -B diff_three_seeds.py C06 C07 C08"""
import json
import sys


def flat(x, p=''):
    if isinstance(x, dict) and x:
        for k, v in x.items():
            yield from flat(v, p + '.' + k if p else k)
    elif isinstance(x, list) and x:
        for i, v in enumerate(x):
            yield from flat(v, '%s[%d]' % (p, i))
    else:
        yield p, x


c = [dict(flat(json.load(open(p, encoding='utf-8')))) for p in sys.argv[1:4]]
keys = sorted(set().union(*c))
print('KEYS', [len(x) for x in c])
for k in keys:
    v = [x.get(k, '<absent>') for x in c]
    if not v[0] == v[1] == v[2]:
        print(k)
        for s, x in zip(('06', '07', '08'), v):
            print('   %s %s' % (s, json.dumps(x, ensure_ascii=False)))
