"""CL739 supplement 11 property 2 (identity runs on 241, judged locally on the fetched files): the final package's
readings differ from r5's second run (s09_r5b_*) only in addendum07_sha256, whose value equals the SHA-256 of the
addendum 07 freeze candidate (and not r5's test value).  Must-fail cases built in: another field changed; digest still
the test value.
usage: python -I -B tools/check_readings_final_vs_r5b.py ADDENDUM07 R5B_READINGS FINAL_READINGS [R5B_2 FINAL_2 ...]"""
import copy
import hashlib
import json
import sys

KEY = 'addendum07_sha256'
TEST_VALUE = 'ece1c6bbf56d43e92ac743fda9cff6d7adda48f70b29b8db8021ced4b4248648'


def paths(a, b, p=''):
    out = []
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            if k not in a or k not in b:
                out.append('%s.%s' % (p, k))
            else:
                out += paths(a[k], b[k], '%s.%s' % (p, k))
    elif isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        for i, (x, y) in enumerate(zip(a, b)):
            out += paths(x, y, '%s[%d]' % (p, i))
    elif a != b:
        out.append(p)
    return out


def judge(r5b, fin, want):
    d = paths(r5b, fin)
    return d, d == ['.' + KEY] and fin.get(KEY) == want and fin.get(KEY) != TEST_VALUE and r5b.get(KEY) == TEST_VALUE


want = hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest()
ok_all = True
pairs = list(zip(sys.argv[2::2], sys.argv[3::2]))
for a, b in pairs:
    r5b, fin = json.load(open(a, encoding='utf-8')), json.load(open(b, encoding='utf-8'))
    d, ok = judge(r5b, fin, want)
    ok_all &= ok
    print('CHECK readings %s vs %s observed differing=%s value=%s expected [.%s] = %s %s'
          % (a, b, d, fin.get(KEY), KEY, want, 'PASS' if ok else 'FAIL'))
r5b, fin = json.load(open(pairs[0][0], encoding='utf-8')), json.load(open(pairs[0][1], encoding='utf-8'))
bad = copy.deepcopy(fin); bad['policy'] = str(bad.get('policy')) + 'x'
d1, ok1 = judge(r5b, bad, want)
print('CHECK must_fail_other_field observed differing=%s ok=%s expected ok=False %s' % (d1, ok1, 'PASS' if not ok1 else 'FAIL'))
bad2 = copy.deepcopy(fin); bad2[KEY] = TEST_VALUE
d2, ok2 = judge(r5b, bad2, want)
print('CHECK must_fail_test_value observed differing=%s ok=%s expected ok=False %s' % (d2, ok2, 'PASS' if not ok2 else 'FAIL'))
sys.exit(0 if ok_all and not ok1 and not ok2 else 1)
