"""CL739 v1.3 acceptance tests P01-P16 (dispatch CL739 r2 s4; ACCEPTANCE_PLAN_CL739.md).  Synthetic labels only.
r2: supersedes tests/test_cl739.py (575716cc...); reasons and scope in records/CHECK_SCRIPT_REVISION_01.md.

Run from the v1.3 code directory:  python -B -m unittest -v tests.test_cl739_r2
Environment: CL162_INPUTS (as test_cl162); CL739_V12_CODE = directory of the frozen v1.2 code (deploy_v1_2_cl224.tar
extracted) for P03; CL739_ADDENDUM05 = path of the frozen addendum 05 (dcd7b4bc...) for P01 / P11.
Every check prints 'CHECK <id> observed=<...> expected=<...>' to stderr.
"""
import copy
import csv
import filecmp
import hashlib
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
from cl162 import core as C                 # noqa: E402
from cl162 import driver_planted as DR      # noqa: E402
from cl162 import features_v1 as FV         # noqa: E402
from cl162 import labels as LB              # noqa: E402
from cl162 import object_ids as OI          # noqa: E402
from cl162 import planted as P              # noqa: E402
from cl162 import readout as RO             # noqa: E402
from cl162 import report as RP              # noqa: E402
from cl162 import run_planted as RPL        # noqa: E402
from cl162 import stage0 as S0              # noqa: E402
from tests.test_cl162 import make_fixture   # noqa: E402

INPUTS = os.environ.get('CL162_INPUTS', os.path.join(CODE, 'inputs'))
V12 = os.environ.get('CL739_V12_CODE')
ADD05 = os.environ.get('CL739_ADDENDUM05', os.path.join(INPUTS, 'POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md'))
BUD = '3,5,8'
DELTA = repr(P.DELTA_MM)


def check(tid, observed, expected, ok):
    print('CHECK %s observed=%s expected=%s %s' % (tid, observed, expected, 'PASS' if ok else 'FAIL'), file=sys.stderr)
    return ok


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def npsave_sha(a):
    b = io.BytesIO()
    np.save(b, np.ascontiguousarray(a), allow_pickle=False)
    return sha_bytes(b.getvalue())


def tree_files(root):
    out = []
    for base, _, fs in os.walk(root):
        for f in fs:
            out.append(os.path.relpath(os.path.join(base, f), root).replace(os.sep, '/'))
    return sorted(out)


def trees_identical(a, b):
    fa, fb = tree_files(a), tree_files(b)
    if fa != fb:
        return False, 'file lists differ: %s' % sorted(set(fa) ^ set(fb))
    for f in fa:
        if not filecmp.cmp(os.path.join(a, f), os.path.join(b, f), shallow=False):
            return False, 'differs: %s' % f
    return True, len(fa)


# ================================================================================================ fixture
def make_fixture_739(root, seed=7):
    """The CL162 fixture with the 18 ctx columns constant over each window (as the real feature table) and the gate
    column drawn from the integers 0..19 (ties, and windows above the 90% quantile); labels rewritten for the new
    feature binding."""
    feat, lab0 = make_fixture(root, seed=seed)
    X = np.load(os.path.join(feat, 'x_oi.npy'))
    XO = np.load(os.path.join(feat, 'x_o.npy'))
    with open(os.path.join(feat, 'windows_index.csv'), newline='', encoding='utf-8') as f:
        win = list(csv.DictReader(f))
    rng = np.random.Generator(np.random.PCG64(seed + 100))
    gcol = FV.X_OI_NAMES.index(P.GATE_COL)
    for w, r in enumerate(win):
        off, n = int(r['row_offset']), int(r['n_rows'])
        ctx = X[off, 69:87].copy()
        ctx[gcol - 69] = float(rng.integers(0, 20))
        X[off:off + n, 69:87] = ctx
        XO[w * 14:(w + 1) * 14, 19:37] = ctx
    np.save(os.path.join(feat, 'x_oi.npy'), X)
    np.save(os.path.join(feat, 'x_o.npy'), XO)
    os.remove(os.path.join(feat, 'MANIFEST.json'))
    FV.write_manifest(feat)
    arrs = {k: np.load(os.path.join(lab0, k + '.npy')) for k in LB.ARRAYS}
    labdir = os.path.join(root, 'labels739')
    LB.write_label_table(labdir, arrs, {'generator': {'kind': 'CL739 unit-test fixture', 'seed': seed}}, feat)
    ids = os.path.join(root, 'object_ids_syn.json')
    OI.synthetic(feat, ids, seed=1)
    return feat, labdir, ids


def make_realformat(src_dir, feat, out):
    """A real-FORMAT table holding the synthetic arrays (tests only): synthetic false, REAL_MARKER, three slices."""
    os.makedirs(out)
    with open(os.path.join(src_dir, 'HEADER.json'), encoding='utf-8') as f:
        h = json.load(f)
    h['synthetic'] = False
    h.pop('synthetic_marker', None)
    h['real_marker'] = LB.REAL_MARKER
    arrs = {k: np.load(os.path.join(src_dir, k + '.npy')) for k in LB.ARRAYS}
    sl = []
    for s, sysv in enumerate(LB.SYSTEMS):
        sl.append({'system': sysv, 'header_sha256': sha_bytes(b'test-slice-%d' % s),
                   'arrays': {k: npsave_sha(arrs[k][s]) for k in LB.ARRAYS},
                   'sources': {k: {'sha256': sha_bytes(k.encode())} for k in LB.REAL_SOURCE_KEYS}})
    h['slices'] = sl
    for k in LB.ARRAYS:
        shutil.copy(os.path.join(src_dir, k + '.npy'), os.path.join(out, k + '.npy'))
    data = json.dumps(h, indent=1, sort_keys=True).encode('utf-8')
    with open(os.path.join(out, 'HEADER.json'), 'wb') as f:
        f.write(data)
    return sha_bytes(data), [x['header_sha256'] for x in sl]


class Base(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix='cl739t_')
        cls.feat, cls.labdir, cls.ids = make_fixture_739(cls.tmp)
        cls.dev = C.Dev(cls.feat)
        cls.lab = LB.open_label_table(cls.labdir, cls.feat)
        cls.surf = P.Surfaces(cls.dev)
        cls.objects = P.ObjectTable(cls.ids, cls.dev)
        cls.feas = os.path.join(cls.tmp, 'feasibility_test.md')
        with open(cls.feas, 'w', encoding='utf-8') as f:
            f.write('test stand-in\nCL739-FAMILY2 G_direct: 可行\nCL739-FAMILY2 P_del: 可行\n')
        cls.n = 0

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def out(self, name):
        type(self).n += 1
        return os.path.join(self.tmp, '%s_%03d' % (name, type(self).n))

    def args(self, out, policy='G_direct', family=1, draw=1, form='main', level=4, labels=None, extra=()):
        return ['--features', self.feat, '--labels', labels or self.labdir, '--object-ids', self.ids,
                '--matched', os.path.join(INPUTS, 'development_v2_matched_recordings.csv'),
                '--stat-inference', os.path.join(INPUTS, 'stat_inference.py'), '--out', out,
                '--timing', out + '.timing.json', '--delta', DELTA, '--policy', policy, '--family', str(family),
                '--draw', str(draw), '--form', form, '--level', str(level), '--budgets', BUD, '--threads', '1',
                '--band-replicates', '200', '--feasibility-record', self.feas] + list(extra)

    def run_group(self, out, **kw):
        extra = kw.pop('extra', ())
        return RPL.main(self.args(out, extra=extra, **kw))


