"""Numerical/data-integrity tests. Synthetic data are never experimental results."""
import json
import tempfile
import unittest
from pathlib import Path
import numpy as np
import analyze_coverage as a


def synthetic_rows():
    return [dict(seed=s, scene=str(i), fold=i % 5, variant=v,
                 U=(i-5)*.01 if v == 'COVERAGE' else 0., J0=1., swapped=True)
            for i in range(10) for s in (1, 2) for v in ('BASE', 'COVERAGE')]


class AnalysisTest(unittest.TestCase):
    def test_trim_and_winsor(self):
        x = np.array([-100., -4, -3, -2, -1, 1, 2, 3, 4, 200])
        self.assertAlmostEqual(a.trimmed(x, .1), 0.)
        self.assertAlmostEqual(a.trimmed(x, .2), 0.)
        self.assertAlmostEqual(a.winsorized(x, .1), 0.)
        self.assertAlmostEqual(a.winsorized(x, .2), 0.)
        self.assertAlmostEqual(a.winsorized(x, 0), x.mean())
        self.assertEqual(a.trimmed(np.arange(9), .1), 4.)

    def test_scene_pairing(self):
        scenes, d, records, lookup = a.pair_rows(synthetic_rows(), [1, 2], 10, 5, 1e-5)
        np.testing.assert_allclose(d[:, 0], d[:, 1])
        self.assertAlmostEqual(d.mean(), -.005)
        self.assertEqual(len(records), 10)
        self.assertEqual(records[0]['delta_variance'], 0.)

    def test_incomplete_duplicates_fold_and_noop(self):
        rows = synthetic_rows()
        for bad in [rows[:-1], rows+[rows[0]], [dict(rows[0], fold=4)]+rows[1:],
                    [dict(rows[0], U=.1, swapped=False)]+rows[1:]]:
            with self.assertRaises(ValueError):
                a.pair_rows(bad, [1, 2], 10, 5, 1e-5)

    def test_zero_is_not_noop(self):
        rows = synthetic_rows()
        for r in rows:
            r.pop('swapped')
        _, _, records, lookup = a.pair_rows(rows, [1, 2], 10, 5, 1e-5)
        self.assertNotIn('BASE_no_op_rate', records[0])
        self.assertEqual(a.policy_rates(lookup, 1e-5, 2), [])

    def test_summary_not_rows(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)/'summary.json'
            path.write_text(json.dumps({'mean_paired_delta': .1}))
            with self.assertRaises(ValueError):
                a.read_rows(path)

    def test_bootstrap_constant_and_seed(self):
        b = a.bootstrap(np.ones(20), 100, 17, ['mean', 'trim_10', 'winsor_20'])
        for value in b.values():
            self.assertEqual(value['ci95'], [1., 1.])
        x = np.arange(10.)
        self.assertEqual(a.bootstrap(x, 100, 4), a.bootstrap(x, 100, 4))

    def test_coverage_loop_identity_and_order(self):
        rng = np.random.default_rng(12)
        fs, fi = rng.normal(size=(18, 16)).astype(np.float32), rng.normal(size=(4, 16)).astype(np.float32)
        X = rng.normal(size=(72, 184)).astype(np.float32)
        R = X.reshape(18, 4, 184)
        R[:, :, 120:136], R[:, :, 136:152] = fs[:, None, :], fi[None, :, :]
        c = a.coverage(X)
        for out, inc in [(0, 0), (4, 2), (17, 3)]:
            ds, rs = fs[:, :6], fs[:, 6:12]
            keep = np.arange(18) != out
            old_d, old_r = ds.min(0), rs.max(0)
            rd, rr = ds[keep].min(0), rs[keep].max(0)
            nd, nr = np.minimum(rd, fi[inc, :6]), np.maximum(rr, fi[inc, 6:12])
            expected = np.r_[rd-nd, rd-old_d, old_d-nd, nr-rr, old_r-rr, nr-old_r]
            np.testing.assert_array_equal(c[out*4+inc], expected)
        R[1, 2, 120] += 1
        with self.assertRaises(ValueError):
            a.coverage(X)

    def test_pooled_selected_rate(self):
        rows = synthetic_rows()
        rows[0].update(swapped=False)
        _, _, _, lookup = a.pair_rows(rows, [1, 2], 10, 5, 1e-5)
        rates = a.policy_rates(lookup, 1e-5, 2)
        b = next(r for r in rates if r['population']=='all' and r['variant']=='BASE' and r['seed']=='all_fixed_seeds')
        self.assertAlmostEqual(b['no_op_rate'], .05)
        self.assertEqual(b['n_swaps'], 19)

    def test_real_aggregate_regression(self):
        log = Path(__file__).parent/'server_fold_results.log'
        if not log.exists():
            log = Path('/root/autodl-tmp/coverage_multiseed_v3.log')
        result = a.aggregate_log(log, a.SEEDS, 5, 2)
        self.assertAlmostEqual(result['mean_delta'], .0068704)
        self.assertAlmostEqual(result['without_focus_mean_delta'], -.00125815)
        self.assertEqual(sum(result['leave_one_fold_out'][2][f'seed_{s}'] < 0 for s in a.SEEDS), 4)


if __name__ == '__main__':
    unittest.main()
