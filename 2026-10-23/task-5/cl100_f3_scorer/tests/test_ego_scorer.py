"""Exactly the eight scorer checks (9..16) in CL v1.01; no real data."""
import copy
import hashlib
import json
from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import ego_scorer as ES

ES.load_eligibility(Path(__file__).resolve().parents[3] / 'task-2/task_A_staging/code/eligibility_v1_0_1.py')


def fixture(spec):
    """Explicit synthetic (vehicle_id,date,recording_id,model offset metres)."""
    rows, records, authority, outputs = [], {}, {}, {}
    for i, (vehicle, date, rec, offset) in enumerate(spec):
        anchor = 2_000_000 + i * 2_000_000
        timestamps81 = [anchor + (j - 20) * 100_000 for j in range(81)]
        digest = hashlib.sha256(json.dumps(timestamps81, separators=(',', ':')).encode()).hexdigest()
        row = {'recording_id': rec, 'actual_anchor_timestamp_us': anchor,
               'model_timestamps_sha256': digest, 'vehicle_id': vehicle, 'date': date}
        ident = ES.identity(row)
        rows.append(row)
        authority[ident] = {'timestamps_us': timestamps81[:51],
                            'scenario': {'metadata': {'sdc_id': 'ego'},
                                         'tracks': {'ego': {'type': 'VEHICLE',
                                                            'state': {'valid': np.ones(51, dtype=int)}}}}}
        records[ident] = {'history_xy': np.zeros((21, 2)), 'history_valid': np.ones(21, dtype=int),
                          'center_gt_trajs': np.zeros((60, 2)), 'center_gt_trajs_mask': np.ones(60, dtype=int)}
        modes = np.zeros((6, 60, 2))
        modes[:, :, 1] = np.arange(6)[:, None] + offset
        outputs[ident] = {'trajectories': modes, 'probabilities': np.full(6, 1/6)}
    return rows, records, authority, outputs