# ================================================================================================ P01 derived entry
class P01DerivedEntry(Base):
    def setUp(self):
        self.rf = os.path.join(self.tmp, 'realfmt_%d' % id(self))
        self.hsha, self.slices = make_realformat(self.labdir, self.feat, self.rf)
        self.freeze = os.path.join(self.tmp, 'freeze_stand_in.md')
        with open(self.freeze, 'w', encoding='utf-8') as f:
            f.write('freeze record stand-in\n')

    def unlock(self, **over):
        u = {'format': RPL.UNLOCK_FORMAT, 'accept_real_labels': True, 'label_header_sha256': self.hsha,
             'slice_header_sha256': self.slices, 'addendum05_sha256': P.ADDENDUM05_SHA256,
             'freeze_record_v1_3_sha256': C.sha256_file(self.freeze),
             'feasibility_record_sha256': C.sha256_file(self.feas)}
        u.update(over)
        for k in [k for k, v in over.items() if v is None]:
            del u[k]
        p = os.path.join(self.tmp, 'unlock_%d.json' % (type(self).n + 1000 * len(over)))
        type(self).n += 1
        with open(p, 'w', encoding='utf-8') as f:
            json.dump(u, f)
        return p

    def real_args(self, out, unlock):
        return self.args(out, labels=self.rf, extra=['--unlock', unlock, '--addendum05', ADD05,
                                                     '--freeze-record', self.freeze])

    def test_v1_unlock_refused_before_arrays(self):
        """must fail: a real-format table with a v1 unlock (header only) is refused before any array is read."""
        for k in LB.ARRAYS:                         # arrays removed: any read would raise a different error
            os.remove(os.path.join(self.rf, k + '.npy'))
        v1 = os.path.join(self.tmp, 'unlock_v1.json')
        with open(v1, 'w', encoding='utf-8') as f:
            json.dump({'format': LB.REAL_UNLOCK_FORMAT, 'accept_real_labels': True, 'label_header_sha256': self.hsha,
                       'slice_header_sha256': self.slices}, f)
        out = self.out('p01v1')
        try:
            RPL.main(self.real_args(out, v1))
            got = 'ran'
        except RPL.Refused as e:
            got = 'Refused: %s' % e
        except Exception as e:                      # noqa: BLE001
            got = '%s: %s' % (type(e).__name__, e)
        ok = got.startswith('Refused: unlock is not a cl739')
        self.assertTrue(check('P01.v1_unlock', got[:70], 'Refused (unlock format) before arrays', ok))
        self.assertFalse(os.path.exists(out))

    def test_env_v1_unlock_not_consulted(self):
        os.environ[LB.REAL_UNLOCK_ENV] = os.path.join(self.tmp, 'whatever.json')
        try:
            with self.assertRaises(RPL.Refused):
                RPL.main(self.args(self.out('p01env'), labels=self.rf))
        finally:
            del os.environ[LB.REAL_UNLOCK_ENV]
        check('P01.env', 'Refused', 'Refused', True)

    def test_real_format_runs_unmarked_and_nothing_derived_on_disk(self):
        out = self.out('p01real')
        rc = RPL.main(self.real_args(out, self.unlock()))
        cfg = json.load(open(os.path.join(out, 'CONFIG.json'), encoding='utf-8'))
        hdr = cfg['label_header']
        ok = rc == 0 and hdr.get('synthetic') is False and 'synthetic_marker' not in hdr and cfg['delta_source'] != 'synthetic'
        self.assertTrue(check('P01.real_unmarked', (rc, hdr.get('synthetic'), cfg['delta_source']),
                              (0, False, DELTA), ok))
        self.assertEqual(derived_on_disk(self, out, P.Permutations(self.dev, 1, 1), 'G_direct', 'main', 4), [])

    def test_synthetic_stays_synthetic(self):
        out = self.out('p01syn')
        self.assertEqual(self.run_group(out), 0)
        hdr = json.load(open(os.path.join(out, 'CONFIG.json'), encoding='utf-8'))['label_header']
        ok = hdr.get('synthetic') is True and hdr.get('synthetic_marker') == LB.SYNTHETIC_MARKER
        self.assertTrue(check('P01.synthetic', hdr.get('synthetic'), True, ok))

    def test_derived_file_detector_must_fail(self):
        """must fail: a derived array written as a file is detected."""
        out = self.out('p01det')
        self.assertEqual(self.run_group(out), 0)
        perms = P.Permutations(self.dev, 1, 1)
        d = P.derive(self.dev, self.lab, perms, 'G_direct', self.surf.plant('main', 4))
        np.save(os.path.join(out, 'scores', 'leak.npy'), d['D'])
        hits = derived_on_disk(self, out, perms, 'G_direct', 'main', 4)
        self.assertTrue(check('P01.detector', hits, '[scores/leak.npy]', hits == ['scores/leak.npy']))


def derived_on_disk(t, out, perms, policy, form, k):
    """Every file under out whose bytes contain the np.save image of a derived D / Gdel (whole or one system)."""
    d = P.derive(t.dev, t.lab, perms, policy, t.surf.plant(form, k))
    imgs = []
    for name in ('D', 'Gdel'):
        imgs.append(d[name].tobytes())
        for s in range(3):
            imgs.append(np.ascontiguousarray(d[name][s, 0]).tobytes())
    hits = []
    for f in tree_files(out):
        with open(os.path.join(out, f), 'rb') as fh:
            b = fh.read()
        if any(len(im) > 64 and im in b for im in imgs):
            hits.append(f)
    return hits


# ================================================================================================ P02 draw 0 identity
class P02DrawZero(Base):
    def identical(self, d):
        return all(d[k].tobytes() == self.lab[k].tobytes() and d[k].dtype == self.lab[k].dtype for k in ('D', 'Gdel'))

    def test_both_families_draw0_byte_identical(self):
        for fam in (1, 2):
            perms = P.Permutations(self.dev, fam, 0, self.objects)
            for pol in ('G_direct', 'P_del'):
                d = P.derive(self.dev, self.lab, perms, pol, None)
                self.assertTrue(check('P02.family%d.%s' % (fam, pol), self.identical(d), True, self.identical(d)))

    def test_one_changed_element_fails(self):
        d = P.derive(self.dev, self.lab, P.Permutations(self.dev, 1, 0), 'G_direct', None)
        d['D'][2, 1, 5] = np.nextafter(d['D'][2, 1, 5], np.inf)
        self.assertTrue(check('P02.must_fail', self.identical(d), False, not self.identical(d)))


# ================================================================================================ P03 family 1 and v1.2 identity
def shared_mapping_ok(dev, lab, d, perms, policy='G_direct', plant=None):
    """r2: the planted table's Top-1 must equal permuted background + plant; every other (table, metric) must equal
    the pure permutation (the same src rows for the three systems)."""
    src_row, src_o = perms.index_arrays(dev)
    ok = True
    for name, src in (('D', src_row), ('Gdel', src_o)):
        planted_here = plant is not None and ((policy == 'G_direct') == (name == 'D'))
        for s in range(3):
            for m in range(3):
                exp = lab[name][s, m, src]
                if m == 0 and planted_here:
                    exp = exp + plant
                ok &= np.array_equal(d[name][s, m], exp)
    return bool(ok)


class P03FamilyOne(Base):
    def test_shared_over_systems_and_deletion(self):
        perms = P.Permutations(self.dev, 1, 3)
        d = P.derive(self.dev, self.lab, perms, 'G_direct', self.surf.plant('main', 8))
        ok = shared_mapping_ok(self.dev, self.lab, d, perms, 'G_direct', self.surf.plant('main', 8))
        src_row, _ = perms.index_arrays(self.dev)
        plant = self.surf.plant('main', 8)
        okT = all(np.array_equal(d['D'][s, 0], self.lab['D'][s, 0, src_row] + plant) for s in range(3))
        self.assertTrue(check('P03.shared', (ok, okT), (True, True), ok and okT))

    def test_other_system_permutation_fails(self):
        perms = P.Permutations(self.dev, 1, 3)
        d = P.derive(self.dev, self.lab, perms, 'G_direct', None)
        other, _ = P.Permutations(self.dev, 1, 4).index_arrays(self.dev)
        d['D'][1, 1] = self.lab['D'][1, 1, other]
        ok = shared_mapping_ok(self.dev, self.lab, d, perms)
        self.assertTrue(check('P03.must_fail', ok, False, not ok))

    def test_uniform_and_independent(self):
        """pi uniform over the 14 positions, rho uniform, pi and rho independent (window with L_w = 2)."""
        w = int(np.flatnonzero(self.dev.n_rows == 28)[0])
        n = 6000
        c0, joint = np.zeros(14), 0
        for j in range(1, n + 1):
            pi, rho = P.family1_window(w, j, 2)
            c0[pi[0]] += 1
            joint += int(pi[0] == 0 and rho[0] == 0)
        chi = float(((c0 - n / 14) ** 2 / (n / 14)).sum())
        f = joint / n
        ok = chi < 36.1 and abs(f - 1 / 28) < 4 * math.sqrt((1 / 28) * (27 / 28) / n)   # chi2(13) 0.999 = 34.5
        self.assertTrue(check('P03.uniform', (round(chi, 2), round(f, 4)), ('chi2<36.1', round(1 / 28, 4)), ok))

    def test_own_and_variants_identical_to_v12(self):
        self.assertTrue(V12 and os.path.isdir(os.path.join(V12, 'cl162')), 'set CL739_V12_CODE')
        common = ['--features', self.feat, '--labels', self.labdir,
                  '--matched', os.path.join(INPUTS, 'development_v2_matched_recordings.csv'),
                  '--stat-inference', os.path.join(INPUTS, 'stat_inference.py'), '--budgets', BUD, '--batch', '64',
                  '--rank-windows', '4', '--rank-pairs', '16', '--band-replicates', '300', '--threads', '1']
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
        total = 0
        for name, extra in (('own', []), ('add', ['--label-variant', 'additive', '--diag-out', '@diag']),
                            ('loso', ['--label-variant', 'loso_mean', '--policies', 'G_direct', '--diag-out', '@diag'])):
            outs = {}
            for tag, code in (('v12', V12), ('v13', CODE)):
                o = os.path.join(self.tmp, 'p03_%s_%s' % (name, tag))
                ex = [x.replace('@diag', o + '_diag') for x in extra]
                r = subprocess.run([sys.executable, '-B', '-m', 'cl162.run_pipeline'] + common +
                                   ['--out', o, '--timing', o + '.timing.json'] + ex, cwd=code, env=env,
                                   stdout=subprocess.PIPE, stderr=subprocess.PIPE)
                self.assertEqual(r.returncode, 0, r.stderr.decode()[-2000:])
                outs[tag] = o
            ok, n = trees_identical(outs['v12'], outs['v13'])
            self.assertTrue(check('P03.v12_%s_out' % name, n, 'identical trees', ok), n)
            total += n
            if extra:
                ok, n = trees_identical(outs['v12'] + '_diag', outs['v13'] + '_diag')
                self.assertTrue(check('P03.v12_%s_diag' % name, n, 'identical trees', ok), n)
                total += n
        check('P03.v12_total_files', total, '>0, all identical', total > 0)


