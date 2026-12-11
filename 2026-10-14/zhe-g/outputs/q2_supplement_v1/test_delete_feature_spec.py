"""Source-contract tests using synthetic arrays only; no Q2 features or labels read."""
import copy
import hashlib
import json
from pathlib import Path
import sys
import unittest

import numpy as np

BASE = Path('C:/Users/12254/Documents/Codex/2026-10-07/referenced-chatgpt-conversation-this-is-an-4/outputs')
SOURCE_ROOT = BASE / 'cross_backbone_validation'
sys.path.insert(0, str(SOURCE_ROOT))
from cross_backbone import features  # source import only; no models or real arrays

KEEP = np.asarray([0, *range(3, 21), *range(69, 96), *range(120, 136)], dtype=np.int64)
EXCLUDE = np.asarray(sorted(set(range(184)) - set(KEEP)), dtype=np.int64)


def synthetic(n, seed=14):
    rng = np.random.default_rng(seed)
    pool = np.zeros((n, 20, 9), np.float32)
    pool[:, :, :4] = rng.normal(size=(n, 20, 4))
    pool[:, :, 5] = 1
    pool[:, :, 8] = np.arange(20, dtype=np.float32) * np.float32(.1)
    present = rng.normal(size=(n, 7)).astype(np.float32)
    present[:, 5:] = 1
    ego = rng.normal(size=(20, 7)).astype(np.float32)
    desc = rng.normal(size=(n, 16)).astype(np.float32)
    return dict(pool=pool, present=present, ego=ego), desc


def direct_delete(inputs, descriptors, k):
    """One representation per outgoing actor; never enumerate a fictitious i."""
    n = len(inputs['pool'])
    if not n > k > 0:
        raise ValueError('Q2 deletion domain requires N > K > 0')
    af = features.history16(inputs['pool'])
    ego, present = inputs['ego'], inputs['present']
    ctx = np.r_[af[:k].mean(0), ego[-1, 3], ego[-1, 4], ego[-1, 6]]
    current = np.column_stack([present[:, :2], present[:, 3:5],
                               np.sin(present[:, 2]), np.cos(present[:, 2]),
                               present[:, 5:7]])
    f = np.asarray(descriptors, dtype=np.float32)
    result = np.column_stack([(np.arange(k) + 1) / k, np.full(k, n / 100),
                              np.full(k, (n-k) / 100), af[:k],
                              np.tile(ctx, (k, 1)), current[:k], f[:k]])
    result = result.astype(np.float32)
    if result.shape != (k, 62) or not np.isfinite(result).all():
        raise ValueError('Invalid synthetic deletion features')
    return result


def audit_retained(x, n, k):
    """Bitwise check over every incoming actor separately for each o."""
    if x.dtype != np.float32 or x.shape != (k*(n-k), 184) or not np.isfinite(x).all():
        raise ValueError('Bad 184D array')
    selected = np.ascontiguousarray(x[:, KEEP]).reshape(k, n-k, 62)
    bits = selected.view(np.uint32)
    if not np.array_equal(bits, np.broadcast_to(bits[:, :1], bits.shape)):
        raise ValueError('Retained column depends on incoming actor')
    return selected[:, 0].copy()


def rank_sample(gain, score, seed, pairs=512, eps=1e-5):
    """NumPy reproduction of original ia/ib sampling and RankNet reduction."""
    rng = np.random.default_rng(seed)
    ia = rng.integers(0, len(gain), pairs)
    ib = rng.integers(0, len(gain), pairs)
    delta = gain[ia] - gain[ib]
    keep = np.abs(delta) > eps
    values = np.logaddexp(0, -np.sign(delta) * (score[ia] - score[ib]))
    rank = float((values * keep).sum() / max(1, int(keep.sum())))
    return ia, ib, keep, rank


