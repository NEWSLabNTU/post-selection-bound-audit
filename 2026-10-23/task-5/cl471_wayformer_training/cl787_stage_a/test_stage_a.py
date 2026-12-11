"""All CL787 controls use generated history, models, and labels."""
import argparse
from collections import Counter
from dataclasses import replace
from fractions import Fraction
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

import numpy as np
import torch

from wfledger import scoring
from wfledger.adapter import load_wayformer_checkpoint, validate_prediction, verify_softmax_once
from wfledger.history import (AGENT_FIELDS, FUTURE_FIELDS, K, MAP_FIELDS, SLOTS, actions_for, build_window,
                              check_h5_identity, read_history_group, save_cache)
from wfledger.ledger import Ledger, batch_slices, write_ledger
from wfledger.packing import compare_ledgers, compare_window, coordinate_status, flip_reachable
from wfledger.preflight import (check_autobot_reference, check_speed_list, compare_permutation, l_strata,
                                summarize_counts, verify_cache_against_ledger, verify_compaction)
from wfledger.radii import GRID, ade_interval, norm_grid, radius
from wfledger.storage import file_sha, json_new, json_read

ROOT = None
LOGITS = [-1, 2, 2, 0, 1, -0.5]


def observed(name, actual, expected):
    print(f'{name}: observed={actual!r}; expected={expected!r}', flush=True)


class Toy(torch.nn.Module):
    def __init__(self):
        super().__init__()
        self.scale = torch.nn.Parameter(torch.tensor(1 / 128))
        self.seen_batches = []

    def forward(self, _):
        raise AssertionError('adapter entered loss-bearing forward')

    def _forward(self, history):
        assert set(history) == {'ego_in', 'agents_in', 'roads'}
        batch = len(history['ego_in'])
        self.seen_batches.append(batch)
        x = history['agents_in'][:, -1, :, 0].sum(dim=1) * self.scale
        result = x[:, None, None, None].expand(batch, 6, 60, 5).clone()
        result[:, :, :, 1:] = 0
        result[:, :, :, 0] += torch.arange(6, dtype=torch.float32)[None, :, None] / 256
        return {'predicted_trajectory': result,
                'predicted_probability': torch.tensor(LOGITS).expand(batch, 6)}


def fixture_inputs(label, occupied, outside, coverage='original'):
    key = dict(recording_id=label, anchor_us=123, center_id='ego')
    slot_ids = ['ego', *[f'a{i:02d}' for i in range(occupied)]]
    slots = slot_ids + [None] * (SLOTS - len(slot_ids))
    features = {
        'obj_trajs': np.zeros((SLOTS, 21, 39), np.float32),
        'obj_trajs_mask': np.zeros((SLOTS, 21), bool),
        'obj_trajs_pos': np.zeros((SLOTS, 21, 3), np.float32),
        'obj_trajs_last_pos': np.zeros((SLOTS, 3), np.float32),
        'map_polylines': np.zeros((384, 30, 29), np.float32),
        'map_polylines_mask': np.zeros((384, 30), bool),
        'track_index_to_predict': np.array(0, np.int64),
    }
    pool = {}
    for i, name in enumerate(slot_ids):
        features['obj_trajs'][i, :, 0] = i
        features['obj_trajs_mask'][i] = True
        pool[name] = {field: features[field][i].copy() for field in AGENT_FIELDS}
    for i in reversed(range(outside)):
        row = {field: np.zeros_like(features[field][0]) for field in AGENT_FIELDS}
        row['obj_trajs'][:, 0] = -i
        row['obj_trajs_mask'][0] = True
        pool[f'outside{i:02d}'] = row
    return key, key.copy(), '2026-synthetic', coverage, slots, features, pool


class CountingLabels(dict):
    def __init__(self, labels):
        super().__init__(labels)
        self.lookups = Counter()

    def __getitem__(self, key):
        self.lookups[key] += 1
        return super().__getitem__(key)