# ================================================================================================ P04 family 2
def toy_objects(windows):
    """windows: list of (recording, start, slot ids (14), cand ids) -> a minimal ObjectTable-like object."""
    class T:
        pass
    t = T()
    t.slot = [w[2] for w in windows]
    t.cand = [w[3] for w in windows]
    recs = sorted({w[0] for w in windows})
    t.rec_of_w = np.array([recs.index(w[0]) for w in windows])
    t.objects = {}
    for r, rec in enumerate(recs):
        for role, lists in ((0, t.slot), (1, t.cand)):
            t.objects[(r, role)] = sorted({x for k, w in enumerate(windows) if w[0] == rec for x in lists[k]})
    t.ids = lambda w, role: t.slot[w] if role == 0 else t.cand[w]
    return t


class P04FamilyTwo(Base):
    def subst(self, objs, ids, draw, rec, role):
        return P.substitutes(ids, P.family2_successor(objs, draw, rec, role))

    def test_same_set_adjacent_windows_same_mapping(self):
        objs = ['a%02d' % k for k in range(20)]
        ids1 = objs[:10]
        ids2 = list(reversed(objs[:10]))
        same = all(dict(zip(ids1, self.subst(objs, ids1, j, 0, 0))) == dict(zip(ids2, self.subst(objs, ids2, j, 0, 0)))
                   for j in range(1, 200))
        self.assertTrue(check('P04.same_set', same, True, same))

    def test_redraw_per_window_fails(self):
        objs = ['a%02d' % k for k in range(20)]
        ids = objs[:10]
        diff = sum(dict(zip(ids, self.subst(objs, ids, j, 0, 0))) != dict(zip(ids, self.subst(objs, ids, j + 1000, 0, 0)))
                   for j in range(1, 50))
        self.assertTrue(check('P04.redraw_must_fail', diff, '>0 (mapping changes)', diff > 0))

    def test_removal_changes_at_most_one(self):
        objs = ['b%02d' % k for k in range(30)]
        worst = 0
        worst_old = 0
        for j in range(1, 400):
            ids = objs[:14]
            full = dict(zip(ids, self.subst(objs, ids, j, 3, 0)))
            x = ids[j % 14]
            rest = [o for o in ids if o != x]
            red = dict(zip(rest, self.subst(objs, rest, j, 3, 0)))
            worst = max(worst, sum(1 for o in rest if red[o] != full[o]))
            worst_old = max(worst_old, old05_changes(objs, ids, rest, j))
        ok = worst <= 1 and worst_old > 1
        self.assertTrue(check('P04.removal', (worst, worst_old), ('<=1', 'old05 >1 (must-fail construction)'), ok))

    def test_roles_independent_quarter(self):
        """2 slots and 2 candidates: both swap with frequency 1/4 (independent sigmas); a shared sigma gives 7/24."""
        n = 24000
        both, both_shared = 0, 0
        so, co = ['s1', 's2'], ['c1', 'c2']
        allo = so + co
        for j in range(1, n + 1):
            a = self.subst(so, so, j, 0, 0)
            b = self.subst(co, co, j, 0, 1)
            both += int(a == ['s2', 's1'] and b == ['c2', 'c1'])
            succ = P.family2_successor(allo, j, 0, 0)        # the rejected v0.1 construction: one sigma for both
            a2, b2 = P.substitutes(so, succ), P.substitutes(co, succ)
            both_shared += int(a2 == ['s2', 's1'] and b2 == ['c2', 'c1'])
        f, fs = both / n, both_shared / n
        se = math.sqrt(0.25 * 0.75 / n)
        ok = abs(f - 0.25) < 4 * se and abs(fs - 7 / 24) < 4 * se and abs(fs - 0.25) > 4 * se
        self.assertTrue(check('P04.quarter', (round(f, 4), round(fs, 4)), (0.25, round(7 / 24, 4)), ok))

    def test_window_bijection_and_shared_over_systems(self):
        perms = P.Permutations(self.dev, 2, 2, self.objects)
        okb = all(sorted(pi.tolist()) == list(range(14)) and sorted(rho.tolist()) == list(range(len(rho)))
                  for pi, rho in zip(perms.pi, perms.rho))
        d = P.derive(self.dev, self.lab, perms, 'P_del', self.surf.plant('del', 4))
        ok = shared_mapping_ok(self.dev, self.lab, d, perms, 'P_del', self.surf.plant('del', 4)) and okb
        self.assertTrue(check('P04.bijection_shared', ok, True, ok))

    def test_within_window_uniform(self):
        """7 objects in a recording, 4 present: the induced bijection is uniform over the 24 bijections."""
        objs = ['o%d' % k for k in range(7)]
        ids = ['o1', 'o3', 'o4', 'o6']
        n = 24000
        cnt = {}
        for j in range(1, n + 1):
            t = tuple(self.subst(objs, ids, j, 5, 0))
            cnt[t] = cnt.get(t, 0) + 1
        chi = sum((v - n / 24) ** 2 / (n / 24) for v in cnt.values()) + (24 - len(cnt)) * n / 24
        ok = len(cnt) == 24 and chi < 49.7                 # chi2(23) 0.999
        self.assertTrue(check('P04.uniform24', (len(cnt), round(chi, 2)), (24, '<49.7'), ok))


def old05_changes(objs, ids, rest, j):
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([739, 5, j, 3])))
    kv = rng.random((len(objs), 2))
    kk = {o: kv[q] for q, o in enumerate(objs)}

    def m(present):
        a = sorted(present, key=lambda o: kk[o][0])
        b = sorted(present, key=lambda o: kk[o][1])
        return {a[q]: b[q] for q in range(len(present))}
    f, r = m(ids), m(rest)
    return sum(1 for o in rest if f[o] != r[o])


