"""CL739 supplement 11: P34F, revision of P34 (tests/test_cl739_supp09_r3_fix1.py P34NormalCaseVsR4, unchanged in the
package and not run on the final package).  Kept OUTSIDE the package (the package may differ from r5 in two files only).
The only exemption: in supp07_readings.json the key addendum07_sha256 differs from r4, because the final package binds
the addendum 07 freeze candidate; its value must equal the SHA-256 of the package copy inputs/addendum07_bound.md and
must not be r4's test value.  Everything else as P34: every r4 file byte-identical in the final run except the
readings file, whose JSON must be equal apart from that one key; no extra files.
Run with the final code tree as the working directory and this file's directory on PYTHONPATH:
  cd CODE_FINAL && PYTHONPATH=TOOLS python -B -m unittest -v test_cl739_supp11_p34
Environment: CL739_V13R4_CODE (r4 tree)."""
import json
import os

from tests.test_cl739_r2 import check
from tests import test_cl739_supp08_r2 as T8
from tests.test_cl739_supp08_r2 import CODE, NAME, S8Base, run_entry
from cl162 import run_planted as RPL

R4 = os.environ.get('CL739_V13R4_CODE', os.path.join(CODE, '..', '..', 'v1_3_r4', 'code'))
TEST_VALUE = 'ece1c6bbf56d43e92ac743fda9cff6d7adda48f70b29b8db8021ced4b4248648'
KEY = 'addendum07_sha256'


def readings_diff(a, b):
    """Top-level and nested keys whose values differ (dot paths)."""
    out = []

    def walk(x, y, p):
        if isinstance(x, dict) and isinstance(y, dict):
            for k in sorted(set(x) | set(y)):
                if k not in x or k not in y:
                    out.append('%s.%s' % (p, k))
                else:
                    walk(x[k], y[k], '%s.%s' % (p, k))
        elif x != y:
            out.append(p)
    walk(a, b, '')
    return out


def judge(o4, o5, bound_sha):
    diff, extra = T8.same_05(o4, o5)
    r4 = json.load(open(os.path.join(o4, NAME), encoding='utf-8'))
    r5 = json.load(open(os.path.join(o5, NAME), encoding='utf-8'))
    rd = readings_diff(r4, r5)
    return {'non_readings_diff': [f for f in diff if f != NAME], 'extra': extra, 'readings_diff': rd,
            'value': r5.get(KEY), 'ok': [f for f in diff if f != NAME] == [] and extra == [] and rd == ['.' + KEY]
            and r5.get(KEY) == bound_sha and r5.get(KEY) != TEST_VALUE and r4.get(KEY) == TEST_VALUE}


class P34FFinalVsR4(S8Base):
    def test_identity_outputs_equal_r4_except_addendum07_digest(self):
        self.assertTrue(os.path.isdir(os.path.join(R4, 'cl162')), 'set CL739_V13R4_CODE')
        bound = RPL.sha256_file(RPL.ADDENDUM07_BOUND)
        res = {}
        for pol, form in (('G_direct', 'main'), ('P_del', 'del')):
            o4, o5 = self.out('p34Fr4'), self.out('p34Ffinal')
            rc4, _, _ = run_entry(R4, self.ident_args(o4, pol, form))
            rc5, _, _ = run_entry(CODE, self.ident_args(o5, pol, form))
            j = judge(o4, o5, bound)
            res[pol] = j
            check('P34F.%s' % pol, dict(j, rc=(rc4, rc5)), 'rc (0, 0); only .%s differs, = package copy %s, not the '
                  'test value' % (KEY, bound[:8]), j['ok'] and (rc4, rc5) == (0, 0))
        self.assertTrue(all(v['ok'] for v in res.values()), res)
        # must fail 1: any other field of the readings differs
        f = os.path.join(o5, NAME)
        d = json.load(open(f, encoding='utf-8'))
        keep = dict(d)
        d['policy'] = d['policy'] + 'x'
        open(f, 'w', encoding='utf-8').write(json.dumps(d, indent=1, sort_keys=True, ensure_ascii=False) + '\n')
        j1 = judge(o4, o5, bound)
        self.assertTrue(check('P34F.must_fail_other_field', j1['readings_diff'], 'more than .%s' % KEY, not j1['ok']))
        # must fail 2: the digest is still the test value
        keep[KEY] = TEST_VALUE
        open(f, 'w', encoding='utf-8').write(json.dumps(keep, indent=1, sort_keys=True, ensure_ascii=False) + '\n')
        j2 = judge(o4, o5, bound)
        self.assertTrue(check('P34F.must_fail_test_value', j2['value'], 'not the test value', not j2['ok']))
