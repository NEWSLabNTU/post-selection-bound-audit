"""CL224 tests T1-T8 of the v1.2 label variants (addendum 04 draft v0.2), all on synthetic labels (the CL162 fixture).

Run from the v1.2 code directory:  python -B -m unittest -v tests.test_cl224
Environment: CL162_INPUTS (as test_cl162), CL224_V11_CODE = directory of the frozen v1.1 code (deploy_v1_1_cl175.tar
extracted) for T1.
"""
import copy
import csv
import filecmp
import io
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.dirname(HERE)
sys.path.insert(0, CODE)
from cl162 import core as C            # noqa: E402
from cl162 import label_variants as LV  # noqa: E402
from cl162 import labels as LB         # noqa: E402
from cl162 import report as RP         # noqa: E402
from cl162 import run_pipeline as RPL  # noqa: E402
from tests.test_cl162 import make_fixture  # noqa: E402

INPUTS = os.environ.get('CL162_INPUTS', os.path.join(CODE, 'inputs'))
V11 = os.environ.get('CL224_V11_CODE')
CFG = dict(budgets=(3, 5, 8), batch=64, threads=1)
FORBIDDEN_KEYS = ('theta', 'theta1', 'theta2', 'theta3', 'theta4', 'positive_control', 'B_star', 'E_sel', 'E_prox',
                  'migration', 'forced', 'final', 'weights_file_sha256', 'standardizer_file_sha256', 'esel')


def all_keys(obj, acc=None):
    acc = set() if acc is None else acc
    if isinstance(obj, dict):
        for k, v in obj.items():
            acc.add(k)
            all_keys(v, acc)
    elif isinstance(obj, list):
        for v in obj:
            all_keys(v, acc)
    return acc


def tree_files(root):
    out = []
    for base, _, fs in os.walk(root):
        for f in fs:
            out.append(os.path.relpath(os.path.join(base, f), root).replace(os.sep, '/'))
    return sorted(out)


def trees_identical(t, a, b):
    fa, fb = tree_files(a), tree_files(b)
    t.assertEqual(fa, fb)
    for f in fa:
        t.assertTrue(filecmp.cmp(os.path.join(a, f), os.path.join(b, f), shallow=False), f)
    return len(fa)


def copy_lab(lab):
    return {k: (v.copy() if isinstance(v, np.ndarray) else copy.deepcopy(v)) for k, v in lab.items()}


def win_rows(dev, w):
    return np.arange(dev.row_off[w], dev.row_off[w] + dev.n_rows[w])


def fold_wins(dev, a):
    return np.sort(dev.widx[dev.days_mask(dev.fold_days(a)) & dev.repl])


class Base(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix='cl224t_')
        cls.feat, cls.labdir = make_fixture(cls.tmp)
        cls.dev = C.Dev(cls.feat)
        cls.lab = LB.open_label_table(cls.labdir, cls.feat)
        cls.cfg = C.Config(**CFG)
        C.setup_torch(cls.cfg)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def run_main(self, out, extra=(), labels=None):
        args = ['--features', self.feat, '--labels', labels or self.labdir,
                '--matched', os.path.join(INPUTS, 'development_v2_matched_recordings.csv'),
                '--stat-inference', os.path.join(INPUTS, 'stat_inference.py'), '--out', out,
                '--timing', out + '.timing.json', '--budgets', '3,5,8', '--batch', '64', '--rank-windows', '4',
                '--rank-pairs', '16', '--band-replicates', '500', '--threads', '1'] + list(extra)
        return RPL.main(args)

    def nested(self, lab, s, variant, log=None):
        log = [] if log is None else log
        return C.nested(self.dev, lab, s, 'G_direct', self.cfg, log, variant=variant), log


def fits_by_seed(log):
    return {r['seed']: r for r in log}