# ================================================================================================ P05 planting, gate, sign
class P05PlantGateSign(Base):
    def test_formula_and_centering(self):
        X = np.load(os.path.join(self.feat, 'x_oi.npy'))
        XO = np.load(os.path.join(self.feat, 'x_o.npy'))
        n_rows = self.dev.n_rows
        w = np.concatenate([np.full(int(n), 1.0 / int(n)) for n in n_rows])

        def z(c, wt):
            m = np.sum(wt * c) / np.sum(wt)
            return (c - m) / np.sqrt(np.sum(wt * (c - m) ** 2) / np.sum(wt))
        zz = [z(X[:, FV.X_OI_NAMES.index(c)], w) for c in P.MAIN_COLS]
        f = 30 * np.tanh(zz[0]) - 20 * zz[1] + 15 * zz[2] * (zz[3] > 0)
        for a, n in zip(self.dev.row_off, n_rows):
            f[a:a + n] -= f[a:a + n].mean()
        e1 = float(np.max(np.abs(f - self.surf.f)))
        wo = np.full(self.dev.n_o, 1 / 14)
        zo = [z(XO[:, FV.X_O_NAMES.index(c)], wo) for c in P.DEL_COLS]
        fd = (25 * np.tanh(zo[0]) - 10 * zo[1]).reshape(-1, 14)
        fd = (fd - fd.mean(axis=1, keepdims=True)).reshape(-1)
        e2 = float(np.max(np.abs(fd - self.surf.fdel)))
        means = max(abs(math.fsum(self.surf.f[a:a + n].tolist())) for a, n in zip(self.dev.row_off, n_rows))
        ok = e1 < 1e-10 and e2 < 1e-10 and means < 1e-9
        self.assertTrue(check('P05.formula', (e1, e2, means), '<1e-10, <1e-10, <1e-9', ok))

    def test_gate_strict_type7(self):
        v = np.sort(self.surf.gate_value)
        q = float(np.quantile(v, 0.9, method='linear'))          # numpy 'linear' = Hyndman-Fan type 7
        gate = self.surf.gate_value > q
        ok = q == self.surf.gate_q90 and np.array_equal(gate, self.surf.gate) and int(gate.sum()) > 0 \
            and self.surf.gate_ties > 0
        self.assertTrue(check('P05.gate', (self.surf.gate_q90, int(gate.sum()), self.surf.gate_ties),
                              (q, '>0 open', '>0 ties'), ok))

    def test_gate_variants_fail(self):
        """r2: on constructed values where the alternatives differ.  (a) '>=' vs '>' ; (b) other quantile algorithms."""
        va = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 9, 9], dtype=float)
        qa, ga, ta = P.gate_of(va)
        ge = int(np.sum(va >= qa))
        vb = np.arange(10, dtype=float)
        qb, gb, _ = P.gate_of(vb)
        qh = float(np.quantile(vb, 0.9, method='higher'))
        ql = float(np.quantile(vb, 0.9, method='lower'))
        oka = qa == 9.0 and int(ga.sum()) == 0 and ge == 3 and ta == 3
        okb = abs(qb - 8.1) < 1e-12 and int(gb.sum()) == 1 and qh == 9.0 and ql == 8.0 and int(np.sum(vb > qh)) == 0
        self.assertTrue(check('P05.gate_must_fail', ((qa, int(ga.sum()), ge), (qb, int(gb.sum()), qh, ql)),
                              ((9.0, 0, 3), (8.1, 1, 9.0, 8.0)), oka and okb))

    def test_sign(self):
        ok = True
        for w, wid in enumerate(self.surf.window_id):
            dgt = hashlib.sha256(('planted-sign-v1|' + wid).encode()).hexdigest()[-1]
            ok &= self.surf.sigma[w] == (1.0 if int(dgt, 16) % 2 == 0 else -1.0)
        a8 = 8 * P.DELTA_MM / self.surf.A['main']
        okc = self.surf.coef['neg'][8] == a8 and np.array_equal(self.surf.plant('neg', 8), a8 * self.surf.f_n)
        self.assertTrue(check('P05.sign', (bool(ok), bool(okc)), (True, True), ok and okc))


# ================================================================================================ P06 sizes
class P06Sizes(Base):
    def test_linear_and_coefficients(self):
        A = self.surf.A['main']
        A3 = self.surf.size_swap(3.7 * self.surf.f)
        okl = abs(A3 - 3.7 * A) <= 1e-12 * abs(A3)
        okk = all(self.surf.coef['main'][k] == k * P.DELTA_MM / A for k in (2, 4, 8, 16))
        okd = all(self.surf.coef['del'][k] == k * P.DELTA_MM / self.surf.A['del'] for k in (2, 4, 8))
        self.assertTrue(check('P06.linear', (A3, 3.7 * A, okk, okd), 'equal', okl and okk and okd))

    def test_zero_A_stops_ladder(self):
        s = copy.copy(self.surf)
        s.A = dict(self.surf.A, sparse=0.0)
        s.coef = dict(self.surf.coef, sparse={k: None for k in (4, 8, 16)})
        with self.assertRaises(P.LadderNotRun):
            s.plant('sparse', 8)
        plan = DR.plan_stage1(DR.FULL_GRIDS, {'main': True, 'sparse': False, 'del': True})
        n_sparse = sum(1 for x in plan if x['form'] == 'sparse')
        self.assertTrue(check('P06.zeroA', n_sparse, 0, n_sparse == 0))

    def test_zero_gate_surface_gives_A_zero(self):
        A0 = self.surf.size_swap(np.zeros(self.dev.n_oi))
        self.assertTrue(check('P06.A_of_zero', A0, 0.0, A0 == 0.0 and not P.a_valid(A0)))


# ================================================================================================ P07 derived labels reach 3 places
class P07ThreePlaces(Base):
    def test_training_inner_outer_use_derived(self):
        perms = P.Permutations(self.dev, 1, 1)
        big = self.surf.plant('main', 16) * 50.0                   # a large planted component (synthetic check only)
        d = P.derive(self.dev, self.lab, perms, 'G_direct', big)
        cfg = C.Config(budgets=(3, 5, 8), threads=1)
        log = []
        r = C.nested(self.dev, d, 0, 'G_direct', cfg, log)
        # training: every fit's train_table_sha256 equals the TrainTable digest on the derived table
        tt_ok = True
        for rec in log:
            days = {self.dev.day_names.index(x) for x in rec['train_days']}
            tt_ok &= rec['train_table_sha256'] == C.TrainTable(self.dev, d, 0, 'G_direct', days).digest()
        tt_orig = C.TrainTable(self.dev, self.lab, 0, 'G_direct', {self.dev.day_names.index(x) for x in log[0]['train_days']}).digest()
        # inner selection: the chosen candidate's U equals the recomputation on the derived table
        a = 0
        sel = r['selections'][a]
        days = set(range(len(self.dev.day_names))) - self.dev.fold_days(a)
        ch = sel['chosen']
        U_inner_d = U_inner_o = None
        for c in sel['candidates']:
            if c['T'] == ch['T'] and c['grid'] == ch['grid']:
                U_inner_d = c['U']
        # outer scoring: reporter on the derived table
        rep_d = RP.Reporter(self.dev, d, P.DELTA_MM, RP.load_stat_inference(os.path.join(INPUTS, 'stat_inference.py')),
                            RP.Options(replicates=200))
        Ud = C.agg3(self.dev, C.window_values(self.dev, d, 0, r['oof']))['mean']
        Uo = C.agg3(self.dev, C.window_values(self.dev, self.lab, 0, r['oof']))['mean']
        Rd, _ = rep_d.policy(0, r['oof'], 'G_direct', 'swap')
        ok = tt_ok and log[0]['train_table_sha256'] != tt_orig and Rd['1_U']['value'] == Ud and Ud != Uo \
            and U_inner_d == ch['U']
        self.assertTrue(check('P07.three_places', (tt_ok, Rd['1_U']['value'] == Ud, Ud != Uo), (True, True, True), ok))

    def test_original_table_in_scoring_is_detected(self):
        """must fail: scoring with the original table gives a different U on a large planting."""
        perms = P.Permutations(self.dev, 1, 1)
        d = P.derive(self.dev, self.lab, perms, 'G_direct', self.surf.plant('main', 16) * 50.0)
        r = C.nested(self.dev, d, 0, 'G_direct', C.Config(budgets=(3, 5, 8), threads=1), [])
        Ud = C.agg3(self.dev, C.window_values(self.dev, d, 0, r['oof']))['mean']
        Uo = C.agg3(self.dev, C.window_values(self.dev, self.lab, 0, r['oof']))['mean']
        self.assertTrue(check('P07.must_fail', abs(Ud - Uo) > 1.0, True, abs(Ud - Uo) > 1.0))