class DeleteFeatureTests(unittest.TestCase):
    def test_01_complete_column_partition(self):
        self.assertEqual(len(KEEP), 62)
        self.assertEqual(len(EXCLUDE), 122)
        self.assertEqual(set(KEEP) & set(EXCLUDE), set())
        self.assertEqual(sorted([*KEEP, *EXCLUDE]), list(range(184)))

    def test_02_original_action_order(self):
        o, i = features.axes(7, 3)
        np.testing.assert_array_equal(o, np.repeat(np.arange(3), 4))
        np.testing.assert_array_equal(i, np.tile(np.arange(3, 7), 3))

    def test_03_direct_and_projected_equal_bitwise(self):
        for k, extra in [(18, 1), (18, 5), (19, 1), (19, 5)]:
            with self.subTest(k=k, extra=extra):
                inputs, desc = synthetic(k+extra)
                x = features.build184(inputs, desc, k)
                projected = audit_retained(x, k+extra, k)
                np.testing.assert_array_equal(projected.view(np.uint32),
                                              direct_delete(inputs, desc, k).view(np.uint32))

    def test_04_incoming_only_changes_do_not_enter_projection(self):
        k, n = 18, 23
        inputs, desc = synthetic(n)
        original = audit_retained(features.build184(inputs, desc, k), n, k)
        changed = copy.deepcopy(inputs)
        changed['pool'][k:, :, :4] += 31
        changed['present'][k:, :5] -= 19
        desc[k:] += 23
        result = audit_retained(features.build184(changed, desc, k), n, k)
        np.testing.assert_array_equal(original.view(np.uint32), result.view(np.uint32))

    def test_05_retained_corruption_stops(self):
        inputs, desc = synthetic(21)
        x = features.build184(inputs, desc, 18)
        x[1, 5] += 1
        with self.assertRaises(ValueError):
            audit_retained(x, 21, 18)

    def test_06_signed_zero_mismatch_stops(self):
        inputs, desc = synthetic(21)
        x = features.build184(inputs, desc, 18)
        x[0, 5], x[1, 5], x[2, 5] = 0., -0., 0.
        with self.assertRaises(ValueError):
            audit_retained(x, 21, 18)

    def test_07_nan_stops(self):
        inputs, desc = synthetic(21)
        x = features.build184(inputs, desc, 18)
        x[0, 1] = np.nan
        with self.assertRaises(ValueError):
            audit_retained(x, 21, 18)

    def test_08_parameters(self):
        def count(d):
            return 2*d + d*64+64 + 64*32+32 + 32+1
        self.assertEqual(count(184), 14321)
        self.assertEqual(count(62), 6269)

    def test_09_small_k_still_draws_512_with_replacement(self):
        for k in (18, 19):
            gain = np.arange(k, dtype=np.float64) / 1000
            ia, ib, keep, value = rank_sample(gain, gain[::-1], 20261006)
            self.assertEqual(ia.shape, (512,))
            self.assertEqual(ib.shape, (512,))
            self.assertTrue(np.any(ia == ib))
            self.assertLess(len(set(zip(ia.tolist(), ib.tolist()))), 512)
            self.assertTrue(np.isfinite(value))
            np.testing.assert_array_equal(keep, ia != ib)

    def test_10_all_ties_give_zero_rank_loss(self):
        gain = np.ones(18)
        ia, ib, keep, value = rank_sample(gain, np.arange(18), 20261006)
        self.assertFalse(keep.any())
        self.assertEqual(value, 0.)

    def test_11_epsilon_strict_mask(self):
        gain = np.array([0., 1e-5, 2e-5])
        ia, ib, keep, value = rank_sample(gain, np.arange(3), 20261006)
        np.testing.assert_array_equal(keep, np.abs(gain[ia]-gain[ib]) > 1e-5)
        self.assertTrue(np.isfinite(value))


if __name__ == '__main__':
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(DeleteFeatureTests)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    output = dict(passed=result.wasSuccessful(), tests_run=result.testsRun,
                  failures=len(result.failures), errors=len(result.errors),
                  scope='Synthetic arrays only; no real Q2 features/labels, no training, no predictor inference',
                  source_sha256=hashlib.sha256((SOURCE_ROOT/'cross_backbone/features.py').read_bytes()).hexdigest(),
                  keep_0_based=KEEP.tolist(), input_dim=62, parameters=6269)
    Path(__file__).with_name('DELETE_FEATURE_TESTS.json').write_text(
        json.dumps(output, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    sys.exit(0 if result.wasSuccessful() else 1)
