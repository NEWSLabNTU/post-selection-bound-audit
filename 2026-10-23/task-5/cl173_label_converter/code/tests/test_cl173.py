"""CL173 unit tests on a small synthetic fixture (no real data).

Run from the CL173 code directory:
  CL162_CODE=<v1.0 code dir> CL162_V11_CODE=<v1.1 code dir> python -B -m unittest -v tests.test_cl173
"""
import importlib.util
import json
import os
import shutil
import sys
import tempfile
import unittest

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
V10 = os.environ.get('CL162_CODE', os.path.join(ROOT, '..', '..', 'cl162_policy_pipeline_code', 'code'))
V11 = os.environ.get('CL162_V11_CODE', os.path.join(ROOT, '..', 'v1_1', 'code'))
sys.path.insert(1, V10)

from cl162 import labels as LB10                     # noqa: E402  frozen v1.0
from cl173 import assemble as AS                     # noqa: E402
from cl173 import common as CM                       # noqa: E402
from cl173 import convert as CV                      # noqa: E402
from cl173 import reverse as RV                      # noqa: E402


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


LB11 = load_module('cl162_v11_labels', os.path.join(V11, 'cl162', 'labels.py'))
T162 = load_module('cl162_v10_tests', os.path.join(V10, 'tests', 'test_cl162.py'))