# ================================================================================================ P08 nested only
class P08NestedOnly(Base):
    def test_no_final(self):
        for pol, form in (('G_direct', 'main'), ('P_del', 'del')):
            out = self.out('p08')
            self.assertEqual(self.run_group(out, policy=pol, form=form, level=2), 0)
            seeds = [json.loads(x)['seed'] for x in open(os.path.join(out, 'fits.jsonl'), encoding='utf-8')]
            finals = [s for s in seeds if (s % 100) // 10 == 5]
            files = tree_files(out)
            ok = len(seeds) == 75 and not finals and not any(f.startswith('final/') for f in files)
            self.assertTrue(check('P08.%s' % pol, (len(seeds), len(finals)), (75, 0), ok))

    def test_other_policy_refused(self):
        with self.assertRaises(SystemExit):
            RPL.main(self.args(self.out('p08x'), policy='G_rank'))
        check('P08.G_rank_refused', 'SystemExit', 'SystemExit', True)


# ================================================================================================ P09 V and V_ref
class P09V(Base):
    def test_known_answer(self):
        dev = self.dev
        acts = C.Actions(dev, 'swap')
        e = int(dev.repl_eval[0]); e2 = int(dev.repl_eval[3])
        acts.g[[e, e2]] = True
        acts.row[e] = int(dev.row_off[0]) + 1
        acts.row[e2] = int(dev.row_off[3])
        plant = np.zeros(dev.n_oi)
        plant[int(dev.row_off[0]) + 1] = 7.0
        plant[int(dev.row_off[3])] = -2.0
        vals = np.zeros(dev.n); vals[e] = 7.0; vals[e2] = -2.0
        exp = C.agg3(dev, vals)['mean']
        # by hand: alpha-weighted sum
        hand = 7.0 * dev.alpha[e] - 2.0 * dev.alpha[e2]
        V = P.V_of(dev, acts, plant)
        ok = V == exp and abs(V - hand) < 1e-15
        self.assertTrue(check('P09.V', V, hand, ok))

    def test_vref_uses_zero_actions(self):
        f = FakeRun(self.dev, {'F1_d01_G_direct_main_k00': 0.0, 'F1_d01_G_direct_main_k04': 9.0},
                    {('F1_d01_G_direct_main_k04', 'main4'): 5.0, ('F1_d01_G_direct_main_k00', 'main4'): 1.5})
        rd = FakeReader(f, B=1, grids={'main': (4,)})
        c = rd.cell('G_direct', 1, 1, 'main', 4, 0.0)
        ok = c['V'] == 5.0 and c['V_ref'] == 1.5 and c['V_minus_Vref'] == 3.5 and c['U_minus_V'] == 4.0
        self.assertTrue(check('P09.Vref', (c['V'], c['V_ref'], c['U_minus_V']), (5.0, 1.5, 4.0), ok))


# ================================================================================================ P10 new saved files
class P10NewFiles(Base):
    def test_pdel_scores_and_rswap(self):
        out = self.out('p10p')
        self.assertEqual(self.run_group(out, policy='P_del', form='del', level=0), 0)
        sc = [np.load(os.path.join(out, 'scores', 'Pdel_slot_scores_s%d.npy' % s)) for s in C.SYSTEMS]
        rs = [os.path.isfile(os.path.join(out, 'rswap', 'Rswap_window_U_s%d.npy' % s)) for s in C.SYSTEMS]
        ok = all(x.shape == (self.dev.n_o,) and np.isfinite(x).all() for x in sc) and all(rs)
        out2 = self.out('p10g')
        self.assertEqual(self.run_group(out2, level=2), 0)
        rs2 = os.listdir(os.path.join(out2, 'rswap'))
        ok2 = rs2 == [] and os.path.isfile(os.path.join(out2, 'scores', 'Esel_scores_s20261006.npy'))
        self.assertTrue(check('P10.files', (ok, rs2), (True, []), ok and ok2))

    def test_pdel_scores_equal_outer_predictions(self):
        cfg = C.Config(budgets=(3, 5, 8), threads=1)
        r = C.nested(self.dev, self.lab, 1, 'P_del', cfg, [], keep_del_scores=True)
        a = r['oof']
        e = np.flatnonzero(a.g)
        okp = all(r['del_scores'][self.dev.widx[x] * 14 + a.o[x] - 1] == a.pred[x] for x in e)
        r2 = C.nested(self.dev, self.lab, 1, 'P_del', cfg, [])
        same = r2['oof'].digest() == a.digest() and 'del_scores' not in r2
        self.assertTrue(check('P10.scores', (bool(okp), same), (True, True), okp and same))


# ================================================================================================ P11 unlock fields
class P11Unlock(P01DerivedEntry):
    def test_each_field(self):
        results = []
        cases = [('format', {'format': 'cl162-real-label-unlock-v1'}), ('accept', {'accept_real_labels': False}),
                 ('header', {'label_header_sha256': '0' * 64}), ('slices', {'slice_header_sha256': self.slices[::-1]}),
                 ('add05', {'addendum05_sha256': '1' * 64}), ('freeze', {'freeze_record_v1_3_sha256': '2' * 64}),
                 ('feas', {'feasibility_record_sha256': '3' * 64})]
        for k in RPL.UNLOCK_KEYS:
            cases.append(('missing_' + k, {k: None}))
        for name, over in cases:
            out = self.out('p11')
            try:
                RPL.main(self.real_args(out, self.unlock(**over)))
                got = 'ran'
            except RPL.Refused:
                got = 'Refused'
            results.append((name, got))
            check('P11.%s' % name, got, 'Refused', got == 'Refused')
        ok_all = all(g == 'Refused' for _, g in results)
        out = self.out('p11ok')
        rc = RPL.main(self.real_args(out, self.unlock()))
        self.assertTrue(check('P11.all', (sum(g == 'Refused' for _, g in results), rc), (len(cases), 0),
                              ok_all and rc == 0))

    def test_wrong_files_passed(self):
        out = self.out('p11f')
        other = os.path.join(self.tmp, 'other.md')
        with open(other, 'w') as f:
            f.write('x')
        a = self.args(out, labels=self.rf, extra=['--unlock', self.unlock(), '--addendum05', ADD05,
                                                  '--freeze-record', other])
        with self.assertRaises(RPL.Refused):
            RPL.main(a)
        check('P11.wrong_file', 'Refused', 'Refused', True)


# ================================================================================================ P12 seed table
class P12Seeds(Base):
    def test_streams_independent_of_policy_system_level_form(self):
        outs = []
        for pol, form, lev in (('G_direct', 'main', 0), ('G_direct', 'main', 8), ('G_direct', 'sparse', 8),
                               ('P_del', 'del', 4)):
            o = self.out('p12')
            self.assertEqual(self.run_group(o, policy=pol, form=form, level=lev, family=2, draw=3), 0)
            outs.append(json.load(open(os.path.join(o, 'CONFIG.json'), encoding='utf-8'))['derivation']['permutation_sha256'])
        d1 = {P.Permutations(self.dev, 1, 3).digest() for _ in range(2)}
        ok = len(set(outs)) == 1 and len(d1) == 1 and outs[0] == P.Permutations(self.dev, 2, 3, self.objects).digest()
        self.assertTrue(check('P12.same_digest', len(set(outs)), 1, ok))

    def test_level_in_seed_fails(self):
        a = P.Permutations(self.dev, 1, 3).digest()
        b = P.Permutations(self.dev, 1, 4).digest()        # a stream that depends on anything else changes the digest
        self.assertTrue(check('P12.must_fail', a != b, True, a != b))


# ================================================================================================ P13 driver
class P13Driver(Base):
    def config(self, root, **over):
        c = {'mode': 'rehearsal', 'root': root, 'code_dir': CODE, 'python': sys.executable, 'features': self.feat,
             'labels': self.labdir, 'object_ids': self.ids,
             'matched': os.path.join(INPUTS, 'development_v2_matched_recordings.csv'),
             'stat_inference': os.path.join(INPUTS, 'stat_inference.py'), 'delta': DELTA, 'threads': 1,
             'parallel': 2, 'gpu_check': False, 'budgets': BUD, 'band_replicates': 200, 'poll_s': 1, 'launch_gap_s': 0,
             'feasibility_record': self.feas, 'identity_reference': os.path.join(self.tmp, 'p13_ref'),
             'identity_reference_reports': {'P7': os.path.join(self.tmp, 'p13_ref', 'report_P7.json'),
                                            'P8': os.path.join(self.tmp, 'p13_ref', 'report_P8.json')},
             'cost_levels_file': self.cost1, 'cost_sets_file': self.cost2, 'stage0_draws': 3, 'max_tries': 3,
             'rehearsal': {'B_full': 3, 'B_reduced': 3, 'grids': {'main': [2, 4], 'sparse': [8], 'del': [4], 'neg': [8]},
                           'inject': {'F1_d01_P_del_del_k04': 'crash:1', 'F1_d02_G_direct_main_k04': 'fitstop:2'}}}
        c.update(over)
        p = root + '.config.json'
        with open(p, 'w', encoding='utf-8') as f:
            json.dump(c, f)
        return p

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.cost1 = os.path.join(cls.tmp, 'cost1.txt')
        cls.cost2 = os.path.join(cls.tmp, 'cost2.txt')
        with open(cls.cost1, 'w') as f:
            f.write('G_DIRECT_SET_SECONDS=4097 P_DEL_SET_SECONDS=1608\n')
        with open(cls.cost2, 'w') as f:
            f.write('TOTAL_UPPER_19 g_sets=40 p_sets=30 hours_syn=58.9 hours_slow=163.6\n')
        ref = os.path.join(cls.tmp, 'p13_ref')        # v1.3 run_pipeline own --no-final = the identity reference
        from cl162 import run_pipeline as RPP
        rc = RPP.main(['--features', cls.feat, '--labels', cls.labdir,
                       '--matched', os.path.join(INPUTS, 'development_v2_matched_recordings.csv'),
                       '--stat-inference', os.path.join(INPUTS, 'stat_inference.py'), '--out', ref,
                       '--timing', ref + '.timing.json', '--budgets', BUD, '--threads', '1', '--band-replicates', '200',
                       '--policies', 'G_direct,P_del', '--no-final', '--delta', DELTA])
        assert rc == 0

    def test_chain_inject_resume(self):
        root = os.path.join(self.tmp, 'p13_chain')
        cfgp = self.config(root, rehearsal=dict(json.load(open(self.config(root + '_x'), encoding='utf-8'))['rehearsal'],
                                                stop_after_launches=4))
        r1 = subprocess.run([sys.executable, '-B', '-m', 'cl162.driver_planted', '--config', cfgp], cwd=CODE,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        cfg2 = self.config(root)                     # restart without the disconnect: resume
        r2 = subprocess.run([sys.executable, '-B', '-m', 'cl162.driver_planted', '--config', cfg2], cwd=CODE,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        lines = open(os.path.join(root, 'driver', 'progress.log'), encoding='utf-8').read().splitlines()
        bad = [ln for ln in lines if not DR.PROGRESS_RE.match(ln)]
        st = json.load(open(os.path.join(root, 'groups', 'F1_d01_P_del_del_k04', 'STATUS.json'), encoding='utf-8'))
        fs = json.load(open(os.path.join(root, 'groups', 'F1_d02_G_direct_main_k04', 'STATUS.json'), encoding='utf-8'))
        sel = json.load(open(os.path.join(root, 'driver', 'selection_record.json'), encoding='utf-8'))
        ok = (r1.returncode == 0 and r2.returncode == 0 and not bad and 'DONE' in lines[-1]
              and [t['outcome'] for t in st['tries']] == ['engineering_failure', 'complete']
              and os.path.isdir(os.path.join(root, 'groups', 'F1_d01_P_del_del_k04', 'try01'))
              and fs['outcome'] == 'fit_incomplete' and sel['identity']['all_same'] is True
              and any(ln.split(' ', 1)[1].startswith('EXIT rehearsal_disconnect') for ln in lines)
              and os.path.isfile(os.path.join(root, 'readout', 'readout.json')))
        self.assertTrue(check('P13.chain', (r1.returncode, r2.returncode, len(bad), [t['outcome'] for t in st['tries']],
                                            fs['outcome'], sel['identity']['all_same']),
                              (0, 0, 0, ['engineering_failure', 'complete'], 'fit_incomplete', True), ok),
                        (r1.stderr.decode()[-3000:], r2.stderr.decode()[-3000:], bad))

    def test_progress_with_gain_number_fails(self):
        bad = '2026-11-28T21:00:00+08:00 END F1_d01_G_direct_main_k04 try01 rc=0 complete U=1.23'
        bad2 = '2026-11-28T21:00:00+08:00 V 0.51'
        ok = not DR.PROGRESS_RE.match(bad) and not DR.PROGRESS_RE.match(bad2)
        self.assertTrue(check('P13.progress_must_fail', ok, True, ok))

    def test_b_decision_branches(self):
        st1 = DR.plan_stage1(DR.FULL_GRIDS, {'main': True, 'sparse': True, 'del': True})
        lo = DR.b_decision(10.0, st1, (4097, 1608), (40, 30))
        hi = DR.b_decision(60.0, st1, (4097, 1608), (40, 30))
        n1 = 10 * 4097 + 5 * 1608
        exp_lo = 10.0 * (40 * 4097 + 30 * 1608) / n1
        ok = lo['B'] == 19 and hi['B'] == 9 and lo['extrapolated_hours'] == exp_lo and lo['stage1_groups'] == {'G_direct': 10, 'P_del': 5}
        self.assertTrue(check('P13.B', (lo['B'], hi['B'], round(lo['extrapolated_hours'], 3)), (19, 9, round(exp_lo, 3)), ok))

    def test_plans(self):
        lad = {'G_main': {'L1': 4, 'below': 2}, 'G_sparse': {'L1': 4, 'below': 0}, 'P_main': {'L1': None}}
        existing = [DR.spec_gid(x) for x in DR.plan_stage1(DR.FULL_GRIDS, {'main': True, 'sparse': True, 'del': True})
                    + DR.plan_stage2(19, DR.FULL_GRIDS, {'main': True, 'sparse': True, 'del': True})]
        p3 = [DR.spec_gid(x) for x in DR.plan_stage3(lad, {'G_direct': True, 'P_del': True}, existing)]
        exp = ['F1_d02_G_direct_main_k02', 'F1_d03_G_direct_main_k04', 'F1_d03_G_direct_main_k02',
               'F1_d02_G_direct_sparse_k04', 'F1_d03_G_direct_sparse_k04',
               'F2_d01_G_direct_main_k00', 'F2_d01_G_direct_main_k04', 'F2_d01_G_direct_main_k02']
        p3b = [DR.spec_gid(x) for x in DR.plan_stage3(lad, {'G_direct': False, 'P_del': True}, existing)]
        fu = [DR.spec_gid(x) for x in DR.plan_followup(9, {'G_direct': False, 'P_del': True}, [])]
        ok = p3 == exp and not any(x.startswith('F2') for x in p3b) and len(fu) == 9 and all('P_del' in x for x in fu)
        self.assertTrue(check('P13.plans', (p3, len(fu)), (exp, 9), ok))


# ================================================================================================ P14 identity check
class P14Identity(Base):
    def test_identity_equals_reference_and_byte_change_fails(self):
        ref = os.path.join(self.tmp, 'p14_ref')
        from cl162 import run_pipeline as RPP
        self.assertEqual(RPP.main(['--features', self.feat, '--labels', self.labdir,
                                   '--matched', os.path.join(INPUTS, 'development_v2_matched_recordings.csv'),
                                   '--stat-inference', os.path.join(INPUTS, 'stat_inference.py'), '--out', ref,
                                   '--timing', ref + '.t.json', '--budgets', BUD, '--threads', '1',
                                   '--band-replicates', '200', '--policies', 'G_direct,P_del', '--delta', DELTA]), 0)
        idirs = {}
        for pol, form in (('G_direct', 'main'), ('P_del', 'del')):
            o = self.out('p14_%s' % pol)
            self.assertEqual(self.run_group(o, policy=pol, form=form, level=0, draw=0), 0)
            idirs[pol] = o
        res = DR.identity_compare(idirs, ref)
        ok1 = res['all_same']
        p = os.path.join(ref, 'actions', 'P_del_s20261007.csv')
        b = bytearray(open(p, 'rb').read())
        b[-3] = ord('9') if b[-3] != ord('9') else ord('8')
        open(p, 'wb').write(bytes(b))
        res2 = DR.identity_compare(idirs, ref)
        self.assertTrue(check('P14.identity', (ok1, res2['all_same']), (True, False), ok1 and not res2['all_same']))


# ================================================================================================ P15 readout branches
class FakeRun:
    """A run with given three-system mean U per group id and V per (group of the actions, surface key)."""

    def __init__(self, dev, U, V, incomplete=()):
        self.dev = dev
        self.Ud, self.Vd, self.incomplete = U, V, set(incomplete)
        self.groups = {g: {'report': {'complete': g not in self.incomplete,
                                      'mean_of_systems': {'U': {'value': u}}}} for g, u in U.items()}

    def has(self, g):
        return g in self.Ud

    def complete(self, g):
        return g in self.Ud and g not in self.incomplete

    def U(self, g):
        return self.Ud[g] if self.complete(g) else RO.NA

    def U_sys(self, g, s):
        return self.U(g)

    def V(self, g, plant):
        v = self.Vd.get((g, plant), RO.NA)
        return [v] * 3, v


class FakeReader(RO.Reader):
    def plant(self, form, k):
        return '%s%d' % (form, k)


def ladder_run(dev, U1, V1, Vr1, zeros, extra=None, incomplete=()):
    """G_main ladder on grid (2,4,8,16): U1/V1 per level on draw 1, Vr1 per level (zero actions on that surface)."""
    U, V = {}, {}
    for d, u in enumerate(zeros, 1):
        U[RO.zero_gid('G_direct', 1, d)] = u
    for k in (2, 4, 8, 16):
        g = RO.gid('G_direct', 1, 1, 'main', k)
        U[g] = U1[k]
        V[(g, 'main%d' % k)] = V1[k]
        V[(RO.zero_gid('G_direct', 1, 1), 'main%d' % k)] = Vr1[k]
    for (g, u, vs) in (extra or []):
        U[g] = u
        V.update(vs)
    return FakeRun(dev, U, V, incomplete)


class P15Readout(Base):
    def rd(self, run, B=3):
        return FakeReader(run, B, {'main': (2, 4, 8, 16)})

    def test_strict_and_branches(self):
        D = P.DELTA_MM
        # recovery strict: U == max(Delta, M) is not recovery
        self.assertTrue(check('P15.strict_U', RO.recovered(D, 1.0, 0.0, D, 0.0), False, RO.recovered(D, 1.0, 0.0, D, 0.0) is False))
        self.assertTrue(check('P15.strict_V', RO.recovered(5.0, 0.0, 0.0, D, 0.0), False, RO.recovered(5.0, 0.0, 0.0, D, 0.0) is False))
        self.assertTrue(check('P15.partial', RO.partial(2.0, 1.0, 0.5, D, 0.0), True, RO.partial(2.0, 1.0, 0.5, D, 0.0) is True))
        self.assertTrue(check('P15.NA', RO.recovered(math.nan, 1.0, 0.0, D, 0.0), None, RO.recovered(math.nan, 1.0, 0.0, D, 0.0) is None))
        # M above Delta: Delta < U <= M with V > max(0, V_ref) -> partial, not recovery
        r = RO.recovered(4.0, 1.0, 0.0, D, 4.0)
        self.assertTrue(check('P15.M', r, False, r is False))

    def test_no_L1_nonmonotone_boundary(self):
        dev = self.dev
        zeros = [0.1, -0.2, 0.3]
        none = ladder_run(dev, {2: 0, 4: 0, 8: 0, 16: 0}, {2: 0, 4: 0, 8: 0, 16: 0}, {2: 0, 4: 0, 8: 0, 16: 0}, zeros)
        lad = self.rd(none).ladder('G_main', 'G_direct', 'main')
        self.assertTrue(check('P15.noL1', lad['L1'], None, lad['L1'] is None))
        nm = ladder_run(dev, {2: 0, 4: 9, 8: 0, 16: 9}, {2: 0, 4: 2, 8: 0, 16: 2}, {2: 0, 4: 0, 8: 0, 16: 0}, zeros)
        lad = self.rd(nm).ladder('G_main', 'G_direct', 'main')
        self.assertTrue(check('P15.nonmonotone', (lad['L1'], lad['monotone']), (4, False), lad['L1'] == 4 and not lad['monotone']))
        # boundary: L1 = 8 recovered on draw 1; draws 2, 3: L1 recovered on 2, not on 3 -> inconsistent
        ex = []
        for d, ok in ((2, True), (3, False)):
            g = RO.gid('G_direct', 1, d, 'main', 8)
            gb = RO.gid('G_direct', 1, d, 'main', 4)
            ex.append((g, 9.0 if ok else 1.0, {(g, 'main8'): 2.0, (RO.zero_gid('G_direct', 1, d), 'main8'): 0.0}))
            ex.append((gb, 0.0, {(gb, 'main4'): 0.0, (RO.zero_gid('G_direct', 1, d), 'main4'): 0.0}))
        bd = ladder_run(dev, {2: 0, 4: 0, 8: 9, 16: 9}, {2: 0, 4: 0, 8: 2, 16: 2}, {2: 0, 4: 0, 8: 0, 16: 0}, zeros, ex)
        lad = self.rd(bd).ladder('G_main', 'G_direct', 'main')
        self.assertTrue(check('P15.boundary', (lad['L1'], lad['boundary_consistent'], lad['L_star']), (8, False, None),
                              lad['L1'] == 8 and lad['boundary_consistent'] is False and lad['L_star'] is None))
        # consistent boundary -> L* = 8
        ex2 = [(g, 9.0, vs) if g.endswith('k08') else (g, u, vs) for g, u, vs in ex]
        ex2 = [(g, u, {k: (2.0 if k[0] == g and g.endswith('k08') else v) for k, v in vs.items()}) for g, u, vs in ex2]
        ok_run = ladder_run(dev, {2: 0, 4: 0, 8: 9, 16: 9}, {2: 0, 4: 0, 8: 2, 16: 2}, {2: 0, 4: 0, 8: 0, 16: 0}, zeros, ex2)
        lad = self.rd(ok_run).ladder('G_main', 'G_direct', 'main')
        self.assertTrue(check('P15.Lstar', lad.get('L_star'), 8, lad.get('L_star') == 8))

    def test_negative_control_and_priority(self):
        dev = self.dev
        zeros = [0.1, -0.2, 0.3]
        base = ladder_run(dev, {2: 0, 4: 0, 8: 9, 16: 9}, {2: 0, 4: 0, 8: 2, 16: 2}, {2: 0, 4: 0, 8: 0, 16: 0}, zeros)
        gneg = RO.gid('G_direct', 1, 1, 'neg', 8)
        # clause 1: U > Delta and V > max(0, V_ref)
        base.Ud[gneg] = 4.0
        base.groups[gneg] = {'report': {'complete': True, 'mean_of_systems': {'U': {'value': 4.0}}}}
        base.Vd[(gneg, 'neg8')] = 1.0
        for d in (1, 2, 3):
            base.Vd[(RO.zero_gid('G_direct', 1, d), 'neg8')] = 0.0
        rd = self.rd(base)
        nc = rd.negative_control()
        self.assertTrue(check('P15.neg_clause1', (nc['fail_clause_U_and_V'], nc['failed']), (True, True), nc['failed']))
        cls = rd.classes(rd.l1_decisions(), nc)
        self.assertTrue(check('P15.priority', cls['G_main'], 'negative_control_failed...', cls['G_main'].startswith('negative')))
        # clause 2 only: U below Delta, V equal to the zero max is NOT a failure, strictly above is
        base.Ud[gneg] = 1.0
        base.groups[gneg]['report']['mean_of_systems']['U']['value'] = 1.0
        base.Vd[(RO.zero_gid('G_direct', 1, 2), 'neg8')] = 1.0
        nc2 = self.rd(base).negative_control()
        base.Vd[(RO.zero_gid('G_direct', 1, 2), 'neg8')] = 0.9
        nc3 = self.rd(base).negative_control()
        ok = (not nc2['failed']) and nc3['fail_clause_V_above_zero_max'] and nc3['failed']
        self.assertTrue(check('P15.neg_clause2', (nc2['failed'], nc3['failed']), (False, True), ok))

    def test_incomplete_priority_over_nonmonotone(self):
        dev = self.dev
        zeros = [0.1, -0.2, 0.3]
        nm = ladder_run(dev, {2: 0, 4: 9, 8: 0, 16: 9}, {2: 0, 4: 2, 8: 0, 16: 2}, {2: 0, 4: 0, 8: 0, 16: 0}, zeros,
                        incomplete=[RO.gid('G_direct', 1, 1, 'main', 2)])
        rd = self.rd(nm)
        nc = {'failed': False, 'undetermined': False}
        cls = rd.classes(rd.l1_decisions(), nc)
        self.assertTrue(check('P15.incomplete_first', cls['G_main'], 'fit_incomplete', cls['G_main'] == 'fit_incomplete'))

    def test_position_and_all_abstain(self):
        pos = RO.Reader.position(1.0, [0.0, 1.0, 2.0, RO.NA])
        ok = pos['valid_draws'] == 3 and pos['below'] == 1 and pos['tied'] == 1 and pos['above'] == 1 \
            and pos['position'] == 2 and abs(pos['real_minus_zero_mean']) < 1e-15 and abs(pos['mc_se'] - 1 / math.sqrt(3)) < 1e-15
        self.assertTrue(check('P15.position', (pos['below'], pos['tied'], pos['above'], pos['mc_se']), (1, 1, 1, 1 / math.sqrt(3)), ok))
        z = RO.Reader.position(0.0, [0.0, 0.0])                       # all-abstain draws: U = 0 valid
        na = RO.Reader.position(RO.NA, [1.0])
        self.assertTrue(check('P15.abstain', (z['valid_draws'], z['tied'], na['position']), (2, 2, 'nan'),
                              z['valid_draws'] == 2 and z['tied'] == 2 and math.isnan(na['position'])))

    def test_trigger(self):
        dev = self.dev
        f = FakeRun(dev, {RO.zero_gid('G_direct', 1, d): u for d, u in ((1, 0.0), (2, 1.0), (3, 2.0))}
                    | {RO.zero_gid('P_del', 1, d): u for d, u in ((1, 0.0), (2, 1.0), (3, 2.0))}, {})
        rd = self.rd(f)
        t1 = rd.trigger({'G_direct': 2.0, 'P_del': 1.0})               # equal to the max: not strictly above
        t2 = rd.trigger({'G_direct': 2.5, 'P_del': 1.0})
        t3 = rd.trigger({'G_direct': 1.0, 'P_del': -0.1})
        ok = not t1['triggered_by_position'] and t2['triggered_by_position'] and t3['triggered_by_position']
        self.assertTrue(check('P15.trigger', (t1['triggered_by_position'], t2['triggered_by_position'],
                                              t3['triggered_by_position']), (False, True, True), ok))

    def test_family2_capture_undetermined(self):
        dev = self.dev
        zeros = [0.1, -0.2, 0.3]
        g2 = RO.gid('G_direct', 2, 1, 'main', 8)
        g2b = RO.gid('G_direct', 2, 1, 'main', 4)
        z2 = RO.zero_gid('G_direct', 2, 1)
        ex = [(g2, 9.0, {(g2, 'main8'): 2.0, (z2, 'main8'): 0.5}), (g2b, 0.0, {(g2b, 'main4'): 0.0, (z2, 'main4'): 0.0}),
              (z2, 0.0, {})]
        run = ladder_run(dev, {2: 0, 4: 0, 8: 9, 16: 9}, {2: 0, 4: 0, 8: 2, 16: 2}, {2: 0, 4: 0, 8: 0, 16: 0}, zeros, ex)
        rd = self.rd(run)
        lad = {'G_main': rd.ladder('G_main', 'G_direct', 'main')}
        f2 = rd.family2_check(lad, {'G_direct': True, 'P_del': False}, followup_ran=False)
        ok = f2['G_main']['capture_agrees'] is True and f2['G_main']['full_recovery_agrees'] == 'undetermined' \
            and f2['P_main']['run'] is False
        self.assertTrue(check('P15.family2', (f2['G_main']['capture_agrees'], f2['G_main']['full_recovery_agrees']),
                              (True, 'undetermined'), ok))


# ================================================================================================ P16 stage 0
class P16Stage0(Base):
    def brute(self, family, draws):
        dev, ob = self.dev, self.objects
        pairs, _ = S0.adjacent_pairs(dev, ob)
        N = [0, 0]
        Ssum = [0, 0]
        for j in range(1, draws + 1):
            sub = S0.substitute_ids(dev, ob, family, j)
            for e, e2 in pairs:
                if not (dev.repl[e] and dev.repl[e2]):
                    continue
                w, w2 = int(dev.widx[e]), int(dev.widx[e2])
                for role in (0, 1):
                    a, b = ob.ids(w, role), ob.ids(w2, role)
                    for x in set(a) & set(b):
                        if j == 1:
                            N[role] += 1
                        Ssum[role] += int(sub[role][w][a.index(x)] == sub[role][w2][b.index(x)])
        return N, Ssum

    def test_counts_rule_and_refusal(self):
        out = self.out('p16')
        rc = S0.main(['--features', self.feat, '--object-ids', self.ids, '--out', out, '--draws', '4'])
        r = json.load(open(os.path.join(out, 'stage0.json'), encoding='utf-8'))['retention']
        N1, S1 = self.brute(1, 4)
        N2, S2 = self.brute(2, 4)
        okc = [r['N_r']['slot'], r['N_r']['cand']] == N1 == N2 and \
            [r['families']['family1']['slot']['S_sum'], r['families']['family1']['cand']['S_sum']] == S1 and \
            [r['families']['family2']['slot']['S_sum'], r['families']['family2']['cand']['S_sum']] == S2
        rule = r['rule']
        okr = all(rule[nm]['passes'] == (N1[i] > 0 and 2 * (S2[i] - S1[i]) > 4 * N1[i] - S1[i]) for i, nm in enumerate(('slot', 'cand')))
        exp_concl = {'P_del': '可行' if rule['slot']['passes'] else '不可行',
                     'G_direct': '可行' if rule['slot']['passes'] and rule['cand']['passes'] else '不可行'}
        okk = r['conclusion']['P_del'] == exp_concl['P_del'] and r['conclusion']['G_direct'] == exp_concl['G_direct']
        self.assertTrue(check('P16.counts', (N1, S1, S2, rc), 'brute force equal, rc 0', okc and okr and okk and rc == 0))

    def test_rule_flips_with_one_count(self):
        """must fail: the integer rule changes when S_2 moves across the boundary by one."""
        N, S1 = 100, 40
        boundary = (19 * N - S1)                    # 2 (S2 - S1) > boundary
        S2a = S1 + boundary // 2                   # 2 (S2 - S1) <= boundary
        S2b = S2a + 1
        a, b = 2 * (S2a - S1) > boundary, 2 * (S2b - S1) > boundary
        self.assertTrue(check('P16.rule_flip', (a, b), (False, True), (not a) and b))

    def test_duplicate_start_stops_and_cache_refused(self):
        obj = json.load(open(self.ids, encoding='utf-8'))
        ws = obj['windows']
        rec0 = ws[0]['recording_id']
        same = [w for w in ws if w['recording_id'] == rec0]
        same[1]['start_time'] = same[0]['start_time']
        p = os.path.join(self.tmp, 'ids_dup.json')
        json.dump(obj, open(p, 'w', encoding='utf-8'))
        out = self.out('p16d')
        rc = S0.main(['--features', self.feat, '--object-ids', p, '--out', out, '--draws', '2'])
        r = json.load(open(os.path.join(out, 'stage0.json'), encoding='utf-8'))['retention']
        ok1 = rc == 5 and r['stop_reason'] and r['conclusion'] == {'P_del': '不可行', 'G_direct': '不可行',
                                                                   'basis': r['conclusion']['basis']}
        obj2 = json.load(open(self.ids, encoding='utf-8'))
        obj2['source'] = 'cache'
        p2 = os.path.join(self.tmp, 'ids_cache.json')
        json.dump(obj2, open(p2, 'w', encoding='utf-8'))
        with self.assertRaises(SystemExit):
            S0.main(['--features', self.feat, '--object-ids', p2, '--out', self.out('p16c'), '--draws', '2'])
        self.assertTrue(check('P16.stop_refuse', (rc, bool(r['stop_reason'])), (5, True), ok1))


# ================================================================================================ P17 (supplement 01)
class P17OverlapExpectation(Base):
    """Supplement 01 s2: E[S_2,r] = draws x sum(|W1 & W2| x IoU); family 2 consistent, old05 inconsistent (lower)."""

    def test_expectation_and_old05_fails(self):
        draws = 19
        out = self.out('p17')
        rc = S0.main(['--features', self.feat, '--object-ids', self.ids, '--out', out, '--draws', str(draws)])
        st = json.load(open(os.path.join(out, 'stage0.json'), encoding='utf-8'))['retention']
        # independent recomputation of the overlap sums from the object table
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
            okold = c['old05_superseded']['consistent'] is False and c['old05_superseded']['actual'] < c['old05_superseded']['expected']
            okN = st['overlap'][nm]['sum_intersection'] == n_int[role] == st['N_r'][nm]
            oks.append(okE and ok2 and okold and okN)
            check('P17.%s' % nm, (round(c['family2']['z'], 2), round(c['old05_superseded']['z'], 2), okE, okN),
                  ('|z|<=4', 'z<-4', True, True), oks[-1])
        ok = rc == 0 and all(oks) and n_rows == len(pairs)
        self.assertTrue(check('P17.all', (rc, oks, n_rows), (0, [True, True], len(pairs)), ok))


if __name__ == '__main__':
    unittest.main()
