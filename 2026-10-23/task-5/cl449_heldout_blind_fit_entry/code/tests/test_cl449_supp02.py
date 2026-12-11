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


class Lwrap:
    """Ledger reader wrapper that alters what one window's shard returns (test only)."""

    def __init__(self, L, alter):
        self.L, self.alter = L, alter

    def _ledger_rows(self, d):
        return self.L._ledger_rows(d)

    def load_shard(self, d, row):
        arrays, side = self.L.load_shard(d, row)
        return self.alter(row['window_id'], dict(arrays), dict(side))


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
        X = np.array([[x_o[int(r['widx']) * 14, q] for q in pos] + [int(r['N_w']) / 100.0, int(r['L_w']) / 100.0]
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


# ================================================================================================ findings 5, 6
class WriterShapes(unittest.TestCase):
    def test_writer_shapes_present_and_accepted(self):
        inf_ = T.info()
        metas = inf_['metas']
        self.assertTrue(any(m['N_w'] == 0 and m['slot_ids'][1] is None for m in metas.values()))       # S0-only
        self.assertTrue(any(m['L_w'] == 0 and 0 < m['n_occ'] < 14 and m['slot_ids'][-1] is None for m in metas.values()))
        self.assertTrue(all(m['L_w'] == max(m['N_w'] - 14, 0) for m in metas.values()))
        hcv = np.load(os.path.join(inf_['features'], 'hcv_m_o.npy'))
        self.assertTrue(np.isnan(hcv).any())
        folds = open(os.path.join(inf_['out'], 'folds.csv'), encoding='utf-8').read()
        self.assertIn('未认证', folds)
        lf = PL.label_free(T.bind(), 20261006)        # accepted, including the non-finite unused deletion row
        w = first_repl(lf)
        arrays, side = PL.L.load_shard(inf_['ledgers'][20261006][0],
                                       PL.L._ledger_rows(inf_['ledgers'][20261006][0])[w])
        self.assertEqual(int(arrays['a_type'][1]), 1)
        self.assertFalse(np.isfinite(arrays['traj'][1]).all())

    def test_nonfinite_rows_used_refused_unused_accepted(self):
        b = T.bind()
        lf = PL.label_free(b, 20261006)
        w = first_repl(lf)

        def swap_nan(wid, arrays, side):
            if wid == w:
                tr = arrays['traj'].copy(); k = int(np.flatnonzero(arrays['a_type'] == 2)[0]); tr[k, 0, 5, 1] = np.nan
                arrays['traj'] = tr
            return arrays, side

        def s0_nan(wid, arrays, side):
            if wid == w:
                pr = arrays['probs'].copy(); pr[0, 3] = np.inf; arrays['probs'] = pr
            return arrays, side
        for alter in (swap_nan, s0_nan):
            with self.assertRaises(inputs.InputNonFinite):
                inputs.LabelFree(PC, PL.FV, Lwrap(PL.L, alter), PL.CB, PL.CM, b, 20261006)

    def test_cache_payload_and_identity_tamper_refused(self):
        inf_ = T.info()
        b = T.bind()
        w = first_repl(PL.label_free(b, 20261006))
        meta = inf_['metas'][w]
        # (1) NPZ bytes changed, indexes untouched
        cd2 = os.path.join(T._TMP, 'cache_npz'); shutil.rmtree(cd2, ignore_errors=True); shutil.copytree(inf_['cache'], cd2)
        key = hashlib.sha256(w.encode()).hexdigest()[:24]
        pz = os.path.join(cd2, 'w', key + '.npz'); data = bytearray(open(pz, 'rb').read()); data[-3] ^= 1
        open(pz, 'wb').write(bytes(data))
        b1 = dict(b, inputs=dict(b['inputs'], cache_dir=cd2))
        with self.assertRaises(inputs.InputRefused):
            inputs.LabelFree(PC, PL.FV, PL.L, PL.CB, PL.CM, b1, 20261006)
        # (2) metadata with a different physical slot id, consistently re-indexed and re-bound
        cd3 = os.path.join(T._TMP, 'cache_meta'); shutil.rmtree(cd3, ignore_errors=True); shutil.copytree(inf_['cache'], cd3)
        m2 = dict(meta); m2['slot_ids'] = list(meta['slot_ids']); m2['slot_ids'][3] = 'objXX'
        mb = (SD.canon(m2) + '\n').encode('utf-8'); open(os.path.join(cd3, 'w', key + '.json'), 'wb').write(mb)
        lines = open(os.path.join(cd3, 'WINDOWS.jsonl'), encoding='utf-8').read().splitlines()
        out = []
        for ln in lines:
            r = json.loads(ln)
            if r['window_id'] == w:
                r['meta_sha256'] = hashlib.sha256(mb).hexdigest()
            out.append(SD.canon(r))
        open(os.path.join(cd3, 'WINDOWS.jsonl'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
        b2 = dict(b, inputs=dict(b['inputs'], cache_dir=cd3, cache_windows_sha256=SD.sha_file(os.path.join(cd3, 'WINDOWS.jsonl'))))
        with self.assertRaises(inputs.InputRefused):
            inputs.LabelFree(PC, PL.FV, PL.L, PL.CB, PL.CM, b2, 20261006)
        # (3) sidecar with a different, still sorted, same-length candidate list
        def cand(wid, arrays, side):
            if wid == w:
                side['cand_ids'] = sorted('z%03d' % q for q in range(len(side['cand_ids'])))
            return arrays, side
        with self.assertRaises(inputs.InputRefused):
            inputs.LabelFree(PC, PL.FV, Lwrap(PL.L, cand), PL.CB, PL.CM, b, 20261006)


class RealReader(unittest.TestCase):
    def setUp(self):
        try:
            import h5py  # noqa: F401
        except ImportError:
            self.skipTest('h5py not installed here')

    def _reader(self, inf_, nan_window=None):
        import h5py
        from cl449 import truth as TR
        h5 = os.path.join(T._TMP, 'synthetic_writer_%s.h5' % ('nan' if nan_window else 'ok'))
        SD.make_h5(inf_, h5, nan_window)
        reg = os.path.join(T._TMP, 'synthetic_registration.md')
        open(reg, 'w').write('synthetic registration for the CL449 real-reader test\n')
        rsha = SD.sha_file(reg)
        unlock = {'purpose': 'scoring', 'phrase': 'DEV-UNBLIND:scoring:%s' % rsha, 'registration_sha256': rsha,
                  'registration_path': reg}
        return TR.RealTruth(PL.SC, h5, inf_['cache'], unlock), h5py.File(h5, 'r')

    def test_real_reader_positive_and_nan(self):
        import importlib
        W = importlib.import_module('cl449.worker')
        inf_ = T.info()
        lf = PL.label_free(T.bind(), 20261006)
        tr, f = self._reader(inf_)
        E, J0 = W.truth_pass(tr, lf.dev.window_id, lf.Y0, lf.TS0, lf.PS0, PL.ES, np, fitcore)
        tr.close()
        self.assertEqual(tr.gets, lf.dev.n)
        for k, w in enumerate(lf.dev.window_id):          # independent read of the writer-format target
            y = np.asarray(f[inf_['metas'][w]['h5_group']]['center_gt_trajs'])[:30, :2].astype(np.float64)
            np.testing.assert_array_equal(E[k], lf.Y0[k] - y)
        self.assertTrue(np.isfinite(J0).all())
        f.close()
        w = first_repl(lf)
        tr, f = self._reader(inf_, nan_window=w)
        with self.assertRaises(fitcore.NonFiniteStop):    # typed non-finite stop before the scorer (flag 1)
            W.truth_pass(tr, lf.dev.window_id, lf.Y0, lf.TS0, lf.PS0, PL.ES, np, fitcore)
        tr.close(); f.close()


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
