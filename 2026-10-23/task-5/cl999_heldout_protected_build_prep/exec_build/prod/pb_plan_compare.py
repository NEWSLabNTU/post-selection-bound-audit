"""CL999B supplement 04, on 241: compare two plan files written by pb_make_plan(_v2).py.
usage: python -I -B pb_plan_compare.py keys A B EXPECTED   top-level keys whose values differ; exit 0 only if they are
                                                          exactly the comma-separated EXPECTED ('-' = none)
       python -I -B pb_plan_compare.py get A KEY          print the value of one top-level key (exit 2 if absent)
Prints key names and the one requested value only.
"""
import json, sys

mode = sys.argv[1]
if mode == 'keys':
    a, b, exp = sys.argv[2:5]
    pa, pb = json.load(open(a, encoding='utf-8')), json.load(open(b, encoding='utf-8'))
    diff = sorted(k for k in set(pa) | set(pb) if pa.get(k, None) != pb.get(k, None) or (k in pa) != (k in pb))
    want = [] if exp == '-' else sorted(exp.split(','))
    print('PLANCMP keys differing: %s; expected: %s; %s' % (','.join(diff) or '-', ','.join(want) or '-',
                                                            'EQUAL' if diff == want else 'NOT EQUAL'))
    sys.exit(0 if diff == want else 1)
elif mode == 'get':
    a, key = sys.argv[2:4]
    p = json.load(open(a, encoding='utf-8'))
    if key not in p:
        print('PLANCMP %s absent' % key); sys.exit(2)
    print('PLANCMP %s %s' % (key, json.dumps(p[key])))
else:
    print('usage error'); sys.exit(3)