class StageA(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        torch.set_num_threads(1)
        cls.checkpoint = ROOT / 'toy_epoch150.pt'
        torch.save({'state_dict': Toy().state_dict(), 'cl89_meta': {'epoch_completed': 150}}, cls.checkpoint)
        cls.checkpoint_sha = file_sha(cls.checkpoint)
        cls.model = cls.adapter(cls.checkpoint, cls.checkpoint_sha)
        cls.large = build_window(*fixture_inputs('one', 31, 4))
        cls.small = build_window(*fixture_inputs('two', 2, 0, 'filled'))
        cls.cache = ROOT / 'cache'
        fake_h5 = ROOT / 'fabricated.h5'
        with fake_h5.open('xb') as handle:
            handle.write(b'Synthetic contents for the byte-identity control.\n')
        cls.h5 = fake_h5
        cls.cache_sha = save_cache(cls.cache, [cls.large, cls.small], {
            'h5_sha256': file_sha(fake_h5), 'window_manifest_sha256': '3' * 64,
            'projection_sha256': '4' * 64, 'source_sha256': '2' * 64,
        })
        cls.formal = ROOT / 'formal_ledger'
        cls.certificate = ROOT / 'certificate_ledger'
        cls.fsha = write_ledger(cls.cache, cls.formal, cls.model, 'formal', expected_cache_sha256=cls.cache_sha)
        cls.formal_batches = cls.model.model.seen_batches[:]
        cls.csha = write_ledger(cls.cache, cls.certificate, cls.model, 'certificate', expected_cache_sha256=cls.cache_sha)
        cls.certificate_batches = cls.model.model.seen_batches[len(cls.formal_batches):]
        cls.packing = ROOT / 'packing'
        cls.comparison = compare_ledgers(cls.formal, cls.fsha, cls.certificate, cls.csha, cls.packing)
        cls.comparison_sha = file_sha(cls.packing / 'RECEIPT.json')

    @staticmethod
    def adapter(checkpoint, sha):
        return load_wayformer_checkpoint(Toy, checkpoint, sha, config_sha256='1' * 64,
                                         source_sha256='2' * 64, device='cpu')

    def batch(self):
        return {k: np.asarray(value)[None] for k, value in {**self.large.s0, **self.large.maps}.items()}

    def test_01_model_binding_and_single_softmax(self):
        t, p, top = self.model.forward(self.batch())
        logits = torch.tensor([LOGITS])
        verify_softmax_once(logits, p)
        observed('A1 output shape, first tied maximum', (t.shape, top.tolist()), ((1, 6, 60, 5), [1]))
        self.assertEqual(t.shape, (1, 6, 60, 5))
        self.assertEqual(top.tolist(), [1])
        observed('A1 probability', p.tolist(), torch.softmax(logits, dim=-1).tolist())
        with self.assertRaisesRegex(ValueError, 'single native softmax'):
            verify_softmax_once(logits, logits.numpy())
        with self.assertRaisesRegex(ValueError, 'single native softmax'):
            verify_softmax_once(logits, torch.softmax(torch.from_numpy(p), dim=-1).numpy())
        with self.assertRaisesRegex(ValueError, 'checkpoint SHA differs'):
            self.adapter(self.checkpoint, '0' * 64)
        bad = ROOT / 'incomplete_state.pt'
        torch.save({'state_dict': {}, 'cl89_meta': {'epoch_completed': 150}}, bad)
        with self.assertRaisesRegex(RuntimeError, 'Missing key'):
            self.adapter(bad, file_sha(bad))
        early = ROOT / 'toy_epoch149.pt'
        torch.save({'state_dict': Toy().state_dict(), 'cl89_meta': {'epoch_completed': 149}}, early)
        with self.assertRaisesRegex(ValueError, 'fixed final epoch'):
            self.adapter(early, file_sha(early))

    def test_02_all_five_future_fields_zeroed_and_bitwise_independent(self):
        original = self.batch()
        values = [dict(original, **{k: np.array([x]) for k in FUTURE_FIELDS}) for x in (12, -33)]
        predictions = [self.model.forward(v) for v in values]
        for one, two in zip(*predictions):
            self.assertEqual(one.tobytes(), two.tobytes())
        masks = [self.model.history_batch(value) for value in values]
        observed('A2 nonzero future fields per batch',
                 [[torch.count_nonzero(m[k]).item() for k in FUTURE_FIELDS] for m in masks], [[0] * 5] * 2)
        for m in masks:
            self.check_zero_boundary(m)
        mutant = dict(masks[0], obj_trajs_future_mask=torch.ones_like(masks[0]['obj_trajs_future_mask']))
        with self.assertRaisesRegex(AssertionError, 'nonzero'):
            self.check_zero_boundary(mutant)

    def check_zero_boundary(self, batch):
        for key in FUTURE_FIELDS:
            self.assertEqual(torch.count_nonzero(batch[key]).item(), 0, f'nonzero future field {key}')

    def test_03_slot_count_action_rebuild_and_order(self):
        counts = Counter(x.kind for x in self.large.actions)
        observed('A3 actions by type', dict(counts), dict(S0=1, D=31, R=124))
        self.assertEqual(counts, Counter(S0=1, D=31, R=124))
        self.assertEqual(self.large.candidate_ids, ('outside00', 'outside01', 'outside02', 'outside03'))
        swaps = [(a.slot, a.candidate) for a in self.large.actions if a.kind == 'R']
        self.assertEqual(swaps, [(o, i) for o in range(1, 32) for i in range(4)])
        self.assertEqual(sum(verify_cache_against_ledger(self.cache, self.formal, self.fsha).values()), 159)
        with self.assertRaisesRegex(ValueError, 'requires 32 slots'):
            actions_for(self.large.slot_ids[:15], self.large.candidate_ids)
        with self.assertRaisesRegex(ValueError, 'action identities'):
            self.altered_ledger('bad_count', 'replace_count')

    def altered_ledger(self, name, change):
        destination = ROOT / name
        destination.mkdir()
        header = json_read(self.formal / 'HEADER.json')
        index = json_read(self.formal / 'INDEX.json')
        if change == 'pack':
            header['batch_size'] = 127
        elif change == 'replace_count':
            row = index['windows'][0]
            row['actions'] = row['actions'][:32 + 14 * 4]
        json_new(destination / 'HEADER.json', header)
        index['header_sha256'] = file_sha(destination / 'HEADER.json')
        json_new(destination / 'INDEX.json', index)
        return Ledger(destination, file_sha(destination / 'INDEX.json'))

    def test_04_each_packing_executes_exact_groups(self):
        formal = Ledger(self.formal, self.fsha)
        cert = Ledger(self.certificate, self.csha)
        observed('A4 actual formal forward sizes', self.formal_batches, [128, 28, 3])
        observed('A4 actual certificate total and distinct sizes',
                 (len(self.certificate_batches), set(self.certificate_batches)), (159, {1}))
        self.assertEqual(self.formal_batches, [128, 28, 3])
        self.assertEqual(self.certificate_batches, [1] * 159)
        groups = ([r['batches'] for r in formal.windows], [r['batches'] for r in cert.windows])
        self.assertEqual(groups[0], [[[0, 128], [128, 156]], [[0, 3]]])
        self.assertEqual([len(row) for row in groups[1]], [156, 3])
        self.assertEqual(formal.header['model'], cert.header['model'])
        self.assertEqual(formal.header['cache_sha256'], cert.header['cache_sha256'])
        self.assertEqual(batch_slices(128, 'formal'), [(0, 128)])
        with self.assertRaisesRegex(ValueError, 'packing'):
            self.altered_ledger('bad_pack', 'pack')

    def test_05_full_fields_and_no_xy30(self):
        for path, sha in ((self.formal, self.fsha), (self.certificate, self.csha)):
            obj = Ledger(path, sha)
            one = obj.windows[0]
            t, p, top = obj.read_predictions(one)
            observed('A5 ' + obj.header['packing'] + ' complete ledger shapes',
                     (t.shape, p.shape, top.shape), ((156, 6, 60, 5), (156, 6), (156,)))
            self.assertEqual(len(one['input_sha256']), len(one['actions']))
            self.assertEqual(set(one['actions'][32]), {'kind', 'slot', 'candidate', 'object_id', 'candidate_id'})
            with self.assertRaisesRegex(ValueError, 'full float32'):
                validate_prediction(t[:, :, :30, :2], p, top, len(top))
            changed = top.copy()
            changed[0] += 1
            with self.assertRaisesRegex(ValueError, 'first maximum'):
                validate_prediction(t, p, changed, len(top))

    def test_06_packing_differences_flips_and_coordinate_lines(self):
        self.assertEqual(self.comparison['status'], 'ready')
        self.assertEqual(self.comparison['actions'], 159)
        self.assertEqual(self.comparison['top1_flips'], 0)
        t = np.zeros((1, 6, 60, 5), np.float32)
        t[0, 1, :, 0] = 1
        c = t.copy()
        c[0, 5, 0, 1] = 0.0003
        p = np.array([[0.505, 0.495, 0, 0, 0, 0]], np.float32)
        q = p[:, [1, 0, 2, 3, 4, 5]]
        row, = list(compare_window((t, p, np.array([0])), (c, q, np.array([1]))))
        observed('A6 one accessible flip, e, e6, max xy in mm',
                 (row['top1_flip'], row['e_mm'], row['e6_mm'], row['max_xy_mm']), (True, 1000, .01, .3))
        self.assertTrue(row['flip_reachable'] and row['top1_flip'])
        self.assertAlmostEqual(row['e_mm'], 1000)
        self.assertAlmostEqual(row['e6_mm'], .01, places=7)
        self.assertAlmostEqual(row['max_xy_mm'], .3, places=6)
        self.assertEqual([coordinate_status(x) for x in (.1, .10001, 1, 1.00001)],
                         ['ready', 'investigate', 'investigate', 'hold'])
        self.assertTrue(flip_reachable(.2, .1))
        self.assertFalse(flip_reachable(.20001, .1))
        bad = p.copy()
        bad[0, 2] = .01
        with self.assertRaisesRegex(ValueError, 'invalid six-mode'):
            validate_prediction(t, bad, np.array([0], dtype=np.int16), 1)

    def evaluate(self, label, certificate=None, injected_radius=False, packing_hash=None):
        destination = ROOT / label
        windows = [self.large, self.small]
        labels = CountingLabels({w.identity: (np.zeros((60, 2), np.float32), np.ones(60, bool)) for w in windows})
        access = scoring.SyntheticLabels('synthetic-' + label, labels)
        seen = []
        real_score = scoring.score_ledger
        real_radius = scoring.write_radii

        def score(ledger, output, provider):
            if ledger.header['packing'] == 'certificate':
                self.assertTrue((destination / 'formal/RECEIPT.json').is_file())
                self.assertTrue((destination / 'FORMAL_RADII_RECEIPT.json').is_file())
            seen.append(ledger.header['packing'])
            return real_score(ledger, output, provider)

        def radii(ledger, scores, path, provider):
            self.assertTrue((scores / 'RECEIPT.json').is_file())
            if ledger.header['packing'] == 'formal':
                self.assertFalse((destination / 'certificate').exists())
                if injected_radius:
                    raise ValueError('synthetic radius failure')
            seen.append(ledger.header['packing'] + '_radii')
            return real_radius(ledger, scores, path, provider)

        arguments = dict(packing_receipt=self.packing / 'RECEIPT.json',
                         packing_receipt_sha256=packing_hash or self.comparison_sha,
                         access=access, destination=destination)
        with patch.object(scoring, 'score_ledger', side_effect=score), patch.object(scoring, 'write_radii', side_effect=radii):
            if packing_hash is not None:
                with self.assertRaisesRegex(ValueError, 'JSON digest differs'):
                    scoring.run_dual_scoring(self.formal, self.fsha, self.certificate, self.csha, **arguments)
                self.assertFalse(access.opened)
                self.assertFalse(labels.lookups)
                return
            result = scoring.run_dual_scoring(self.formal, self.fsha, certificate or self.certificate, self.csha, **arguments)
        self.assertEqual(labels.lookups, Counter({w.identity: 1 for w in windows}))
        return result, seen, destination

    def test_07_one_label_access_and_independent_failure_receipts(self):
        result, seen, out = self.evaluate('scores_pass')
        observed('A7 stages', seen, ['formal', 'formal_radii', 'certificate', 'certificate_radii'])
        self.assertEqual(seen, ['formal', 'formal_radii', 'certificate', 'certificate_radii'])
        self.assertTrue(all(item['status'] == 'passed' for item in result.values()))
        failed, order, bad = self.evaluate('scores_cert_failure', certificate=ROOT / 'absent_certificate')
        self.assertEqual(order, ['formal', 'formal_radii'])
        self.assertEqual(failed['certificate']['status'], 'failed')
        self.assertTrue((bad / 'CERTIFICATE_FAILURE.json').is_file())
        radius_failed, order, _ = self.evaluate('scores_radius_failure', injected_radius=True)
        self.assertEqual(order, ['formal', 'certificate', 'certificate_radii'])
        self.assertEqual(radius_failed['formal_radii']['rigorous_enclosures'], 'undetermined')
        self.assertEqual(radius_failed['certificate']['status'], 'passed')
        for result in (failed, radius_failed):
            self.assertEqual(result['formal']['actions_sha256'], file_sha(out / 'formal/ACTIONS.jsonl'))
        self.evaluate('scores_unsettled', packing_hash='0' * 64)

    def test_08_radii_enclose_stored_loss_and_rounding(self):
        lo, hi = norm_grid(Fraction(3), Fraction(4))
        self.assertEqual((lo, hi), (5 * GRID, 5 * GRID))
        trajectory = np.tile([1., 1.], (30, 1))
        lower, upper = ade_interval(trajectory, [(Fraction(0), Fraction(0))] * 30)
        self.assertLessEqual(lower * lower, Fraction(2_000_000))
        self.assertGreaterEqual(upper * upper, Fraction(2_000_000))
        value = 1000.0 * 2 ** 0.5
        r = radius(value, (lower, upper))
        self.assertLessEqual(Fraction(value) - Fraction(r), lower)
        self.assertGreaterEqual(Fraction(value) + Fraction(r), upper)
        shrunk = np.nextafter(r, 0)
        self.assertTrue(Fraction(value) - Fraction(shrunk) > lower
                        or Fraction(value) + Fraction(shrunk) < upper)
        observed('A8 radius in mm; next-lower float fails', r, 'outward enclosure of sqrt(2) * 1000')

    def test_09_positive_tie_and_nonpositive_abstention(self):
        actions = Ledger(self.formal, self.fsha).windows[0]['actions']
        gains = np.full(len(actions), -1., np.float64)
        gains[32:34] = 2.
        positive = scoring.window_best(actions, gains)
        self.assertEqual(positive['action'], actions[32])
        observed('A9 first among positive ties', positive, actions[32])
        gains[33] = np.nextafter(2., np.inf)
        self.assertEqual(scoring.window_best(actions, gains)['action'], actions[33])
        gains[32:] = 0.
        self.assertEqual(scoring.window_best(actions, gains), dict(choice='abstain', action=None, gain_mm=0.0))

    def test_10_prelabel_acceptance(self):
        self.assertEqual(check_h5_identity(self.h5, file_sha(self.h5)), file_sha(self.h5))
        with self.assertRaisesRegex(ValueError, 'H5 identity differs'):
            check_h5_identity(self.h5, '0' * 64)
        x = fixture_inputs('anchor', 31, 4)
        self.assertEqual(set(read_history_group(x[5])), set(AGENT_FIELDS + MAP_FIELDS))
        with self.assertRaisesRegex(ValueError, 'anchors differ'):
            build_window(x[0], dict(x[1], anchor_us=999), *x[2:])
        self.assertEqual(verify_compaction(self.large), 156)
        self.assertTrue(compare_permutation(self.model, self.large, list(range(31, 0, -1)))['passed'])
        with self.assertRaisesRegex(ValueError, 'permutation'):
            compare_permutation(self.model, self.large, [31] + list(range(31, 1, -1)))
        observed_count = summarize_counts([self.large, self.small])
        observed('A10 synthetic group action counts', observed_count['groups']['all']['replacements'], 124)
        self.assertEqual(observed_count['groups']['all']['replacements'], 124)
        self.assertEqual(observed_count['daily']['2026-synthetic'], dict(windows=2, zero_L=1))
        self.assertEqual(l_strata([0, 1, 2, 3, 4]), dict(zero=1, positive=4, cuts=[2.0, 3.0], positive_counts=[2, 1, 1]))
        self.assertIsNone(l_strata([0])['cuts'])
        values = [26] * 837 + [52] * 818 + [53] * 800
        self.assertEqual(check_autobot_reference(values)['positive_counts'], [837, 818, 800])
        values[0] = 27
        with self.assertRaisesRegex(ValueError, 'reproduction failed'):
            check_autobot_reference(values)
        shortlist = ROOT / 'synthetic_speed_list.txt'
        with shortlist.open('xb') as handle:
            handle.write((self.large.identity + '\n').encode())
        speed = check_speed_list(shortlist, file_sha(shortlist), [self.large.identity, self.small.identity])
        observed('A10 exact ordered speed list count', speed['count'], 1)
        self.assertEqual(speed['count'], 1)
        with self.assertRaisesRegex(ValueError, 'speed list digest differs'):
            check_speed_list(shortlist, '0' * 64, [self.large.identity])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--scratch', required=True, type=Path)
    args = parser.parse_args()
    ROOT = args.scratch
    ROOT.mkdir()
    print(f'Stage A environment: Python {sys.version.split()[0]}, NumPy {np.__version__}, Torch {torch.__version__}, CPU',
          flush=True)
    unittest.main(argv=[sys.argv[0]], verbosity=2)
