import json
import os
import shutil
import tempfile
import unittest

import numpy as np
import torch

import fx
import harness as H
from cl131 import cache_build as CB
from cl131 import invariants as INV
from cl131 import ledger as L
from cl131 import lw_report as LW
from cl131 import speed as SP
from cl131.common import A, K, AGENT_FIELDS, A_S0, InvariantFailed
from cl131.model_adapter import LabelFreeAutoBot

_M = {}


def adapter():
    if 'a' not in _M:
        torch.manual_seed(0)
        _M['a'] = LabelFreeAutoBot(H.autobot_model(0), 'cpu', {'checkpoint_sha256': 'synthetic-random-init'})
    return _M['a']


def ledger_dir():
    if 'l' not in _M:
        d = os.path.join(fx.get()['tmp'], 'ledger')
        _M['stats'] = L.run_ledger(fx.get()['cache'], d, adapter(), 64, log=lambda *a: None)
        _M['l'] = d
    return _M['l']


class OrderToy:
    """Output depends on which slot holds which object - a permutation test must flag it."""
    identity = {'checkpoint_sha256': 'toy'}
    torch = torch
    device = torch.device('cpu')

    def forward(self, ot, om, mp, mm, ti):
        w = np.arange(ot.shape[1], dtype=np.float32)[None, :, None]
        s = (ot[..., 20, :2].sum(-1) * om[..., 20])[..., None] * w
        traj = np.zeros((ot.shape[0], 6, 60, 5), np.float32) + s.sum(1)[:, None, None, :1]
        return traj, np.full((ot.shape[0], 6), 1 / 6, np.float32)


class NoisyToy(OrderToy):
    def forward(self, ot, om, mp, mm, ti):
        t, p = OrderToy.forward(self, ot, om, mp, mm, ti)
        return t + np.random.normal(0, 1e-3, t.shape).astype(np.float32), p


class Adapter(unittest.TestCase):
    def test_label_free_forward_equals_native_forward(self):
        """Same outputs as AutoBotEgo.forward(batch)[0] (which also computes the loss from truth) - bit for bit."""
        _, rows = CB.cache_index(fx.get()['cache'])
        _, arr = CB.load_window(fx.get()['cache'], rows[fx.wid('aaaa')])
        a = adapter()
        b = 3
        ot = np.repeat(arr['s0_obj_trajs'][None], b, 0)
        om = np.repeat(arr['s0_obj_trajs_mask'][None], b, 0)
        ot[1, 3:5] = 0
        om[1, 3:5] = False
        mp = np.repeat(arr['w_map_polylines'][None], b, 0)
        mm = np.repeat(arr['w_map_polylines_mask'][None], b, 0)
        t1, p1 = a.forward(ot, om, mp, mm, np.zeros(b, np.int64))
        batch = {'input_dict': {'obj_trajs': torch.from_numpy(ot), 'obj_trajs_mask': torch.from_numpy(om),
                                'map_polylines': torch.from_numpy(mp), 'map_polylines_mask': torch.from_numpy(mm),
                                'track_index_to_predict': torch.zeros(b, dtype=torch.int64),
                                'center_gt_trajs': torch.zeros(b, 60, 4), 'center_gt_trajs_mask': torch.ones(b, 60),
                                'center_gt_final_valid_idx': torch.full((b,), 59.0)}}
        a.model.eval()
        with torch.no_grad():
            out, _ = a.model.forward(batch)
        self.assertEqual(t1.tobytes(), out['predicted_trajectory'].numpy().tobytes())
        self.assertEqual(p1.tobytes(), out['predicted_probability'].numpy().tobytes())


class Ledger(unittest.TestCase):
    def test_counts_identity_and_S0_output(self):
        d = ledger_dir()
        rows = L._ledger_rows(d)
        _, crows = CB.cache_index(fx.get()['cache'])
        self.assertEqual(set(rows), {fx.wid(s) for s in ('aaaa', 'bbbb', 'dddd')})   # no tensors for the no-H5 window
        for s in ('aaaa', 'bbbb', 'dddd'):
            meta, arr = CB.load_window(fx.get()['cache'], crows[fx.wid(s)])
            out, side = L.load_shard(d, rows[fx.wid(s)])
            self.assertEqual(side['n_actions'], 1 + meta['n_occ'] + K * meta['L_w'])
            self.assertEqual(out['traj'].shape, (side['n_actions'], 6, 60, 5))
            s0 = int(np.flatnonzero(out['a_type'] == A_S0)[0])
            t, p = adapter().forward(arr['s0_obj_trajs'][None], arr['s0_obj_trajs_mask'][None], arr['w_map_polylines'][None],
                                     arr['w_map_polylines_mask'][None], np.zeros(1, np.int64))
            self.assertLessEqual(float(np.abs(out['traj'][s0] - t[0]).max()), 1e-5)
            self.assertEqual(len(set(side['post_ids_sha256'])), side['n_actions'])   # every action is a distinct input

    def test_resume_after_interrupt_is_byte_identical(self):
        d0 = ledger_dir()
        tmp = tempfile.mkdtemp(prefix='cl131_led_')
        try:
            d = os.path.join(tmp, 'l')

            class Boom(Exception):
                pass
            calls = {'n': 0}

            def log(*_):
                calls['n'] += 1
                if calls['n'] == 1:
                    raise Boom()
            with self.assertRaises(Boom):
                L.run_ledger(fx.get()['cache'], d, adapter(), 64, log=log)
            s = L.run_ledger(fx.get()['cache'], d, adapter(), 64, log=lambda *a: None)
            self.assertEqual((s['skipped'], s['written']), (1, 2))
            r0, r1 = L._ledger_rows(d0), L._ledger_rows(d)
            for w in r0:
                self.assertEqual(r0[w]['sha256'], r1[w]['sha256'])
            s = L.run_ledger(fx.get()['cache'], d, adapter(), 64, log=lambda *a: None)
            self.assertEqual((s['skipped'], s['written']), (3, 0))
            p = os.path.join(d, r1[fx.wid('bbbb')]['file'])
            with open(p, 'r+b') as f:
                f.write(b'Y')
            s = L.run_ledger(fx.get()['cache'], d, adapter(), 64, log=lambda *a: None)
            self.assertEqual((s['repaired'], s['written']), (1, 1))
            other = LabelFreeAutoBot(adapter().model, 'cpu', {'checkpoint_sha256': 'another'})
            with self.assertRaises(InvariantFailed):
                L.run_ledger(fx.get()['cache'], d, other, 64, log=lambda *a: None)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_volume_stop(self):
        tmp = tempfile.mkdtemp(prefix='cl131_vol_')
        try:
            with self.assertRaises(InvariantFailed):
                L.run_ledger(fx.get()['cache'], os.path.join(tmp, 'l'), adapter(), 64, free_bytes=10 ** 6, log=lambda *a: None)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_cross_seed_alignment(self):
        d0 = ledger_dir()
        tmp = tempfile.mkdtemp(prefix='cl131_al_')
        try:
            d1 = os.path.join(tmp, 'l2')
            other = LabelFreeAutoBot(H.autobot_model(1), 'cpu', {'checkpoint_sha256': 'seed-b'})
            L.run_ledger(fx.get()['cache'], d1, other, 64, log=lambda *a: None)
            res = L.align([d0, d1])
            self.assertEqual(len(res['windows']), 3)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


