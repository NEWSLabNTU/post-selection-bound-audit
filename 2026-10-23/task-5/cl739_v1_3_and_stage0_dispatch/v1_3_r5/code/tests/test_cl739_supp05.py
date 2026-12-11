"""CL739 supplement 05 tests: P18 grid check before derivation, P19 machine-readable feasibility record.
Run from the v1.3 r2 code directory together with P03:
  python -B -m unittest -v tests.test_cl739_supp05 tests.test_cl739_r2.P03FamilyOne
"""
import os
import shutil
import unittest

import numpy as np

from tests.test_cl739_r2 import Base, INPUTS, RPL, check

FEAS = os.path.join(INPUTS, 'FEASIBILITY_RECORD_MACHINE.md')


class P18GridCheck(Base):
    def copy_feat(self, name):
        d = os.path.join(self.tmp, name)
        shutil.copytree(self.feat, d)
        return d

    def windows(self):
        import csv
        with open(os.path.join(self.feat, 'windows_index.csv'), newline='', encoding='utf-8') as f:
            return list(csv.DictReader(f))

    def run_refused(self, feat, tag):
        out = self.out(tag)
        try:
            a = self.args(out)
            a[a.index('--features') + 1] = feat
            RPL.main(a)
            return 'ran', out
        except RPL.Refused as e:
            return 'Refused: %s' % e, out

    def test_fixture_passes(self):
        n = RPL.grid_check(self.feat)
        out = self.out('p18ok')
        rc = self.run_group(out, policy='P_del', form='del', level=0)
        self.assertTrue(check('P18.pass', (n, rc), (self.dev.n_repl, 0), n == self.dev.n_repl and rc == 0))

    def test_reordered_window_refused(self):
        w = next(r for r in self.windows() if int(r['L_w']) >= 2)
        d = self.copy_feat('feat_reorder')
        p = os.path.join(d, 'index_oi.npy')
        idx = np.load(p)
        a0, L = int(w['row_offset']), int(w['L_w'])
        idx[[a0, a0 + L]] = idx[[a0 + L, a0]]            # swap (o=1, i=0) with (o=2, i=0): not o-major any more
        np.save(p, idx)
        got, out = self.run_refused(d, 'p18re')
        ok = got.startswith('Refused: grid check: window %s' % w['widx']) and not os.path.exists(out)
        self.assertTrue(check('P18.reorder_must_fail', got[:90], 'Refused: grid check, no output', ok))

    def test_deleted_row_refused(self):
        w = next(r for r in self.windows() if int(r['L_w']) >= 2)
        d = self.copy_feat('feat_delete')
        p = os.path.join(d, 'index_oi.npy')
        idx = np.load(p)
        np.save(p, np.delete(idx, int(w['row_offset']) + 1, axis=0))
        got, out = self.run_refused(d, 'p18del')
        ok = got.startswith('Refused: grid check: index_oi has shape') and not os.path.exists(out)
        self.assertTrue(check('P18.delete_must_fail', got[:90], 'Refused: grid check, no output', ok))


class P19FeasibilityRecord(Base):
    def lines_variant(self, name, transform):
        txt = open(FEAS, encoding='utf-8').read().splitlines()
        p = os.path.join(self.tmp, name)
        with open(p, 'w', encoding='utf-8') as f:
            f.write('\n'.join(transform(txt)) + '\n')
        return p

    def test_record_parses_and_family2_refused(self):
        feas = RPL.feasibility(FEAS)
        res = []
        for pol, form in (('G_direct', 'main'), ('P_del', 'del')):
            out = self.out('p19f2')
            try:
                RPL.main(self.args(out, policy=pol, form=form, level=0, family=2, draw=1,
                                   extra=['--feasibility-record', FEAS]))
                res.append('ran')
            except RPL.Refused as e:
                res.append('Refused' if '不可行' in str(e) else 'other: %s' % e)
        out = self.out('p19f1')
        rc = RPL.main(self.args(out, policy='P_del', form='del', level=0, extra=['--feasibility-record', FEAS]))
        ok = feas == {'G_direct': False, 'P_del': False} and res == ['Refused', 'Refused'] and rc == 0
        self.assertTrue(check('P19.parse', (feas, res, rc), ({'G_direct': False, 'P_del': False}, ['Refused', 'Refused'], 0), ok))

    def test_duplicate_or_missing_line_refused(self):
        dup = self.lines_variant('feas_dup.md', lambda t: t + [x for x in t if x.startswith('CL739-FAMILY2 P_del:')])
        mis = self.lines_variant('feas_mis.md', lambda t: [x for x in t if not x.startswith('CL739-FAMILY2 G_direct:')])
        got = []
        for p in (dup, mis):
            try:
                RPL.feasibility(p)
                got.append('parsed')
            except RPL.Refused:
                got.append('Refused')
        self.assertTrue(check('P19.dup_missing_must_fail', got, ['Refused', 'Refused'], got == ['Refused', 'Refused']))


if __name__ == '__main__':
    unittest.main()