class ScorerTests(unittest.TestCase):
    def test_09_two_window_metrics_mm(self):
        # w1: ADE=(29*1+2)/30*1000=1033.333333, min=500,FDE=2000; w2=(29*3+4)/30*1000=3033.333333,min=1500,FDE=4000.
        rows, records, authority, outputs = fixture([('v', 'd', 'r1', 1), ('v', 'd', 'r2', 3)])
        for row, top, best, end in zip(rows, [1, 3], [0.5, 1.5], [2, 4]):
            out = outputs[ES.identity(row)]
            out['trajectories'][:, :, 1] = 9
            out['trajectories'][0, :30, 1] = top
            out['trajectories'][0, 29, 1] = end
            out['trajectories'][1, :30, 1] = best
            out['probabilities'] = np.array([1, 0, 0, 0, 0, 0])
            out['trajectories'][:, 30:, :] = np.nan  # Frames31..60 are outside F3.
            records[ES.identity(row)]['center_gt_trajs'][30:] = np.nan
        report = ES.score(rows, records, authority, outputs)
        a, b = report['windows']
        self.assertAlmostEqual(a['model_top1_ade'], 1033.3333333333333)
        self.assertEqual(a['model_min_ade6'], 500)
        self.assertEqual(a['model_fde'], 2000)
        self.assertAlmostEqual(b['model_top1_ade'], 3033.3333333333333)
        self.assertEqual(b['model_min_ade6'], 1500)
        self.assertEqual(b['model_fde'], 4000)
        self.assertEqual(report['units'], 'mm')
        # Equal recordings: mean ADE=(1033.333333+3033.333333)/2=2033.333333, min=1000,FDE=3000.
        self.assertAlmostEqual(report['aggregate']['model_top1_ade_all_scored']['total'], 2033.3333333333333)
        self.assertEqual(report['aggregate']['model_min_ade6_all_scored']['total'], 1000)
        self.assertEqual(report['aggregate']['model_fde_all_scored']['total'], 3000)

    def test_10_recording_then_day_aggregation(self):
        # d1: mean(mean(1,3),10)=6; d2: mean(0,0,0)=0; day-equal=(6+0)/2=3, pooled=14/6=7/3.
        rows = ([{'vehicle_id': 'v', 'date': 'd1', 'recording_id': 'r1', 'd': x} for x in [1, 3]]
                + [{'vehicle_id': 'v', 'date': 'd1', 'recording_id': 'r2', 'd': 10}]
                + [{'vehicle_id': 'v', 'date': 'd2', 'recording_id': 'r3', 'd': 0} for _ in range(3)])
        result = ES.aggregate(rows, 'd')
        self.assertEqual(result['recordings'][('v', 'd1', 'r1')], 2)
        self.assertEqual(result['days'], {('v', 'd1'): 6, ('v', 'd2'): 0})
        self.assertEqual(result['total'], 3)
        self.assertAlmostEqual(result['contrast_pooled_window_mean'], 2.3333333333333333)
        self.assertNotEqual(result['total'], result['contrast_pooled_window_mean'])

    def test_11_coverage_gap_list_unchanged(self):
        # Registered3 - present2 = one coverage gap; all three identities remain in the list and coverage rows.
        rows, records, authority, outputs = fixture([('v', 'd', 'r1', 1), ('v', 'd', 'r1', 1), ('v', 'd', 'r2', 1)])
        original = copy.deepcopy(rows)
        gap = ES.identity(rows[1])
        del records[gap]
        report = ES.score(rows, records, authority, outputs)
        self.assertEqual(report['coverage']['listed'], 3)
        self.assertEqual(report['coverage']['with_record'], 2)
        self.assertEqual(report['coverage']['coverage_gaps'], [list(gap)])
        self.assertEqual(len(report['coverage']['rows']), 3)
        self.assertEqual(rows, original)

    def test_12_mask_mismatch_stops(self):
        # Authority has30 valid frames; H5 has29, differing only at zero-based frame29 => stop, no intersection.
        rows, records, authority, outputs = fixture([('v', 'd', 'r', 1)])
        ident = ES.identity(rows[0])
        records[ident]['center_gt_trajs_mask'][29] = 0
        with self.assertRaises(ES.ScoringStopped) as caught:
            ES.score(rows, records, authority, outputs)
        self.assertEqual(caught.exception.report['identity'], list(ident))
        self.assertEqual(caught.exception.report['field'], 'center_gt_trajs_mask[:30]')

    def test_13_incomplete_expected_valid_anchor_stops(self):
        # Both masks agree on29/30 valid frames, but eligibility still says eligible(any future valid); F3 requires30/30 => anomaly.
        rows, records, authority, outputs = fixture([('v', 'd', 'r', 1)])
        ident = ES.identity(rows[0])
        authority[ident]['scenario']['tracks']['ego']['state']['valid'][50] = 0
        records[ident]['center_gt_trajs_mask'][29] = 0
        with self.assertRaises(ES.ScoringStopped) as caught:
            ES.score(rows, records, authority, outputs)
        self.assertEqual(caught.exception.report['field'], 'future_scoring_mask')
        self.assertIn('data/mapping anomaly', str(caught.exception))

    def test_14_reference_unavailable_only_excludes_pair(self):
        # Three covered/scored windows, one has0 consecutive history pairs => paired2, excluded1; paired model-CV=1000mm.
        rows, records, authority, outputs = fixture([('v', 'd1', 'r1', 1), ('v', 'd1', 'r1', 1), ('v', 'd2', 'r2', 3)])
        ident = ES.identity(rows[2])
        alternate = np.array([int(j % 2 == 0) for j in range(21)])
        records[ident]['history_valid'] = alternate
        authority[ident]['scenario']['tracks']['ego']['state']['valid'][:21] = alternate
        report = ES.score(rows, records, authority, outputs)
        self.assertEqual(report['coverage']['listed'], 3)
        self.assertEqual(report['coverage']['with_record'], 3)
        self.assertEqual(len(report['windows']), 3)
        self.assertEqual(report['paired_subset']['windows'], 2)
        self.assertEqual(report['paired_subset']['excluded'], 1)
        self.assertEqual(report['paired_subset']['excluded_recordings'], ['r2'])
        self.assertEqual(report['paired_subset']['excluded_vehicle_days'], [('v', 'd2')])
        self.assertEqual(report['reference_counts']['unavailable_no_consecutive_valid_pair'], 1)
        self.assertEqual(report['aggregate']['d_top1_vs_cv']['total'], 1000)
        self.assertEqual(report['aggregate']['d_minade6_vs_k6']['total'], 1000)
        # All-scored day means1000 and3000 => equal-day model ADE2000; paired-only ADE1000.
        self.assertEqual(report['aggregate']['model_top1_ade_all_scored']['total'], 2000)
        self.assertEqual(report['aggregate']['model_top1_ade']['total'], 1000)

    def test_15_bootstrap_upper_and_single_day(self):
        # Any resample of(-1,-1,-1) has mean-1 => sorted upper[ceil(.975*10000)-1=9749]=-1; N1<2 => not computable.
        result = ES.paired_bootstrap([-1, -1, -1])
        self.assertTrue(result['computable'])
        self.assertEqual(result['mean_mm'], -1)
        self.assertEqual(result['upper_mm'], -1)
        self.assertEqual(result['replicates'], 10000)
        self.assertEqual(result['seed'], 20261021)
        self.assertEqual(result['upper_index'], 9749)
        single = ES.paired_bootstrap([-1])
        self.assertFalse(single['computable'])
        self.assertIsNone(single['upper_mm'])

    def test_16_gate_all_conditions(self):
        # Constant(-1,-1) and(-2,-2): means/uppers -1/-2 => pass; constant0: mean=upper=0 => fail in either group.
        self.assertTrue(ES.minimum_usability_gate([-1, -1], [-2, -2])['passed'])
        self.assertFalse(ES.minimum_usability_gate([0, 0], [-1, -1])['passed'])
        self.assertFalse(ES.minimum_usability_gate([-1, -1], [0, 0])['passed'])
        # (-2,0): mean=-1, resampled means in{-2,-1,0}, upper0 => fail in either group despite negative mean.
        left = ES.minimum_usability_gate([-2, 0], [-1, -1])
        right = ES.minimum_usability_gate([-1, -1], [-2, 0])
        self.assertEqual(left['comparisons']['top1_vs_cv']['mean_mm'], -1)
        self.assertEqual(left['comparisons']['top1_vs_cv']['upper_mm'], 0)
        self.assertFalse(left['passed'])
        self.assertFalse(right['passed'])
        # N1 in either group, or a non-finite d, is not computable => fail without deleting/filling a day.
        self.assertFalse(ES.minimum_usability_gate([-1], [-1, -1])['passed'])
        self.assertFalse(ES.minimum_usability_gate([-1, -1], [-1])['passed'])
        self.assertFalse(ES.minimum_usability_gate([-1, np.nan], [-1, -1])['passed'])
        self.assertFalse(ES.minimum_usability_gate([-1, -1], [-1, np.inf])['passed'])


if __name__ == '__main__':
    unittest.main()