# ================================================================================================ T1
class T1Regression(Base):
    def test_own_identical_to_v11(self):
        self.assertTrue(V11 and os.path.isdir(os.path.join(V11, 'cl162')), 'set CL224_V11_CODE to the v1.1 code')
        common = ['--features', self.feat, '--labels', self.labdir,
                  '--matched', os.path.join(INPUTS, 'development_v2_matched_recordings.csv'),
                  '--stat-inference', os.path.join(INPUTS, 'stat_inference.py'),
                  '--budgets', '3,5,8', '--batch', '64', '--rank-windows', '4', '--rank-pairs', '16',
                  '--band-replicates', '500', '--threads', '1']
        o11, o12, o12d = (os.path.join(self.tmp, x) for x in ('t1_v11', 't1_v12', 't1_v12_default'))
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
        for code, out, extra in ((V11, o11, []), (CODE, o12, ['--label-variant', 'own']), (CODE, o12d, [])):
            r = subprocess.run([sys.executable, '-B', '-m', 'cl162.run_pipeline'] + common +
                               ['--out', out, '--timing', out + '.timing.json'] + extra, cwd=code, env=env,
                               stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            self.assertEqual(r.returncode, 0, r.stderr.decode()[-2000:])
        n = trees_identical(self, o11, o12)
        trees_identical(self, o11, o12d)
        self.assertGreater(n, 50)
        print('\n[T1] v1.1 vs v1.2 --label-variant own: %d files, all byte-identical; excluded keys: none '
              '(--timing lies outside --out)' % n, file=sys.stderr)


# ================================================================================================ T2
class T2Additive(Base):
    def lstsq_fit(self, M):
        """Independent reference: least squares on the dummy design [1, onehot(o), onehot(i)] (fitted values unique)."""
        K, L = M.shape
        X = np.zeros((K * L, 1 + K + L))
        X[:, 0] = 1.0
        for o in range(K):
            for i in range(L):
                X[o * L + i, 1 + o] = 1.0
                X[o * L + i, 1 + K + i] = 1.0
        beta = np.linalg.lstsq(X, M.reshape(-1), rcond=None)[0]
        return X @ beta

    def test_strict_additive_interaction_and_L1(self):
        dev = self.dev
        rng = np.random.Generator(np.random.PCG64(224002))
        lab = copy_lab(self.lab)
        wins = np.sort(dev.widx[dev.repl])
        kinds = {}
        for j, w in enumerate(wins):
            L = int(dev.n_rows[w] // 14)
            r = win_rows(dev, w)
            add = rng.normal(0, 20) + rng.normal(0, 30, 14)[:, None] + rng.normal(0, 30, L)[None, :]
            if L == 1:
                kinds[w] = ('L1', None)
                continue
            if j % 3 == 0:
                lab['D'][0, 0, r] = add.reshape(-1)
                kinds[w] = ('additive', add.reshape(-1))
            elif j % 3 == 1:
                u = rng.normal(0, 1, 14); u -= u.mean()
                v = rng.normal(0, 1, L); v -= v.mean()
                lab['D'][0, 0, r] = (add + 25.0 * u[:, None] * v[None, :]).reshape(-1)
                kinds[w] = ('interaction', add.reshape(-1))         # closed form = the additive part
            else:
                kinds[w] = ('random', None)
        y = C.variant_target(dev, lab, 0, 'additive', wins)
        off = 0
        seen = {'L1': 0, 'additive': 0, 'interaction': 0, 'random': 0}
        worst = {'additive': 0.0, 'interaction': 0.0, 'random': 0.0}
        for w in wins:
            n = int(dev.n_rows[w])
            seg = y[off:off + n]
            orig = lab['D'][0, 0, win_rows(dev, w)]
            k, ref = kinds[w]
            seen[k] += 1
            if k == 'L1':
                self.assertTrue(np.array_equal(seg, orig))                # copied unchanged
            else:
                if ref is None:
                    ref = self.lstsq_fit(orig.reshape(14, -1))
                d = float(np.max(np.abs(seg - ref)))
                worst[k] = max(worst[k], d)
                self.assertLessEqual(d, 1e-9, (k, w))
                if k == 'additive':
                    self.assertLessEqual(float(np.max(np.abs(seg - orig))), 1e-9)
                # closed form also equals the independent least-squares fit
                self.assertLessEqual(float(np.max(np.abs(seg - self.lstsq_fit(orig.reshape(14, -1))))), 1e-9)
            off += n
        self.assertEqual(off, len(y))
        self.assertTrue(all(v > 0 for v in seen.values()), seen)
        print('\n[T2] windows %s; max |target - expected| %s' % (seen, worst), file=sys.stderr)

    def test_train_table_uses_target(self):
        dev = self.dev
        days = set(range(len(dev.day_names))) - dev.fold_days(0)
        own = C.TrainTable(dev, self.lab, 1, 'G_direct', days)
        add = C.TrainTable(dev, self.lab, 1, 'G_direct', days, 'additive')
        self.assertTrue(np.array_equal(own.rows, add.rows) and np.array_equal(own.p, add.p))
        self.assertTrue(np.array_equal(add.y, C.variant_target(dev, self.lab, 1, 'additive', own.wins)))
        self.assertFalse(np.array_equal(own.y, add.y))
        with self.assertRaises(ValueError):
            C.TrainTable(dev, self.lab, 1, 'P_del', days, 'additive')


# ================================================================================================ T3
class T3Loso(Base):
    def test_average_of_other_two(self):
        dev = self.dev
        days = set(range(len(dev.day_names))) - dev.fold_days(3)
        for s in range(3):
            own = C.TrainTable(dev, self.lab, s, 'G_direct', days)
            lo = C.TrainTable(dev, self.lab, s, 'G_direct', days, 'loso_mean')
            o1, o2 = [x for x in range(3) if x != s]
            ref = (self.lab['D'][o1, 0, own.rows] + self.lab['D'][o2, 0, own.rows]) / 2.0
            self.assertTrue(np.array_equal(lo.y, ref), s)
            self.assertTrue(np.array_equal(own.rows, lo.rows) and np.array_equal(own.p, lo.p))
            self.assertFalse(np.array_equal(lo.y, own.y))

    def test_shuffled_binding_stops(self):
        dev = self.dev
        self.assertTrue(C.variant_binding_check(dev, self.lab, 'loso_mean'))
        # (a) real-format header binding each system slice; system 20261007's actions shuffled -> stop
        lab = copy_lab(self.lab)
        sl = []
        for k in range(3):
            b = io.BytesIO()
            np.save(b, np.ascontiguousarray(lab['D'][k]), allow_pickle=False)
            sl.append({'system': C.SYSTEMS[k], 'arrays': {'D': C.sha256_bytes(b.getvalue())}})
        lab['header'] = dict(lab['header'], slices=sl)
        self.assertTrue(C.variant_binding_check(dev, lab, 'loso_mean'))
        perm = np.random.Generator(np.random.PCG64(3)).permutation(dev.n_oi)
        lab['D'][1] = lab['D'][1][:, perm]
        with self.assertRaisesRegex(C.VariantRefused, 'action binding'):
            C.variant_binding_check(dev, lab, 'loso_mean')
        # (b) slices in the wrong system order -> stop
        lab2 = copy_lab(self.lab)
        lab2['header'] = dict(lab2['header'], slices=[sl[1], sl[0], sl[2]])
        with self.assertRaises(C.VariantRefused):
            C.variant_binding_check(dev, lab2, 'loso_mean')
        # (c) a feature row whose (o, i) binding is shuffled -> stop (both variants)
        dev2 = copy.copy(dev)
        dev2.row_i = dev.row_i.copy()
        w = int(np.flatnonzero(dev.n_rows >= 28)[0])
        a = int(dev.row_off[w])
        dev2.row_i[a], dev2.row_i[a + 1] = dev.row_i[a + 1], dev.row_i[a]
        for v in ('loso_mean', 'additive'):
            with self.assertRaisesRegex(C.VariantRefused, 'index_oi'):
                C.variant_binding_check(dev2, self.lab, v)
        # (d) wrong first dimension -> stop
        lab3 = copy_lab(self.lab)
        lab3['D'] = np.concatenate([lab3['D'], lab3['D'][:1]])
        with self.assertRaisesRegex(C.VariantRefused, 'shape'):
            C.variant_binding_check(dev, lab3, 'loso_mean')

    def test_pipeline_stops_on_bad_system_order(self):
        bad = os.path.join(self.tmp, 'labels_badorder')
        arrays = {k: self.lab[k] for k in LB.ARRAYS}
        LB.write_label_table(bad, arrays, {'systems': [20261007, 20261006, 20261008],
                                           'generator': {'kind': 'CL224 T3 system order swapped'}}, self.feat)
        out, dout = os.path.join(self.tmp, 't3_out'), os.path.join(self.tmp, 't3_diag')
        with self.assertRaises(C.VariantRefused):
            self.run_main(out, ['--label-variant', 'loso_mean', '--diag-out', dout], labels=bad)
        self.assertEqual(tree_files(dout), [])                       # stopped before any fit or output
        self.assertFalse(os.path.exists(os.path.join(out, 'actions')))


# ================================================================================================ T4
class T4Leakage(Base):
    S = 0

    def test_outer_heldout_labels_do_not_matter(self):
        dev, s = self.dev, self.S
        for variant in ('additive', 'loso_mean'):
            r0, log0 = self.nested(self.lab, s, variant)
            for a in (1, 3):
                lab = copy_lab(self.lab)
                wins = fold_wins(dev, a)
                rows = C.rows_of(dev, 'G_direct', wins)
                orow = C.rows_of(dev, 'P_del', wins)
                rng = np.random.Generator(np.random.PCG64(400 + a))
                lab['D'][:, :, rows] += rng.normal(0, 50, lab['D'][:, :, rows].shape)    # every system
                lab['Gdel'][:, :, orow] += rng.normal(0, 50, lab['Gdel'][:, :, orow].shape)
                r1, log1 = self.nested(lab, s, variant)
                f0, f1 = fits_by_seed(log0), fits_by_seed(log1)
                seeds = [C.derived_seed(C.SYSTEMS[s], a, b) for b in range(6) if b != a]
                for sd in seeds:
                    for key in ('train_table_sha256', 'snapshots', 'standardizer_sha256', 'loss_at_snapshot'):
                        self.assertEqual(f0[sd][key], f1[sd][key], (variant, a, sd, key))
                self.assertEqual(json.dumps(RP.strip_private(r0['selections'][a]), sort_keys=True),
                                 json.dumps(RP.strip_private(r1['selections'][a]), sort_keys=True))
                e = np.flatnonzero(dev.fold == a)
                for name in ('g', 'row', 'o', 'T', 'tau', 'score', 'pred'):
                    x0, x1 = getattr(r0['oof'], name)[e], getattr(r1['oof'], name)[e]
                    self.assertTrue(np.array_equal(x0, x1, equal_nan=x0.dtype.kind == 'f'), (variant, a, name))
                # sanity: some other outer fold's fit did see the changed labels
                other = [sd for sd in f0 if sd not in seeds]
                self.assertTrue(any(f0[sd]['train_table_sha256'] != f1[sd]['train_table_sha256'] for sd in other))

    def test_training_day_nontarget_labels_used_by_loso(self):
        dev, s, a = self.dev, self.S, 2
        lab = copy_lab(self.lab)
        tr = np.sort(dev.widx[dev.days_mask(set(range(len(dev.day_names))) - dev.fold_days(a)) & dev.repl])
        rows = C.rows_of(dev, 'G_direct', tr)
        lab['D'][1, 0, rows] += 40.0 * np.sign(np.sin(rows))                    # non-target system only
        r0, log0 = self.nested(self.lab, s, 'loso_mean')
        r1, log1 = self.nested(lab, s, 'loso_mean')
        f0, f1 = fits_by_seed(log0), fits_by_seed(log1)
        sd = C.derived_seed(C.SYSTEMS[s], a, 5)
        self.assertNotEqual(f0[sd]['train_table_sha256'], f1[sd]['train_table_sha256'])
        self.assertNotEqual(f0[sd]['snapshots'], f1[sd]['snapshots'])
        self.assertTrue(any(f0[k]['snapshots'] != f1[k]['snapshots'] for k in f0))

    def test_inner_fold_nontarget_labels_do_not_enter_inner_fit(self):
        dev, s, a, b = self.dev, self.S, 0, 3
        lab = copy_lab(self.lab)
        rows = C.rows_of(dev, 'G_direct', fold_wins(dev, b))
        for k in (1, 2):                                                        # the two non-target systems
            lab['D'][k, :, rows] += 60.0
        r0, log0 = self.nested(self.lab, s, 'loso_mean')
        r1, log1 = self.nested(lab, s, 'loso_mean')
        f0, f1 = fits_by_seed(log0), fits_by_seed(log1)
        sd = C.derived_seed(C.SYSTEMS[s], a, b)
        for key in ('train_table_sha256', 'snapshots', 'standardizer_sha256', 'loss_at_snapshot'):
            self.assertEqual(f0[sd][key], f1[sd][key], key)
        # whereas the fits that train on fold b days do change
        self.assertNotEqual(f0[C.derived_seed(C.SYSTEMS[s], a, 5)]['train_table_sha256'],
                            f1[C.derived_seed(C.SYSTEMS[s], a, 5)]['train_table_sha256'])


# ================================================================================================ T5
class T5ScoringPath(Base):
    def test_scoring_reads_original_target_labels(self):
        dev, s = self.dev, 1
        orig = self.lab
        D_orig = orig['D'].copy()
        calls = {'candidate_table': 0, 'window_values': 0, 'trained_on_variant': 0}
        cand_inputs = []
        real_ct, real_wv, real_tt = C.candidate_table, C.window_values, C.TrainTable

        def ct(dev_, lab_, s_, kind, days, scored):
            self.assertIs(lab_, orig)
            self.assertEqual(s_, s)
            calls['candidate_table'] += 1
            out = real_ct(dev_, lab_, s_, kind, days, scored)
            cand_inputs.append((days, scored, out))
            return out

        def wv(dev_, lab_, s_, acts, metric='top1'):
            self.assertIs(lab_, orig)
            calls['window_values'] += 1
            return real_wv(dev_, lab_, s_, acts, metric)

        class TT(real_tt):
            def __init__(tt, dev_, lab_, s_, policy, days, variant='own'):
                real_tt.__init__(tt, dev_, lab_, s_, policy, days, variant)
                if variant != 'own':
                    calls['trained_on_variant'] += 1
                    test.assertFalse(np.array_equal(tt.y, lab_['D'][s_, 0, tt.rows]))

        test = self
        for variant in ('additive', 'loso_mean'):
            calls['trained_on_variant'] = 0
            C.candidate_table, C.window_values, C.TrainTable = ct, wv, TT
            try:
                r, _ = self.nested(orig, s, variant)
            finally:
                C.candidate_table, C.window_values, C.TrainTable = real_ct, real_wv, real_tt
            self.assertTrue(np.array_equal(orig['D'], D_orig))
            self.assertEqual(calls['trained_on_variant'], 25)          # every inner and outer fit
            # inner candidate U recomputed independently from the target system's original labels
            days, scored, out = cand_inputs[-1]
            keep = dev.days_mask(days)
            for row in out[::7]:
                eidx, sc, best, pred = scored[row['T']]
                act = np.isfinite(sc) & (sc > row['tau'])
                u = np.zeros(dev.n)
                u[eidx[act]] = D_orig[s, 0, best[act]]
                self.assertEqual(row['U'], C.agg3(dev, u, keep)['mean'])
            # outer U, Del, F of the report from the original labels
            rep = RP.Reporter(dev, orig, 1.0, RP.load_stat_inference(os.path.join(INPUTS, 'stat_inference.py')),
                              RP.Options(replicates=200))
            R, _ = LV.system_block(dev, rep, s, r['oof'], r['oof'], 1.0, r['selections'])
            acts = r['oof']
            on = np.flatnonzero(acts.g)
            U = np.zeros(dev.n); Dl = np.zeros(dev.n)
            U[on] = D_orig[s, 0, acts.row[on]]
            Dl[on] = orig['Gdel'][s, 0, dev.widx[on] * 14 + acts.o[on] - 1]
            self.assertEqual(R['1_U']['value'], C.agg3(dev, U)['mean'])
            self.assertEqual(R['4_Del']['value'], C.agg3(dev, Dl)['mean'])
            self.assertEqual(R['4_F']['value'], C.agg3(dev, U - Dl)['mean'])
            # changing only non-target labels leaves every scoring return unchanged
            lab2 = copy_lab(orig)
            for k in (0, 2):
                lab2['D'][k] += 77.0
                lab2['Gdel'][k] += 33.0
            for (days_, scored_, out_) in cand_inputs[-4:]:
                self.assertEqual(out_, real_ct(dev, lab2, s, 'swap', days_, scored_))
            c1, c2 = C.components(dev, orig, s, acts), C.components(dev, lab2, s, acts)
            for key in ('U', 'Del', 'F'):
                self.assertTrue(np.array_equal(c1[key], c2[key]))
        self.assertGreater(calls['candidate_table'], 0)
        self.assertGreater(calls['window_values'], 0)


# ================================================================================================ T6 / T7 / T8 (pipeline)
class PipelineRuns(Base):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.out = {}

    def get(self, name, extra):
        if name not in self.out:
            o = os.path.join(self.tmp, 'run_' + name)
            d = os.path.join(self.tmp, 'diag_' + name) if extra else None
            ex = list(extra) + (['--diag-out', d] if d else [])
            self.assertEqual(self.run_main(o, ex), 0)
            self.out[name] = (o, d)
        return self.out[name]

    def test_T6_main_unaffected_and_diag_scope(self):
        o0, _ = self.get('own', [])
        for v in ('additive', 'loso_mean'):
            o, d = self.get(v, ['--label-variant', v])
            n = trees_identical(self, o0, o)                     # every main output, incl. actions/selection/P7/P8
            files = tree_files(d)
            self.assertFalse(any(f.startswith('final/') for f in files), files)
            self.assertFalse(any('weights' in f or 'standardizer' in f or 'forced' in f or 'Esel' in f for f in files))
            did = 'G_direct_' + C.VARIANT_ID[v]
            self.assertEqual(files, sorted(['CONFIG.json', 'MANIFEST.json', 'fits.jsonl', 'paired_diff_days.csv',
                                            'report_diag.json'] +
                                           ['actions/%s_s%d.csv' % (did, x) for x in C.SYSTEMS] +
                                           ['selection/%s_s%d.json' % (did, x) for x in C.SYSTEMS]))
            rep = json.load(open(os.path.join(d, 'report_diag.json'), encoding='utf-8'))
            self.assertFalse(all_keys(rep) & set(FORBIDDEN_KEYS), all_keys(rep) & set(FORBIDDEN_KEYS))
            self.assertEqual(set(rep['mean_of_systems']), set(LV.REPORT_KEYS) | {'3_paired_U_minus_G_direct',
                                                                                '5_delta_position'})
            fits = [json.loads(x) for x in open(os.path.join(d, 'fits.jsonl'), encoding='utf-8')]
            self.assertEqual(len(fits), 3 * 25)
            self.assertTrue(all(f['label_variant'] == v and f['policy'] == 'G_direct' for f in fits))
            self.assertTrue(all(f['seed'] % 100 < 10 * C.FINAL_A for f in fits))   # no a' = 5 (final) fit
            print('\n[T6] %s: main --out %d files identical to own; diag files %d' % (v, n, len(files)),
                  file=sys.stderr)

    def test_T7_report(self):
        o0, _ = self.get('own', [])
        o, d = self.get('additive', ['--label-variant', 'additive'])
        rep = json.load(open(os.path.join(d, 'report_diag.json'), encoding='utf-8'))
        dev = self.dev
        SI = RP.load_stat_inference(os.path.join(INPUTS, 'stat_inference.py'))
        R = RP.Reporter(dev, self.lab, 1.0, SI, RP.Options(replicates=500))
        per = []
        for s, sysv in enumerate(C.SYSTEMS):
            va = list(csv.DictReader(open(os.path.join(d, 'actions', 'G_direct_V_add_s%d.csv' % sysv), encoding='utf-8')))
            ga = list(csv.DictReader(open(os.path.join(o0, 'actions', 'G_direct_s%d.csv' % sysv), encoding='utf-8')))
            uv = np.array([self.lab['D'][s, 0, dev.row_off[dev.widx[e]] + (int(x['o']) - 1) * dev.L[e] + int(x['i'])]
                           if x['act'] == '1' else 0.0 for e, x in enumerate(va)])
            ug = np.array([self.lab['D'][s, 0, dev.row_off[dev.widx[e]] + (int(x['o']) - 1) * dev.L[e] + int(x['i'])]
                           if x['act'] == '1' else 0.0 for e, x in enumerate(ga)])
            dv, dg = C.agg3(dev, uv)['day_values'], C.agg3(dev, ug)['day_values']
            ser = rep['per_system'][str(sysv)]['3_paired_U_minus_G_direct']['day_series']
            self.assertEqual(sorted(ser), sorted(dev.day_names))
            for dd, name in enumerate(dev.day_names):
                self.assertEqual(ser[name], dv[dd] - dg[dd])
            per.append({dd: dv[dd] - dg[dd] for dd in dv})
            self.assertEqual(rep['per_system'][str(sysv)]['1_U']['value'], C.agg3(dev, uv)['mean'])
        avg = {dd: math.fsum(p[dd] for p in per) / 3.0 for dd in per[0]}
        m = rep['mean_of_systems']['3_paired_U_minus_G_direct']
        for dd, name in enumerate(dev.day_names):
            self.assertEqual(m['day_series'][name], avg[dd])
        self.assertEqual(m['value'], C.fsum_mean(avg.values()))
        ref = R.band(avg)                                        # day-wise mean first, then one resampling
        self.assertEqual(RP.strip_private(m['band']), RP.strip_private(ref))
        # the CSV holds the same series
        rows = list(csv.DictReader(open(os.path.join(d, 'paired_diff_days.csv'), encoding='utf-8')))
        self.assertEqual([r['vehicle_day'] for r in rows], dev.day_names)
        for r, (dd, name) in zip(rows, enumerate(dev.day_names)):
            self.assertEqual(float(r['delta_mean_of_systems']), avg[dd])
        # all-zero paired difference: band unusable with the registered reason, never [0, 0]
        res = {s: {'oof': acts, 'selections': []} for s, acts in
               ((s, C.nested(dev, self.lab, s, 'H_cv', self.cfg, [])['oof']) for s in range(3))}
        z = LV.build_report(dev, R, [0, 1, 2], res, {s: res[s]['oof'] for s in range(3)}, 1.0, 'additive', [])
        for blk in [z['per_system'][str(x)] for x in C.SYSTEMS] + [z['mean_of_systems']]:
            p = blk['3_paired_U_minus_G_direct']
            self.assertEqual(p['value'], 0.0)
            self.assertFalse(p['band']['usable'])
            self.assertTrue(p['band']['reasons'])
            self.assertNotIn('low', p['band'])
            self.assertTrue(all(v == 0.0 for v in p['day_series'].values()))
        print('\n[T7] zero-difference band reasons: %s' % z['mean_of_systems']['3_paired_U_minus_G_direct']['band']['reasons'],
              file=sys.stderr)

    def test_T7_fit_failure_is_NA(self):
        real_tt = C.TrainTable

        class TT(real_tt):
            def __init__(tt, dev_, lab_, s_, policy, days, variant='own'):
                if variant != 'own' and s_ == 1:
                    raise C.FitStopped('CL224 T7 planted failure (system index 1)')
                real_tt.__init__(tt, dev_, lab_, s_, policy, days, variant)

        o0, _ = self.get('own', [])
        o, d = os.path.join(self.tmp, 'fail_out'), os.path.join(self.tmp, 'fail_diag')
        C.TrainTable = TT
        try:
            rc = self.run_main(o, ['--label-variant', 'loso_mean', '--diag-out', d])
        finally:
            C.TrainTable = real_tt
        self.assertEqual(rc, 1)
        trees_identical(self, o0, o)
        rep = json.load(open(os.path.join(d, 'report_diag.json'), encoding='utf-8'))
        self.assertEqual(rep['per_system']['20261007']['status'], 'NA')
        self.assertIn('planted failure', rep['per_system']['20261007']['reasons'][0])
        self.assertEqual(rep['per_system']['20261006']['status'], 'ok')
        self.assertEqual([f['system'] for f in rep['failures']], [20261007])
        for k, v in rep['mean_of_systems'].items():
            if k == '5_delta_position':
                self.assertEqual(v, 'NA')
            else:
                self.assertEqual(v['value'], 'NaN', k)
                self.assertIn('20261007', v['na_reason'])
        rows = list(csv.DictReader(open(os.path.join(d, 'paired_diff_days.csv'), encoding='utf-8')))
        self.assertTrue(all(r['delta_s20261007'] == 'NA' and r['delta_mean_of_systems'] == 'NA' for r in rows))
        self.assertTrue(all(r['delta_s20261006'] != 'NA' for r in rows))

    def test_T8_determinism(self):
        for v in ('additive', 'loso_mean'):
            o, d = self.get(v, ['--label-variant', v])
            o2, d2 = self.get(v + '_again', ['--label-variant', v])
            trees_identical(self, o, o2)
            n = trees_identical(self, d, d2)
            print('\n[T8] %s twice: diag %d files byte-identical' % (v, n), file=sys.stderr)

    def test_T8_sampling_indices_shared(self):
        draws = {}
        cur = {}
        real_ss, real_wd = C.stream_seeds, C.weighted_draw

        def ss(seed):
            cur['k'] = (cur['v'], seed)
            draws[cur['k']] = []
            return real_ss(seed)

        def wd(rng, cdf, size):
            idx = real_wd(rng, cdf, size)
            draws[cur['k']].append(idx.copy())
            return idx

        C.stream_seeds, C.weighted_draw = ss, wd
        try:
            for v in ('own', 'additive', 'loso_mean'):
                cur['v'] = v
                self.nested(self.lab, 2, v)
        finally:
            C.stream_seeds, C.weighted_draw = real_ss, real_wd
        seeds = sorted({k[1] for k in draws})
        self.assertEqual(len(seeds), 25)
        compared = 0
        for sd in seeds:
            seqs = [draws[(v, sd)] for v in ('own', 'additive', 'loso_mean')]
            m = min(len(x) for x in seqs)
            self.assertGreater(m, 0)
            for t in range(m):
                self.assertTrue(np.array_equal(seqs[0][t], seqs[1][t]) and np.array_equal(seqs[0][t], seqs[2][t]))
                compared += 1
        print('\n[T8] %d fits, %d common update steps: sampled indices identical across own / V_add / V_loso'
              % (len(seeds), compared), file=sys.stderr)

    # ============================================================================================ T9 (supplement 01)
    def test_T9_variant_run_G_direct_only(self):
        """Supplement 01: a variant run with --policies G_direct gives the same diagnostic as the full-mode variant run,
        and its main G_direct actions / selection files equal those of the full-mode variant run and of own."""
        o0, _ = self.get('own', [])
        for v in ('additive', 'loso_mean'):
            oa, da = self.get(v, ['--label-variant', v])                                   # (a) full mode
            ob, db = os.path.join(self.tmp, 't9_out_' + v), os.path.join(self.tmp, 't9_diag_' + v)
            self.assertEqual(self.run_main(ob, ['--label-variant', v, '--policies', 'G_direct', '--diag-out', db]), 0)
            n = trees_identical(self, da, db)                                              # whole diagnostic dir
            main = ['actions/G_direct_s%d.csv' % x for x in C.SYSTEMS] + \
                   ['selection/G_direct_s%d.json' % x for x in C.SYSTEMS]
            for f in main:
                for ref in (oa, o0):
                    self.assertTrue(filecmp.cmp(os.path.join(ob, f), os.path.join(ref, f), shallow=False), (v, f, ref))
            print('\n[T9] %s --policies G_direct: rc 0; --diag-out %d files identical to full mode; main G_direct '
                  'actions/selection (%d files) identical to full mode and own; --out holds %s'
                  % (v, n, len(main), tree_files(ob)), file=sys.stderr)


if __name__ == '__main__':
    unittest.main()