class ModelInvariants(unittest.TestCase):
    def test_real_autobot_report_runs(self):
        windows = [fx.wid(s) for s in ('aaaa', 'bbbb', 'dddd')]
        rep = INV.run_all(adapter(), fx.get()['cache'], windows, others_per_flip=2)
        self.assertTrue(rep['summary']['T5_pass'])
        self.assertIn('perm_bitwise', rep['summary'])
        json.dumps(rep)
        _M['inv'] = rep

    def test_order_dependence_is_flagged(self):
        windows = [fx.wid('aaaa')]
        rep = INV.run_all(OrderToy(), fx.get()['cache'], windows)
        self.assertFalse(rep['summary']['perm_within_tol'])

    def test_nondeterminism_is_flagged(self):
        rep = INV.run_all(NoisyToy(), fx.get()['cache'], [fx.wid('aaaa')])
        self.assertFalse(rep['summary']['T5_pass'])


class CountsAndSpeed(unittest.TestCase):
    def test_lw_report_from_cache_and_scenes_agree(self):
        f = fx.get()
        a = LW.summarize(LW.rows_from_cache(f['cache']))
        b = LW.summarize(LW.rows_from_scenes(os.path.join(f['tmp'], 'windows.csv'), os.path.join(f['tmp'], 'manifest.json')))
        self.assertEqual(a['sum_actions_KL'], b['sum_actions_KL'])
        L_ = {r['window_id']: r['L_w'] for r in LW.rows_from_cache(f['cache'])}
        self.assertEqual(a['sum_forwards_formula_1_K_KL'], sum(1 + K + K * l for l in L_.values()))
        self.assertEqual(a['status_counts'], {'cached': 3, 'no_h5_record': 1})
        self.assertEqual(a['vehicle_days'], 2)
        n_ledger = sum(r['n_actions'] for r in L._ledger_rows(ledger_dir()).values())
        nocc_gap = [r for r in LW.rows_from_cache(f['cache']) if r['status'] != 'cached'][0]
        self.assertEqual(a['sum_forwards_engine_1_nocc_KL'], n_ledger + 1 + K + K * nocc_gap['L_w'])

    def test_counts_only_progress_resumes(self):
        f = fx.get()
        tmp = tempfile.mkdtemp(prefix='cl131_prog_')
        try:
            prog = os.path.join(tmp, 'p.jsonl')
            full = LW.rows_from_scenes(os.path.join(f['tmp'], 'windows.csv'), os.path.join(f['tmp'], 'manifest.json'), progress_path=prog)
            lines = open(prog, encoding='utf-8').read().splitlines()
            self.assertEqual(len(lines), 4)
            with open(prog, 'w', encoding='utf-8') as fh:       # as if stopped after 2 windows, with a torn third line
                fh.write('\n'.join(lines[:2]) + '\n{"window_id": "r')
            again = LW.rows_from_scenes(os.path.join(f['tmp'], 'windows.csv'), os.path.join(f['tmp'], 'manifest.json'), progress_path=prog)
            self.assertEqual([r['L_w'] for r in again], [r['L_w'] for r in full])
            self.assertEqual(len(open(prog, encoding='utf-8').read().splitlines()), 4)   # no fragment left behind
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_speed_runs_and_extrapolates(self):
        rep = SP.measure(adapter(), fx.get()['cache'], [fx.wid('bbbb'), fx.wid('dddd')], [8, 16], warmup_windows=1, label='cpu test')
        self.assertTrue(all(r['forwards_per_s'] > 0 for r in rep['results']))
        e = SP.extrapolate({'sum_forwards_engine_1_nocc_KL': 3600, 'mean_forwards_per_recording': 10.0}, 1.0)
        self.assertAlmostEqual(e['dev_hours'], 1.0)
        self.assertAlmostEqual(e['confirmation_forwards_estimate'], 2430.0)


if __name__ == '__main__':
    unittest.main()
