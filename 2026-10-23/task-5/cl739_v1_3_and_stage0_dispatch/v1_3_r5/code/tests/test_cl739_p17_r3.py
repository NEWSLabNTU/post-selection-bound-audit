"""CL739 P17 r3 (supplement 02 r2): family-2 retention against the overlap expectation; must-fail case = family 1.
Supersedes P17 of tests/test_cl739_r2.py for this property only (records/local_tests_run2.out keeps its output).
Predicted family-1 z (before this run): records/predict_p17_z_run1.json (slot -311.9, cand -28.4).

Run from the v1.3 code directory:  python -B -m unittest -v tests.test_cl739_p17_r3
"""
import csv
import json
import os
import unittest

from tests.test_cl739_r2 import Base, S0, check

PRED = {'slot': -311.90742561799846, 'cand': -28.353096663206284}


class P17r3OverlapExpectation(Base):
    def test_expectation_family1_fails(self):
        draws = 19
        out = self.out('p17r3')
        rc = S0.main(['--features', self.feat, '--object-ids', self.ids, '--out', out, '--draws', str(draws)])
        st = json.load(open(os.path.join(out, 'stage0.json'), encoding='utf-8'))['retention']
        dev, ob = self.dev, self.objects
        pairs, _ = S0.adjacent_pairs(dev, ob)
        sw = {0: 0.0, 1: 0.0}
        n_int = {0: 0, 1: 0}
        for e, e2 in pairs:
            for role in (0, 1):
                a = set(ob.ids(int(dev.widx[e]), role)) if dev.repl[e] else set()
                b = set(ob.ids(int(dev.widx[e2]), role)) if dev.repl[e2] else set()
                if a | b:
                    sw[role] += len(a & b) * len(a & b) / len(a | b)
                    n_int[role] += len(a & b)
        with open(os.path.join(out, 'overlap_pairs.csv'), newline='', encoding='utf-8') as f:
            n_rows = sum(1 for _ in csv.DictReader(f))
        oks = []
        for role, nm in ((0, 'slot'), (1, 'cand')):
            c = st['family2_expected_check'][nm]
            okE = abs(c['family2']['expected'] - draws * sw[role]) <= 1e-9 * max(1.0, draws * sw[role])
            ok2 = c['family2']['consistent'] is True
            z1 = c['family1']['z']
            ok1 = c['family1']['consistent'] is False and (z1 < 0) == (PRED[nm] < 0)
            okN = st['overlap'][nm]['sum_intersection'] == n_int[role] == st['N_r'][nm]
            oks.append(okE and ok2 and ok1 and okN)
            check('P17r3.%s' % nm,
                  {'family2': (c['family2']['actual'], round(c['family2']['expected'], 3), round(c['family2']['z'], 3)),
                   'family1': (c['family1']['actual'], round(c['family1']['expected'], 3), round(z1, 3)),
                   'old05_descriptive': (c['old05_superseded']['actual'], round(c['old05_superseded']['expected'], 3),
                                         round(c['old05_superseded']['z'], 3)),
                   'predicted_family1_z': round(PRED[nm], 3)},
                  'family2 |z|<=4; family1 |z|>4 same sign as predicted', oks[-1])
        ok = rc == 0 and all(oks) and n_rows == len(pairs)
        self.assertTrue(check('P17r3.all', (rc, oks, n_rows), (0, [True, True], len(pairs)), ok))


if __name__ == '__main__':
    unittest.main()
