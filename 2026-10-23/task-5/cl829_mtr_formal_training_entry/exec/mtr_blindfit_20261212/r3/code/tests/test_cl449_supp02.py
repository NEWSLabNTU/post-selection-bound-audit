"""CL449 supplement 02: tests for review findings 1-6 and 8 (production entry points, independent references).
No real label is read; the real-reader test uses a synthetic H5 in the CL133 writer layout and a synthetic unlock.

Run:  python -B -m unittest -v tests.test_cl449 tests.test_cl449_supp02      (from the code root)
"""
import hashlib
import json
import math
import os
import shutil
import stat
import sys
import tempfile
import time
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import pipeline_local as PL  # noqa: E402
import standin_data as SD  # noqa: E402
import test_cl449 as T  # noqa: E402

import numpy as np  # noqa: E402

from cl162 import core as PC  # noqa: E402
import cl245_core as Z  # noqa: E402
from cl449 import codefiles, fitcore, inputs, pdiff  # noqa: E402

LINUX = sys.platform.startswith('linux')


def first_repl(lf):
    return lf.dev.window_id[int(lf.r_idx[0])]


# ================================================================================================ finding 8
class ProductionBoundaries(unittest.TestCase):
    def test_fold_training_fields_ignore_excluded_labels_at_production_boundary(self):
        lf, E, _ = T.synthetic_fd()
        for k in (0, 3):
            caps = []
            for EE in (E, None):
                if EE is None:
                    EE = E.copy()
                    EE[lf.dev.fold == k] += 0.41 + 0.07 * np.arange(30)[None, :, None] / 30.0
                cap = {}
                fd = fitcore.FitData(PC, lf.dev, EE, lf.F0, lf.YALL, lf.KIND)
                fitcore.fold_scores(fd, {'fold_fit': lambda kk, d, cap=cap: cap.__setitem__(kk, d)})
                fin = fitcore.final_refit(fd, {'alpha': 10.0}, {'alpha': 1e3})
                caps.append((cap, fin))
            (c1, f1), (c2, f2) = caps
            np.testing.assert_array_equal(c1[k]['R_train'], c2[k]['R_train'])
            self.assertEqual(c1[k]['cuts'], c2[k]['cuts'])
            for a in fitcore.ALPHAS:
                np.testing.assert_array_equal(c1[k]['rhat'][a], c2[k]['rhat'][a])
            self.assertEqual(sorted(c1[k]['n6']), sorted(c2[k]['n6']))
            for s_ in c1[k]['n6']:
                np.testing.assert_array_equal(c1[k]['n6'][s_][0], c2[k]['n6'][s_][0])
            others = [j for j in c1 if j != k]
            self.assertTrue(any(not np.array_equal(c1[j]['R_train'], c2[j]['R_train']) for j in others))
            self.assertFalse(np.array_equal(f1['ridge_N6'].beta, f2['ridge_N6'].beta))   # full refit uses every fold

    def test_tied_scores_through_production_grid(self):
        dev = T.FakeDev([[2], [1, 1]])          # day 0: one recording of 2 windows; day 1: two single-window recordings
        sc = np.array([3.0, 3.0, 1.0, 2.0]); u = np.array([1.0, 2.0, 4.0, 8.0])
        rows = Z.grid_candidates(PC, dev, sc, u, np.arange(4), np.ones(4, dtype=bool))

        def hand(tau):                           # independent: strict gate, zero extension, rec -> day -> mean
            act = sc > tau
            inc = np.where(act, u, 0.0); g = act.astype(float)
            U = ((inc[0] + inc[1]) / 2.0 + (inc[2] + inc[3]) / 2.0) / 2.0
            rate = ((g[0] + g[1]) / 2.0 + (g[2] + g[3]) / 2.0) / 2.0
            return U, rate
        tied = [r for r in rows if r['tau'] == 3.0]
        self.assertTrue(tied)                    # a threshold exactly at the tied value occurs
        for r in rows:
            U, rate = hand(r['tau'])
            self.assertEqual((r['U'], r['rate']), (U, rate), r['grid'])
        for r in tied:
            self.assertEqual(r['U'], 0.0)        # the two windows at exactly tau do not act

    def test_pdiff_input_tensor_initial_bytes_and_draws_independent(self):
        import csv
        import torch
        import torch.nn as nn
        inf_ = T.info()
        b = T.bind()
        lf = PL.label_free(b, 20261006)
        fdir = inf_['features']
        rows = list(csv.DictReader(open(os.path.join(fdir, 'eval_windows.csv'), encoding='utf-8')))
        x_o = np.load(os.path.join(fdir, 'x_o.npy'))
        pos = [PL.FV.X_O_NAMES.index('ctx_' + n) for n in PL.FV.CTX_NAMES]
        rep = [r for r in rows if r['replaceable'] == '1']
        X = np.array([[x_o[int(r['widx']) * 31, q] for q in pos] + [int(r['N_w']) / 100.0, int(r['L_w']) / 100.0]
                      for r in rep])
        np.testing.assert_array_equal(np.ascontiguousarray(lf.F0[:, :20]), X)            # known fixture values
        n_rec = {}
        for r in rows:
            n_rec.setdefault(r['vehicle_day'], set()).add(r['recording_id'])
        n_win = {}
        for r in rows:
            n_win[r['recording_id']] = n_win.get(r['recording_id'], 0) + 1
        raw = np.array([1.0 / (len(n_rec[r['vehicle_day']]) * n_win[r['recording_id']]) for r in rep])
        p = raw / math.fsum(raw.tolist())
        np.testing.assert_allclose(pdiff.shares(lf.dev, lf.r_idx), p, rtol=0, atol=1e-15)
        mean = (p[:, None] * X).sum(axis=0); sd = np.sqrt((p[:, None] * (X - mean) ** 2).sum(axis=0))
        mask = sd < 1e-6
        Zexp = np.clip((X - mean) / np.where(mask, 1.0, sd), -10, 10); Zexp[:, mask] = 0.0
        J = 1000.0 + 10.0 * np.arange(len(p), dtype=float)
        got, draws = {}, []
        pd = pdiff.fit(PC, X, J, p, 20261006, 'cpu', 2,
                       {'pdiff_input': lambda Zs, st: got.update(Z=Zs, init=st),
                        'pdiff_draw': lambda s, d: draws.append(d.copy()) if s <= 3 else None})
        np.testing.assert_allclose(got['Z'], Zexp.astype(np.float32), rtol=1e-6, atol=1e-6)
        self.assertEqual(got['Z'].dtype, np.float32)
        seed = 2026100655
        init = int(np.random.SeedSequence([seed, 1]).generate_state(1, np.uint64)[0] % (2 ** 63))

        class M(nn.Module):
            def __init__(self):
                super().__init__()
                self.net = nn.Sequential(nn.LayerNorm(20), nn.Linear(20, 64), nn.SiLU(), nn.Linear(64, 32), nn.SiLU(),
                                         nn.Linear(32, 1))
        with torch.random.fork_rng(devices=[]):
            torch.manual_seed(init)
            ref = {k: v.detach().numpy() for k, v in M().state_dict().items()}
        self.assertEqual(sorted(ref), sorted(got['init']))
        for k in ref:
            self.assertEqual(ref[k].tobytes(), got['init'][k].tobytes(), k)                # bytes before update 1
        self.assertEqual(len(draws), 3)
        g = np.random.Generator(np.random.PCG64(np.random.SeedSequence([seed, 2])))
        cdf = np.cumsum(p)
        for d in draws:
            u_ = g.random(8192)
            idx = np.minimum(np.searchsorted(cdf, u_ * cdf[-1], side='right'), len(cdf) - 1)
            np.testing.assert_array_equal(d, idx)
        self.assertEqual(pd['n_updates'], 3000)