def make_cache(root, feat):
    cache = os.path.join(root, 'cache')
    os.makedirs(os.path.join(cache, 'meta'))
    ev = CV.read_csv_dicts(os.path.join(feat, 'eval_windows.csv'))
    lines = []
    for k, r in enumerate(ev):
        L = int(r['L_w'])
        meta = {'slot_ids': ['ego'] + ['%d' % (100 * k + s) for s in range(1, 15)],
                'cand_ids': ['c%d_%d' % (k, 7 - i) for i in range(L)], 'N_w': int(r['N_w']), 'L_w': L}
        p = os.path.join(cache, 'meta', '%04d.json' % k)
        with open(p, 'w', encoding='utf-8') as f:
            json.dump(meta, f)
        lines.append(json.dumps({'window_id': r['window_id'], 'meta_file': 'meta/%04d.json' % k,
                                 'meta_sha256': CM.sha256_file(p)}))
    with open(os.path.join(cache, 'WINDOWS.jsonl'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')
    with open(os.path.join(cache, 'HEADER.json'), 'w', encoding='utf-8') as f:
        json.dump({'fixture': True}, f)
    return cache


def consistent_table(root, feat, seed=11):
    """Synthetic table with the generator's switch convention (-1 where no positive Top-1 swap gain)."""
    rng = np.random.Generator(np.random.PCG64(seed))
    ev = CV.read_csv_dicts(os.path.join(feat, 'eval_windows.csv'))
    wi = CV.read_csv_dicts(os.path.join(feat, 'windows_index.csv'))
    n_oi = sum(int(r['n_rows']) for r in wi)
    n_o, n = 14 * len(wi), len(ev)
    D = rng.normal(-5, 30, (3, 3, n_oi)) * (1 + 0.3 * rng.standard_t(2, (3, 3, n_oi)))
    G = rng.normal(-5, 20, (3, 3, n_o))
    J = rng.uniform(500, 1500, (3, 3, n))
    S = rng.integers(0, 2, (3, n)).astype(np.int8)
    off = {int(r['widx']): (int(r['row_offset']), int(r['n_rows'])) for r in wi}
    for s in range(3):
        for e, r in enumerate(ev):
            w = int(r['widx'])
            if w < 0 or D[s, 0, off[w][0]:off[w][0] + off[w][1]].max() <= 0.0:
                S[s, e] = -1
    path = os.path.join(root, 'labels_c')
    LB10.write_label_table(path, {'D': D, 'Gdel': G, 'JS0': J, 'switch': S}, {'generator': {'kind': 'cl173 fixture'}},
                           feat)
    return path


def sources_of(d):
    return {k: {'path': os.path.join(d, f), 'sha256': CM.sha256_file(os.path.join(d, f))}
            for k, f in (('actions_csv', 'actions.csv'), ('windows_csv', 'windows.csv'), ('store', 'store.npz'))}


class Base(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix='cl173t_')
        cls.feat, _ = T162.make_fixture(cls.tmp)
        cls.cache = make_cache(cls.tmp, cls.feat)
        cls.table = consistent_table(cls.tmp, cls.feat)
        cls.rev, cls.sl = [], {'synthetic': [], 'real': []}
        for s in range(3):
            d = os.path.join(cls.tmp, 'rev%d' % s)
            RV.reverse(cls.table, s, cls.feat, cls.cache, d)
            cls.rev.append(d)
            arrays, info = CV.build_slice(CM.SYSTEMS[s], *(os.path.join(d, f) for f in ('actions.csv', 'windows.csv',
                                                                                         'store.npz')),
                                          cls.cache, cls.feat)
            for kind in ('synthetic', 'real'):
                o = os.path.join(cls.tmp, 'slice_%s_%d' % (kind, s))
                CV.write_slice(o, CM.SYSTEMS[s], kind, arrays, sources_of(d), cls.feat, info)
                cls.sl[kind].append(o)
        cls.syn = os.path.join(cls.tmp, 'assembled_syn')
        AS.assemble(cls.sl['synthetic'], cls.feat, cls.syn, 'synthetic')
        cls.real = os.path.join(cls.tmp, 'assembled_real')
        AS.assemble(cls.sl['real'], cls.feat, cls.real, 'real')

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def unlock(self, table, name='unlock.json', sha=None, **extra):
        p = os.path.join(self.tmp, name)
        h = json.load(open(os.path.join(table, 'HEADER.json'), encoding='utf-8'))
        u = {'format': LB11.REAL_UNLOCK_FORMAT, 'accept_real_labels': True,
             'label_header_sha256': sha or CM.sha256_file(os.path.join(table, 'HEADER.json')),
             'slice_header_sha256': [x['header_sha256'] for x in h['slices']]}
        u.update(extra)
        with open(p, 'w', encoding='utf-8') as f:
            json.dump(u, f)
        return p


class RoundTrip(Base):
    def test_top1_js0_switch_bytewise_and_pw_min6_exact(self):
        o = LB10.open_label_table(self.table, self.feat)
        a = LB10.open_label_table(self.syn, self.feat)                 # frozen v1.0 reads the assembled table
        for name in ('JS0', 'switch'):
            self.assertEqual(open(os.path.join(self.table, name + '.npy'), 'rb').read(),
                             open(os.path.join(self.syn, name + '.npy'), 'rb').read(), name)
        for name in ('D', 'Gdel'):
            self.assertTrue(np.array_equal(o[name][:, 0], a[name][:, 0]), name)
        # exact expectation for pw / min6: J(S0) - (J(S0) - d), per system, per row's window
        ev = CV.read_csv_dicts(os.path.join(self.feat, 'eval_windows.csv'))
        wi = CV.read_csv_dicts(os.path.join(self.feat, 'windows_index.csv'))
        e_of_w = {int(r['widx']): e for e, r in enumerate(ev) if int(r['widx']) >= 0}
        roww = np.repeat(np.arange(len(wi)), [int(r['n_rows']) for r in wi])
        ew = np.array([e_of_w[w] for w in roww])
        eg = np.array([e_of_w[w] for w in np.repeat(np.arange(len(wi)), 14)])
        for m in (1, 2):
            for s in range(3):
                J0 = o['JS0'][s, m]
                expD = J0[ew] - (J0[ew] - o['D'][s, m])
                expG = J0[eg] - (J0[eg] - o['Gdel'][s, m])
                self.assertTrue(np.array_equal(a['D'][s, m], expD))
                self.assertTrue(np.array_equal(a['Gdel'][s, m], expG))
                # reverse rounding only: |error| <= ulp(J(a)) / 2 + ulp(result) / 2 <= spacing of the largest operand
                bound = np.spacing(np.maximum.reduce([np.abs(J0[ew]), np.abs(J0[ew] - o['D'][s, m]),
                                                      np.abs(o['D'][s, m])]))
                self.assertTrue(np.all(np.abs(a['D'][s, m] - o['D'][s, m]) <= bound))

    def test_repeat_conversion_identical(self):
        d = self.rev[1]
        outs = []
        for k in range(2):
            arrays, info = CV.build_slice(CM.SYSTEMS[1], os.path.join(d, 'actions.csv'), os.path.join(d, 'windows.csv'),
                                          os.path.join(d, 'store.npz'), self.cache, self.feat)
            o = os.path.join(self.tmp, 'rep%d' % k)
            CV.write_slice(o, CM.SYSTEMS[1], 'real', arrays, sources_of(d), self.feat, info)
            outs.append(o)
        for name in sorted(os.listdir(outs[0])):
            self.assertEqual(open(os.path.join(outs[0], name), 'rb').read(),
                             open(os.path.join(outs[1], name), 'rb').read(), name)


class ConverterRefuses(Base):
    def corrupt(self, fn):
        d = os.path.join(self.tmp, 'bad_%s' % fn.__name__)
        if os.path.exists(d):
            shutil.rmtree(d)
        shutil.copytree(self.rev[0], d)
        fn(d)
        with self.assertRaises(CM.ConvertError):
            CV.build_slice(CM.SYSTEMS[0], os.path.join(d, 'actions.csv'), os.path.join(d, 'windows.csv'),
                           os.path.join(d, 'store.npz'), self.cache, self.feat)

    def test_store_top1_differs(self):
        def f(d):
            z = dict(np.load(os.path.join(d, 'store.npz')))
            z['top1_ade'] = z['top1_ade'].copy()
            z['top1_ade'][5] += 1e-9
            np.savez(os.path.join(d, 'store.npz'), **z)
        self.corrupt(f)

    def test_unknown_candidate(self):
        def f(d):
            p = os.path.join(d, 'actions.csv')
            txt = open(p, encoding='utf-8').read()
            i = txt.index(',c')                      # first candidate id
            open(p, 'w', encoding='utf-8', newline='').write(txt[:i] + ',zz' + txt[i + 2:])
        self.corrupt(f)

    def test_missing_window(self):
        def f(d):
            p = os.path.join(d, 'actions.csv')
            lines = open(p, encoding='utf-8').read().splitlines(True)
            wid = lines[-1].rsplit(',', 1)[1].strip()
            open(p, 'w', encoding='utf-8', newline='').write(''.join(l for l in lines if not l.rstrip().endswith(wid)))
        self.corrupt(f)


class Provenance(Base):
    def test_synthetic_marker_needs_synthetic_store(self):
        d = os.path.join(self.tmp, 'devstore')
        shutil.copytree(self.rev[0], d)
        z = dict(np.load(os.path.join(d, 'store.npz')))
        h = json.loads(bytes(z['header_json']).decode('utf-8'))
        h['split'] = 'dev'
        z['header_json'] = np.frombuffer(json.dumps(h, sort_keys=True).encode('utf-8'), dtype=np.uint8)
        np.savez(os.path.join(d, 'store.npz'), **z)
        arrays, info = CV.build_slice(CM.SYSTEMS[0], os.path.join(d, 'actions.csv'), os.path.join(d, 'windows.csv'),
                                      os.path.join(d, 'store.npz'), self.cache, self.feat)
        with self.assertRaises(CM.ConvertError):
            CV.write_slice(os.path.join(self.tmp, 'devsyn'), CM.SYSTEMS[0], 'synthetic', arrays, sources_of(d), self.feat, info)
        with self.assertRaises(CM.ConvertError):         # CLI: real scoring output without registered SHAs
            CV.main(['--system', str(CM.SYSTEMS[0]), '--actions', os.path.join(d, 'actions.csv'), '--windows',
                     os.path.join(d, 'windows.csv'), '--store', os.path.join(d, 'store.npz'), '--cache', self.cache,
                     '--features', self.feat, '--out', os.path.join(self.tmp, 'devreal'), '--kind', 'real'])

    def test_duplicate_sources_refused(self):
        with self.assertRaises(CM.ConvertError):
            AS.assemble([self.sl['real'][0], self.sl['real'][0].replace('_0', '_0'), self.sl['real'][2]], self.feat,
                        os.path.join(self.tmp, 'dup'), 'real')


class Assembler(Base):
    def test_refuses_two_slices(self):
        with self.assertRaises(CM.ConvertError):
            AS.assemble(self.sl['real'][:2], self.feat, os.path.join(self.tmp, 'a2'), 'real')

    def test_refuses_wrong_order_and_mixed_kind(self):
        with self.assertRaises(CM.ConvertError):
            AS.assemble([self.sl['real'][1], self.sl['real'][0], self.sl['real'][2]], self.feat,
                        os.path.join(self.tmp, 'a3'), 'real')
        with self.assertRaises(CM.ConvertError):
            AS.assemble([self.sl['real'][0], self.sl['synthetic'][1], self.sl['real'][2]], self.feat,
                        os.path.join(self.tmp, 'a4'), 'real')

    def test_refuses_tampered_slice(self):
        d = os.path.join(self.tmp, 'tamper')
        shutil.copytree(self.sl['real'][2], d)
        a = np.load(os.path.join(d, 'D.npy'))
        a[0, 0] += 1.0
        np.save(os.path.join(d, 'D.npy'), a)
        with self.assertRaises(CM.ConvertError):
            AS.assemble([self.sl['real'][0], self.sl['real'][1], d], self.feat, os.path.join(self.tmp, 'a5'), 'real')


class V11Loader(Base):
    def setUp(self):
        os.environ.pop(LB11.REAL_UNLOCK_ENV, None)

    def test_marker_constant_shared(self):
        self.assertEqual(LB11.REAL_MARKER, CM.REAL_MARKER)

    def test_synthetic_as_v10(self):
        a, b = LB10.open_label_table(self.syn, self.feat), LB11.open_label_table(self.syn, self.feat)
        self.assertEqual(a['header'], b['header'])
        for n in CM.ARRAYS:
            self.assertTrue(np.array_equal(a[n], b[n]))

    def test_real_refused_without_switch_accepted_with(self):
        with self.assertRaises(LB11.LabelRefused):
            LB11.open_label_table(self.real, self.feat)
        with self.assertRaises(LB10.LabelRefused):                    # v1.0 has no unlock at all
            LB10.open_label_table(self.real, self.feat)
        u = self.unlock(self.real)
        r1 = LB11.open_label_table(self.real, self.feat, real_unlock=u)
        os.environ[LB11.REAL_UNLOCK_ENV] = u
        try:
            r2 = LB11.open_label_table(self.real, self.feat)
        finally:
            os.environ.pop(LB11.REAL_UNLOCK_ENV, None)
        s = LB10.open_label_table(self.syn, self.feat)
        for n in CM.ARRAYS:
            self.assertTrue(np.array_equal(r1[n], s[n]), n)
            self.assertTrue(np.array_equal(r2[n], s[n]), n)
            self.assertEqual(r1[n].dtype, s[n].dtype)

    def test_unlock_without_slice_list_or_unreadable(self):
        with self.assertRaises(LB11.LabelRefused):
            LB11.open_label_table(self.real, self.feat,
                                  real_unlock=self.unlock(self.real, 'u4.json', slice_header_sha256=['0' * 64] * 3))
        with self.assertRaises(LB11.LabelRefused):
            LB11.open_label_table(self.real, self.feat, real_unlock=os.path.join(self.tmp, 'no_such_unlock.json'))

    def test_unlock_for_other_table_or_invalid(self):
        with self.assertRaises(LB11.LabelRefused):
            LB11.open_label_table(self.real, self.feat, real_unlock=self.unlock(self.real, 'u2.json', sha='0' * 64))
        with self.assertRaises(LB11.LabelRefused):
            LB11.open_label_table(self.real, self.feat,
                                  real_unlock=self.unlock(self.real, 'u3.json', accept_real_labels=False))

    def tampered(self, mutate, name):
        d = os.path.join(self.tmp, name)
        shutil.copytree(self.real, d)
        hp = os.path.join(d, 'HEADER.json')
        h = json.load(open(hp, encoding='utf-8'))
        mutate(h)
        CM.dump_json(hp, h)
        return d, self.unlock(d, name + '.json')

    def test_slice_sha_mismatch_refused(self):
        def m(h):
            h['slices'][1]['arrays']['D'] = 'f' * 64
        d, u = self.tampered(m, 'tam1')
        with self.assertRaises(LB11.LabelRefused):
            LB11.open_label_table(d, self.feat, real_unlock=u)

    def test_slice_source_missing_refused(self):
        def m(h):
            del h['slices'][2]['sources']['store']
        d, u = self.tampered(m, 'tam2')
        with self.assertRaises(LB11.LabelRefused):
            LB11.open_label_table(d, self.feat, real_unlock=u)

    def test_untampered_copy_accepted(self):
        d, u = self.tampered(lambda h: None, 'tam0')
        LB11.open_label_table(d, self.feat, real_unlock=u)


if __name__ == '__main__':
    unittest.main()
