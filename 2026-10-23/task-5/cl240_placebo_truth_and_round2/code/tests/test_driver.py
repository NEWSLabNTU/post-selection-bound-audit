"""CL240 driver summary / PT-4 / output paths on synthetic windows (no truth, no ledger).
Env CL240_SCORER (cl100 ego_scorer dir) and CL240_STAT_INFERENCE (stat_inference.py f102a34b)."""
import os
import sys
import tempfile
import unittest

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
import cl240_core as C  # noqa: E402
import cl240_run as R  # noqa: E402
from test_cl240 import load_es, synth_window  # noqa: E402


class TD(unittest.TestCase):
    def test_summarize_end_to_end(self):
        ES = load_es()
        SI = R.load_module(os.environ['CL240_STAT_INFERENCE'], 'si_test', 'f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df')
        cities = list(SI.EXPECTED_CITIES)
        rng = np.random.default_rng(42)
        n = 60
        wids = ['w%03d' % k for k in range(n)]
        days = ['day%02d' % (k % 15) for k in range(n)]
        meta = {w: (days[k], 'rec%02d' % (k % 30)) for k, w in enumerate(wids)}
        city = {'day%02d' % d: cities[d % 5] for d in range(15)}
        A = R.Agg(ES, SI, city, meta)
        Lw = [0 if k % 7 == 0 else int(rng.integers(2, 9)) for k in range(n)]
        tiers = [k % 3 for k in range(n)]
        repl = [k for k in range(n) if Lw[k] >= 1]
        wins = [synth_window(np.random.default_rng(1000 + k), L=max(Lw[k], 1)) for k in range(n)]
        seeds = [{'system': 20261006, 'no': 1}, {'system': 20261007, 'no': 2}, {'system': 20261008, 'no': 3}]
        per_seed, E_all, Dsw_all = {}, {}, {}
        for s in seeds:
            Ys, Es, J0 = [], np.empty((n, 30, 2)), np.empty(n)
            for k in range(n):
                kind, o, i, traj, probs, y = wins[k]
                traj = traj + np.float32(0.05 * s['no'])           # seed-specific predictions, shared truth
                if Lw[k] == 0:
                    keep = kind != C.A_REP
                    kind, o, i, traj, probs = kind[keep], o[keep], i[keep], traj[keep], probs[keep]
                Y, _ = C.top1_xy(traj, probs)
                Ys.append((kind, o, i, Y))
                Es[k] = Y[0] - y
                J0[k] = C.ade_mm(Y[0], y)
            pools = C.donor_pools(tiers, days, J0, wids)
            rows, Dsw = [], []
            pooled = {'D': [], 'g': [], 'cos': [], 'mabs': []}
            for k in range(n):
                kind, o, i, Y = Ys[k]
                out, D, per, _ = C.analyze_window(kind, o, i, Y, 0, Y[0] - Es[k], Lw[k], s['no'], k,
                                                  lambda idx, E=Es: E[idx], J0, pools[k])
                out.update(window_id=wids[k], tier=tiers[k], pool_size=len(pools[k]))
                rows.append(out)
                Dsw.append(D[kind == C.A_REP])
                for key in pooled:
                    if per:
                        pooled[key].append(per[key])
            per_seed[s['system']] = {'rows': rows, 'pooled': {k: np.concatenate(v) for k, v in pooled.items()}}
            E_all[s['system']], Dsw_all[s['system']] = Es, Dsw
        checks = {}
        cfg = {'spec_sha256': 'x', 'cl168_ratios': {}}
        S = R.summarize(A, wids, per_seed, seeds, repl, E_all, Dsw_all, checks, cfg)
        T = S['three_seed']
        self.assertAlmostEqual(T['H']['value'], sum(S['per_seed'][s['system']]['H']['value'] for s in seeds) / 3)
        for s in seeds:
            P = S['per_seed'][s['system']]
            self.assertAlmostEqual(P['rho_H_donor'], P['Hp_donor']['value'] / P['H']['value'])
            self.assertAlmostEqual(P['diff_H_donor']['value'], P['H']['value'] - P['Hp_donor']['value'], places=9)
            self.assertAlmostEqual(P['pt3']['m=all']['true']['value'], P['H']['value'], places=12)
        pr = S['pt4']['pairs']['20261006_20261007']
        self.assertEqual(sum(t['n_windows'] for t in pr['tertiles']), len(repl))
        with tempfile.TemporaryDirectory() as d:
            out = os.path.join(d, 'out')
            os.makedirs(out)
            R.write_outputs(out, wids, per_seed, seeds, S, checks, cfg, 'now')
            self.assertEqual(sorted(os.listdir(out)), ['PER_WINDOW_PT4_cos.csv', 'PER_WINDOW_s20261006.csv', 'PER_WINDOW_s20261007.csv',
                                                       'PER_WINDOW_s20261008.csv', 'RUN_CHECKS.json', 'SUMMARY.json'])


if __name__ == '__main__':
    unittest.main()