# ================================================================================================ MTR inputs
class LedgerWrap:
    """The MTR ledger reader with one window's answer altered (test only)."""

    def __init__(self, LG, alter):
        outer = self
        self.alter = alter

        class Altered(LG.Ledger):
            def read_predictions(self, row):
                return outer.alter(row['window_id'], super().read_predictions(row))
        self.Ledger = Altered


class WriterShapes(unittest.TestCase):
    def test_writer_shapes_present_and_accepted(self):
        inf_ = T.info()
        metas = inf_['metas']
        self.assertTrue(any(m['N_w'] == 0 and m['slot_ids'][1] is None for m in metas.values()))       # S0-only
        self.assertTrue(any(m['L_w'] == 0 and 0 < m['n_occ'] < 31 and m['slot_ids'][-1] is None for m in metas.values()))
        self.assertTrue(all(m['L_w'] == max(m['N_w'] - 31, 0) for m in metas.values()))
        self.assertTrue(np.isnan(np.load(os.path.join(inf_['features'], 'hcv_m_o.npy'))).any())
        self.assertIn('未认证', open(os.path.join(inf_['out'], 'folds.csv'), encoding='utf-8').read())
        PL.label_free(T.bind(), 20261006)

    def test_nonfinite_rows_refused(self):
        b = T.bind()
        w = first_repl(PL.label_free(b, 20261006))

        def s0_nan(wid, pred):
            if wid == w:
                raise ValueError('nonfinite prediction')
            return pred
        with self.assertRaises(inputs.InputNonFinite):
            inputs.LabelFree(PC, PL.FV, LedgerWrap(PL.LG, s0_nan), PL.HC, b, 20261006)

    def test_f0_independent(self):
        """Columns 22-36 recomputed from the raw shard with plain loops; three wrong definitions must differ."""
        import csv
        inf_ = T.info()
        b = T.bind()
        lf = PL.label_free(b, 20261006)
        idir = inf_['ledgers'][20261006][0]
        index = {r['window_id']: r for r in json.load(open(os.path.join(idir, 'INDEX.json'), encoding='utf-8'))['windows']}
        wrong = {'first_six': 0, 'renormalized': 0, 'gap_of_six': 0, 'sample_sd': 0}
        for j, k in enumerate(lf.r_idx):
            r = index[lf.dev.window_id[int(k)]]
            z = np.load(os.path.join(os.path.dirname(idir), r['file']), allow_pickle=False)
            p, t, kept = z['probs'][0], z['traj'][0], [int(q) for q in z['kept_ids'][0]]
            best = 0
            for q in range(64):
                if float(p[q]) > float(p[best]):
                    best = q
            ordered = sorted((float(x) for x in p), reverse=True)
            ends = [[float(t[q][29][c]) for q in kept] for c in (0, 1)]
            sd = [math.sqrt(math.fsum((x - math.fsum(e) / 6.0) ** 2 for x in e) / 6.0) for e in ends]
            want = [float(p[q]) for q in kept] + [ordered[0] - ordered[1]] + [float(t[best][f][c]) for f in (9, 19, 29) for c in (0, 1)]
            got = lf.F0[j, 21:]
            self.assertEqual(got[:13].tolist(), want)
            np.testing.assert_allclose(got[13:], sd, rtol=0, atol=1e-12)
            self.assertEqual(lf.Y0[int(k)].tolist(), t[best].astype(np.float64).tolist())
            six = [float(p[q]) for q in kept]
            wrong['first_six'] += [float(x) for x in p[:6]] != got[:6].tolist()
            wrong['renormalized'] += (np.array(six) / sum(six)).tolist() != got[:6].tolist()
            s6 = sorted(six, reverse=True)
            wrong['gap_of_six'] += (s6[0] - s6[1]) != got[6]
            wrong['sample_sd'] += abs(np.std(ends[0], ddof=1) - got[13]) > 1e-12
        self.assertTrue(all(v > 0 for v in wrong.values()), wrong)
        rows = {r['window_id']: r for r in csv.DictReader(open(os.path.join(inf_['features'], 'eval_windows.csv'), encoding='utf-8'))}
        self.assertEqual(lf.F0[:, 20].tolist(), [float(rows[lf.dev.window_id[int(k)]]['ego_speed_t0_mps']) for k in lf.r_idx])
        self.assertEqual(len(lf.f0_names), 36)

    def test_top1_lowest_index_at_ties(self):
        inf_ = T.info()
        lf = PL.label_free(T.bind(), 20261006)
        idir = inf_['ledgers'][20261006][0]
        ties = 0
        for r in json.load(open(os.path.join(idir, 'INDEX.json'), encoding='utf-8'))['windows']:
            k = lf.dev.window_id.index(r['window_id'])
            if k not in lf.YALL:
                continue
            z = np.load(os.path.join(os.path.dirname(idir), r['file']), allow_pickle=False)
            for j in range(len(z['probs'])):
                at = np.flatnonzero(z['probs'][j] == z['probs'][j].max())
                ties += len(at) > 1
                self.assertTrue(np.array_equal(lf.YALL[k][j], z['traj'][j][at[0]].astype(np.float64)))
        self.assertGreater(ties, 0)

    def _ledger_copy(self, name, change):
        """A copy of the ledger index with one change, re-bound consistently."""
        inf_ = T.info()
        src = inf_['ledgers'][20261006][0]
        root = os.path.join(T._TMP, name)
        shutil.rmtree(root, ignore_errors=True)
        shutil.copytree(os.path.dirname(src), root)
        idir = os.path.join(root, 'index')
        head = json.load(open(os.path.join(idir, 'HEADER.json'), encoding='utf-8'))
        index = json.load(open(os.path.join(idir, 'INDEX.json'), encoding='utf-8'))
        change(root, head, index)
        index['header_sha256'] = SD.write_json(os.path.join(idir, 'HEADER.json'), head)
        isha = SD.write_json(os.path.join(idir, 'INDEX.json'), index)
        b = T.bind()
        return dict(b, inputs=dict(b['inputs'], ledger_dir=idir, ledger_header_sha256=index['header_sha256'], ledger_index_sha256=isha))

    def test_identity_tamper_refused(self):
        b = T.bind()
        w = first_repl(PL.label_free(b, 20261006))
        PL.label_free(self._ledger_copy('same', lambda root, head, index: None), 20261006)      # the copy itself is accepted

        def row(index):
            return next(r for r in index['windows'] if r['window_id'] == w)

        def slot(root, head, index):
            r = row(index); r['slot_ids'][3] = 'objXX'
            for a in r['actions']:
                if a['slot'] == 3:
                    a['object_id'] = 'objXX'

        def candidate(root, head, index):
            r = row(index); r['candidate_ids'][0] = 'y000'
            for a in r['actions']:
                if a['candidate'] == 0:
                    a['candidate_id'] = 'y000'

        def shard(root, head, index):
            p = os.path.join(root, row(index)['file']); data = bytearray(open(p, 'rb').read()); data[len(data) // 2] ^= 1
            open(p, 'wb').write(bytes(data))

        def scientific(root, head, index):
            head['scientific_ledger'] = True

        def seed(root, head, index):
            head['model']['seed'] = 20261007

        def certificate(root, head, index):
            head['packing'], head['batch_size'] = 'certificate', 1

        def other_list(root, head, index):
            head['input_list_sha256'] = '0' * 64

        def precision(root, head, index):
            head['model']['float32_matmul_precision'] = 'high'
        for change in (slot, candidate, shard, scientific, seed, certificate, other_list, precision):
            with self.subTest(change=change.__name__):
                bad = self._ledger_copy('bad_' + change.__name__, change)
                with self.assertRaises(inputs.InputRefused):
                    PL.label_free(bad, 20261006)


class RealReader(unittest.TestCase):
    def setUp(self):
        try:
            import h5py  # noqa: F401
        except ImportError:
            self.skipTest('h5py not installed here')

    def _reader(self, inf_, window_ids, nan_window=None, groups=None, purpose='scoring'):
        import h5py
        from cl449 import truth as TR
        h5 = os.path.join(T._TMP, 'synthetic_writer_%s.h5' % ('nan' if nan_window else 'ok'))
        SD.make_h5(inf_, h5, nan_window)
        reg = os.path.join(T._TMP, 'synthetic_registration.md')
        open(reg, 'w').write('synthetic registration for the real-reader test\n')
        rsha = SD.sha_file(reg)
        unlock = {'purpose': purpose, 'phrase': 'DEV-UNBLIND:%s:%s' % (purpose, rsha), 'registration_sha256': rsha, 'registration_path': reg}
        groups = json.load(open(os.path.join(inf_['out'], 'groups.json'), encoding='utf-8')) if groups is None else groups
        return TR.RealTruth(PL.SC, PL.CM, h5, groups, window_ids, unlock), h5py.File(h5, 'r')

    def test_real_reader_positive_nan_and_refusals(self):
        import importlib
        W = importlib.import_module('cl449.worker')
        inf_ = T.info()
        lf = PL.label_free(T.bind(), 20261006)
        ids = lf.dev.window_id
        tr, f = self._reader(inf_, ids)
        E, J0 = W.truth_pass(tr, ids, lf.Y0, PL.ES, np, fitcore)
        tr.close()
        self.assertEqual(tr.gets, lf.dev.n)
        for k, w in enumerate(ids):                        # independent read of the writer-format target
            y = np.asarray(f[inf_['metas'][w]['h5_group']]['center_gt_trajs'])[:30, :2].astype(np.float64)
            np.testing.assert_array_equal(E[k], lf.Y0[k] - y)
            self.assertAlmostEqual(J0[k], 1000.0 * sum(math.hypot(*(lf.Y0[k][q] - y[q])) for q in range(30)) / 30.0, places=8)
        f.close()
        w = first_repl(lf)
        tr, f = self._reader(inf_, ids, nan_window=w)
        with self.assertRaises(fitcore.NonFiniteStop):    # typed non-finite stop before the scorer (flag 1)
            W.truth_pass(tr, ids, lf.Y0, PL.ES, np, fitcore)
        tr.close()
        f.close()
        good = json.load(open(os.path.join(inf_['out'], 'groups.json'), encoding='utf-8'))
        twice = dict(good)
        twice[ids[0]] = twice[ids[1]]
        short = {k: v for k, v in good.items() if k != ids[0]}
        for groups in (twice, short):
            with self.assertRaises(ValueError):
                self._reader(inf_, ids, groups=groups)
        from cl131 import common as CM
        with self.assertRaises(CM.BlindRefused):           # an unlock for another purpose
            self._reader(inf_, ids, purpose='minimum_usability_gate')


class Realbind(unittest.TestCase):
    def test_unfilled_identities_refuse(self):
        from cl449 import realbind as R
        s = 20261006
        inp = dict(R.COMMON, **{k: '1' * 64 for k in R.PER_SYSTEM})
        b = {'system': s, 'run_root': R.CANONICAL_ROOT % s, 'inputs': inp, 'labels': {'kind': 'real', 'h5_sha256': R.H5_SHA256, 'groups_sha256': '2' * 64, 'unlock_sha256': '3' * 64},
             'expected_fold_counts': R.EXPECTED_FOLD_COUNTS, 'fixture': None}
        self.assertFalse(R.real_binding_ok(b, b['run_root']))                   # the table still holds None
        saved = (R.SYSTEMS, R.GROUPS_SHA256)
        try:
            R.SYSTEMS = {s: dict({k: '1' * 64 for k in R.PER_SYSTEM}, unlock_sha256='3' * 64)}
            R.GROUPS_SHA256 = '2' * 64
            self.assertTrue(R.real_binding_ok(b, b['run_root']))                # filled and equal
            for k in inp:
                self.assertFalse(R.real_binding_ok(dict(b, inputs=dict(inp, **{k: 'x'})), b['run_root']), k)
            self.assertFalse(R.real_binding_ok(b, '/home/thsxw/elsewhere'))
        finally:
            R.SYSTEMS, R.GROUPS_SHA256 = saved


# ================================================================================================ findings 1-4 (POSIX)
@unittest.skipUnless(LINUX, 'supervisor needs POSIX')
class SupervisorRules(unittest.TestCase):
    def setUp(self):
        import importlib
        self.S = importlib.import_module('cl449.supervisor')

    def _receipt(self, rr, lid, obj):
        os.makedirs(os.path.join(rr, 'public', lid), exist_ok=True)
        with open(os.path.join(rr, 'public', lid, 'RECEIPT.json'), 'w') as f:
            f.write(obj if isinstance(obj, str) else json.dumps(obj))

    def test_receipt_states(self):
        rr = tempfile.mkdtemp(prefix='cl449_rec_', dir=T._TMP)
        os.makedirs(os.path.join(rr, 'public', 'NO_RECEIPT'))
        self.assertEqual(self.S._receipts(rr, 20261006), 'none')
        self._receipt(rr, 'A', {'schema': 'cl449-blindfit-receipt-v1', 'status': 'FAILED', 'system': 20261006})
        self._receipt(rr, 'B', {'schema': 'cl449-blindfit-receipt-v1', 'status': 'SUCCESS', 'system': 20261007})
        self.assertEqual(self.S._receipts(rr, 20261006), 'none')
        self._receipt(rr, 'C', {'schema': 'cl449-blindfit-receipt-v1', 'status': 'SUCCESS', 'system': 20261006})
        self.assertEqual(self.S._receipts(rr, 20261006), 'success')
        rr2 = tempfile.mkdtemp(prefix='cl449_rec_', dir=T._TMP)
        self._receipt(rr2, 'D', '{"schema":"cl449-blindfit-receipt-v1","status":"SUCC')        # torn / indeterminate
        self.assertEqual(self.S._receipts(rr2, 20261006), 'indeterminate')

    def test_unnamed_link_and_unread_removal(self):
        d = tempfile.mkdtemp(prefix='cl449_lnk_', dir=T._TMP)
        self.S._link_unnamed(d, 'RECEIPT.json', b'{"x":1}\n', 0o444)
        self.assertEqual(os.listdir(d), ['RECEIPT.json'])                  # no temporary name ever existed
        self.assertEqual(stat.S_IMODE(os.stat(os.path.join(d, 'RECEIPT.json')).st_mode), 0o444)
        self.S._link_unnamed(d, 'SEAL.json', b'secret\n', 0)
        self.assertEqual(stat.S_IMODE(os.stat(os.path.join(d, 'SEAL.json')).st_mode), 0)
        os.chmod(d, 0)
        self.assertTrue(self.S._remove_unread(d))

    def test_slots(self):
        f = self.S._first_slot_not_before
        self.assertEqual([f(100, 90, 30, t) for t in (150, 190, 190.5, 220, 221)], [0, 0, 1, 1, 2])
        self.assertEqual(self.S._slot(100, 90, 30, 2), 250)


@unittest.skipUnless(LINUX, 'worker needs POSIX')
class WorkerEntry(unittest.TestCase):
    def _bind(self, b):
        raw = json.dumps(b).encode('utf-8')
        return raw, hashlib.sha256(raw).hexdigest()

    def test_release_gate_before_truth(self):
        import importlib
        W = importlib.import_module('cl449.worker')
        from cl449 import realbind, truth as TR
        from cl131 import common as CM
        from cl131 import scoring as SC
        calls = []
        saved = (TR.RealTruth, CM.check_split, SC.H5Truth, realbind.real_binding_ok)
        TR.RealTruth = lambda *a, **k: calls.append('RealTruth')
        CM.check_split = lambda *a, **k: calls.append('check_split')
        SC.H5Truth = lambda *a, **k: calls.append('H5Truth')
        realbind.real_binding_ok = lambda b, r: True          # isolate the release gate
        try:
            b = T.bind(); b['mode'] = 'real'; b['fixture'] = None
            b['labels'] = {'kind': 'real', 'release_path': os.path.join(T._TMP, 'no_release.json'),
                           'unlock_path': os.path.join(T._TMP, 'no_unlock.json'), 'unlock_sha256': '0' * 64,
                           'h5_path': os.path.join(T._TMP, 'NOT_A_TRUTH.h5'), 'h5_sha256': '0' * 64}
            rr = tempfile.mkdtemp(prefix='cl449_real_', dir=T._TMP)
            os.makedirs(os.path.join(rr, 'private', 'pending_s20261006'))
            raw, sha = self._bind(b)
            st = {'phase': 'pre'}
            with self.assertRaises(W.Refuse):
                W.run(st, raw, sha, rr, 'T01', 20261006, (int(time.time()), 0, 1))
            self.assertEqual((st['phase'], calls), ('pre', []))
            with self.assertRaises(W.Refuse):                  # a snapshot whose digest is not the passed one
                W.run({'phase': 'pre'}, raw + b' ', sha, rr, 'T01', 20261006, (int(time.time()), 0, 1))
        finally:
            TR.RealTruth, CM.check_split, SC.H5Truth, realbind.real_binding_ok = saved

    def test_unnamed_handoff_linked_with_permission_removed(self):
        import importlib
        import torch
        W = importlib.import_module('cl449.worker')
        b = T.bind()
        b['runtime'] = dict(T.RT_CPU, torch=torch.__version__, cuda=str(torch.version.cuda), numpy=np.__version__)
        raw, sha = self._bind(b)
        rr = tempfile.mkdtemp(prefix='cl449_hand_', dir=T._TMP)
        pending = os.path.join(rr, 'private', 'pending_s20261006')
        os.makedirs(pending)
        out = W.run({'phase': 'pre'}, raw, sha, rr, 'NEW', 20261006, (int(time.time()), 0, 1))
        self.assertEqual(os.listdir(pending), ['HANDOFF.bin'])            # nothing else was ever named here
        hp = os.path.join(pending, 'HANDOFF.bin')
        self.assertEqual(stat.S_IMODE(os.stat(hp).st_mode), 0)
        with self.assertRaises(PermissionError):
            open(hp, 'rb')
        os.chmod(hp, 0o400)
        self.assertEqual(hashlib.sha256(open(hp, 'rb').read()).hexdigest(), out['handoff'])


if __name__ == '__main__':
    unittest.main()
