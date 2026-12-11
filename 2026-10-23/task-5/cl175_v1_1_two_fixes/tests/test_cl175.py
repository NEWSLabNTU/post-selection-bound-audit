"""CL175: the two new v1.1 reader tests (header read once; real table must hold exactly three systems).

Builds on the CL173 test fixture (tests.test_cl173.Base: features, cache, synthetic table, reverse -> slices ->
assembled synthetic and real-marked tables).  Run from the CL173 code directory:
  CL162_CODE=<v1.0 code> CL162_V11_CODE=<CL175 v1.1 code> CL173_V11_LABELS=<CL173 v1.1 labels.py> \
  python -B -m unittest -v test_cl175          (with this file's directory on PYTHONPATH)
The CL173 version of labels.py is loaded only to show that the same inputs were accepted before the change.
"""
import importlib.util
import json
import os
import shutil
import unittest

import numpy as np

from tests import test_cl173 as T173

LB11 = T173.LB11                                     # CL175 v1.1 (CL162_V11_CODE)
OLD = os.environ.get('CL173_V11_LABELS')


def load_old():
    spec = importlib.util.spec_from_file_location('cl162_v11_cl173_labels', OLD)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class SwapAfterParse:
    """Stands in for a module's `json`: after the first parse it overwrites `target` with `new_bytes`
    (the external review's case: the header file is replaced between parsing and the SHA comparison)."""

    def __init__(self, target, new_bytes):
        self.target, self.new_bytes, self.done = target, new_bytes, False

    def __getattr__(self, name):
        return getattr(json, name)

    def _swap(self):
        if not self.done:
            with open(self.target, 'wb') as f:
                f.write(self.new_bytes)
            self.done = True

    def load(self, f, *a, **k):
        r = json.load(f, *a, **k)
        self._swap()
        return r

    def loads(self, s, *a, **k):
        r = json.loads(s, *a, **k)
        self._swap()
        return r


def write_header(d, h):
    T173.CM.dump_json(os.path.join(d, 'HEADER.json'), h)


class HeaderReadOnce(T173.Base):
    def setUp(self):
        os.environ.pop(LB11.REAL_UNLOCK_ENV, None)
        self.hb_B = open(os.path.join(self.real, 'HEADER.json'), 'rb').read()      # table B: the one unlocked
        self.u_B = self.unlock(self.real, 'u_B.json')

    def table_A(self, name):
        """Self-consistent table A: same arrays as B, header differs only by an extra key."""
        d = os.path.join(self.tmp, name)
        shutil.copytree(self.real, d)
        h = json.loads(self.hb_B.decode('utf-8'))
        h['note'] = 'table A'
        write_header(d, h)
        return d

    def test_unlock_names_B_but_disk_holds_A(self):
        d = self.table_A('hdrA_plain')
        with self.assertRaisesRegex(LB11.LabelRefused, 'names a different label table'):
            LB11.open_label_table(d, self.feat, real_unlock=self.u_B)

    def test_swap_between_parse_and_compare(self):
        d = self.table_A('hdrA_swap_new')
        stub = SwapAfterParse(os.path.join(d, 'HEADER.json'), self.hb_B)
        real_json = LB11.json
        LB11.json = stub
        try:
            with self.assertRaisesRegex(LB11.LabelRefused, 'names a different label table'):
                LB11.open_label_table(d, self.feat, real_unlock=self.u_B)
        finally:
            LB11.json = real_json
        self.assertTrue(stub.done)

    @unittest.skipUnless(OLD, 'CL173_V11_LABELS not set')
    def test_swap_was_accepted_by_the_cl173_version(self):
        old = load_old()
        d = self.table_A('hdrA_swap_old')
        stub = SwapAfterParse(os.path.join(d, 'HEADER.json'), self.hb_B)
        old.json = stub
        r = old.open_label_table(d, self.feat, real_unlock=self.u_B)
        self.assertEqual(r['header'].get('note'), 'table A')      # the parsed header was A, the SHA was B's


class ExactlyThreeSystems(T173.Base):
    def setUp(self):
        os.environ.pop(LB11.REAL_UNLOCK_ENV, None)

    def four_system_table(self, name, which):
        d = os.path.join(self.tmp, name)
        shutil.copytree(self.real, d)
        h = json.load(open(os.path.join(d, 'HEADER.json'), encoding='utf-8'))
        for n in which:
            p = os.path.join(d, n + '.npy')
            a = np.load(p)
            a4 = np.ascontiguousarray(np.concatenate([a, a[2:3]], axis=0))   # a fourth "system" (copy of system 3)
            np.save(p, a4, allow_pickle=False)
            h['arrays'][n] = {'sha256': T173.CM.sha256_file(p), 'shape': list(a4.shape), 'dtype': str(a4.dtype)}
        write_header(d, h)                          # slices 0..2 still bound correctly
        return d, self.unlock(d, name + '.json')

    def test_all_arrays_four_systems_refused(self):
        d, u = self.four_system_table('four_all', T173.CM.ARRAYS)
        with self.assertRaisesRegex(LB11.LabelRefused, 'first dimension'):
            LB11.open_label_table(d, self.feat, real_unlock=u)

    def test_each_single_array_four_systems_refused(self):
        for n in T173.CM.ARRAYS:
            d, u = self.four_system_table('four_' + n, (n,))
            with self.assertRaisesRegex(LB11.LabelRefused, 'real label table %s has first dimension' % n, msg=n):
                LB11.open_label_table(d, self.feat, real_unlock=u)

    @unittest.skipUnless(OLD, 'CL173_V11_LABELS not set')
    def test_four_systems_were_accepted_by_the_cl173_version(self):
        old = load_old()
        d, u = self.four_system_table('four_all_old', T173.CM.ARRAYS)
        r = old.open_label_table(d, self.feat, real_unlock=u)
        self.assertEqual(r['D'].shape[0], 4)
        for n in T173.CM.ARRAYS:
            d1, u1 = self.four_system_table('four_old_' + n, (n,))
            self.assertEqual(old.open_label_table(d1, self.feat, real_unlock=u1)[n].shape[0], 4)

    def test_untouched_real_table_still_accepted(self):
        r = LB11.open_label_table(self.real, self.feat, real_unlock=self.unlock(self.real, 'u_ok.json'))
        self.assertEqual(r['D'].shape[0], 3)


if __name__ == '__main__':
    unittest.main()
