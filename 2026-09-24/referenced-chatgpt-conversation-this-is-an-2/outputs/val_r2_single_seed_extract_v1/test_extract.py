import importlib.util
import sys
import unittest
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
spec = importlib.util.spec_from_file_location('early_extract', HERE/'val_r2_single_seed_extract_v1.py')
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


class ExtractionStatisticsTests(unittest.TestCase):
    def test_cumulative_keeps_r1_if_r2_is_worse(self):
        r = m.describe(np.array([[.2, -.1]]), np.array([[-.4, -.3]]), 1., 1e-5)
        self.assertEqual(r['G_le2_m'], .2)
        self.assertEqual(r['additional_r2_m'], 0.)
        self.assertLess(r['exact_r2_shell_max_gain_m'], 0.)
        self.assertLess(r['r2_self_top5_gain_m'], 0.)
        self.assertEqual(r['r2_harmful_action_fraction'], 1.)

    def test_structural_exclusion_is_na_not_zero(self):
        r = m.describe(np.array([[.2]]), None, 1., 1e-5)
        self.assertFalse(r['r2_eligible'])
        self.assertEqual(r['additional_r2_m'], 0.)
        self.assertIsNone(r['r2_uniform_gain_m'])
        self.assertIsNone(r['exact_r2_shell_max_gain_m'])

    def test_real_increment_and_uniform_control(self):
        r = m.describe(np.array([[.2, .1]]), np.array([[.5, -.1]]), 1., 1e-5)
        self.assertAlmostEqual(r['additional_r2_m'], .3)
        self.assertAlmostEqual(r['r2_uniform_gain_m'], .2)
        self.assertAlmostEqual(r['r2_self_top5_excess_over_uniform_m'], .3)
        self.assertEqual(r['r2_beneficial_action_fraction'], .5)

    def rows(self):
        return [dict(scene_id=str(i), group='%03d'%i,
                     **m.describe(np.array([[.2]]), np.array([[.5, -.1]]) if i < 96 else None, 1., 1e-5))
                for i in range(100)]

    def summary(self, rows, calls=4620141):
        groups = ['%03d'%i for i in range(100)]
        draws = np.random.default_rng(17).integers(0,100,(2000,100))
        return m.summarize_rows(rows, groups, draws, m.MODEL, 'test', calls)

    def test_population_denominators_and_additional_average(self):
        s = self.summary(self.rows())
        self.assertEqual(s['all100']['r2_uniform_gain_m']['valid_scenes'], 96)
        self.assertEqual(s['all100']['r2_uniform_gain_m']['excluded_scenes'], 4)
        self.assertAlmostEqual(s['eligible96']['additional_r2_m']['mean'], .3)
        self.assertAlmostEqual(s['all100']['additional_r2_m']['mean'], .288)

    def test_reject_incomplete_seed(self):
        with self.assertRaises(ValueError):
            self.summary(self.rows()[:-1])

    def test_reject_wrong_action_count(self):
        with self.assertRaises(ValueError):
            self.summary(self.rows(), 4620140)

    def test_reject_duplicate_scene_or_parent(self):
        for key in ('scene_id', 'group'):
            rows = self.rows()
            rows[-1][key] = rows[0][key]
            with self.assertRaises(ValueError):
                self.summary(rows)


if __name__ == '__main__':
    unittest.main()
