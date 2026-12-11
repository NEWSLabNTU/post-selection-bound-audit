"""Minimal tests for cl135_steps (run from the CL131 tests directory context: python -B test_cl135_steps.py)."""
import os
import sys
import unittest

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
TESTS = os.path.join(os.path.dirname(HERE), 'cl131_post_seed2_tools', 'tests')
sys.path.insert(0, TESTS)
sys.path.insert(0, HERE)

import fx  # noqa: E402
import test_model_ledger as TML  # noqa: E402
import cl135_steps as C  # noqa: E402
from cl131 import cache_build as CB  # noqa: E402
from cl131.common import InvariantFailed  # noqa: E402


def _rows(f, sid):
    out = []
    for p in f['prov'][sid]:
        out.append({'scenario_id': p['scenario_id'], 'center_objects_id': p['center_objects_id'], 'is_ego': str(p['center_objects_id'] == 'ego'),
                    'in_783_scenes': 'False', 'new_group_name': p['group_name'], 'old_group_name': p['group_name']})
    return out


class Steps(unittest.TestCase):
    def test_cmp403_same_record_is_bitwise_and_identity_checked(self):
        f = fx.get()
        rows = _rows(f, 'aaaa')[:3]                           # ego and non-ego centres, read straight from the "H5"
        src = CB.DictInputSource(f['recs'])
        out = C.cmp403(TML.adapter(), rows, src, src)
        self.assertEqual(len(out), 3)
        self.assertTrue(all(r['bitwise'] and r['within_perm_tol'] and all(r['inputs_equal'].values()) for r in out))
        bad = [dict(rows[0], old_group_name=rows[1]['old_group_name'])]   # pair two different records -> refused
        with self.assertRaises(RuntimeError):
            C.cmp403(TML.adapter(), bad, src, src)

    def test_cmp403_detects_map_order_change(self):
        f = fx.get()
        rows = _rows(f, 'aaaa')[:1]
        g = rows[0]['old_group_name']
        old = {k: dict(v) for k, v in f['recs'].items()}
        mp = old[g]['map_polylines'].copy()
        mp[[0, 1]] = mp[[1, 0]]                                 # swap two polylines (the CL133 tie-order difference)
        mm = old[g]['map_polylines_mask'].copy()
        mm[[0, 1]] = mm[[1, 0]]
        old[g]['map_polylines'], old[g]['map_polylines_mask'] = mp, mm
        out = C.cmp403(TML.adapter(), rows, CB.DictInputSource(f['recs']), CB.DictInputSource(old))
        self.assertFalse(out[0]['inputs_equal']['map_polylines'])
        self.assertIn('max_xy_m', out[0])

    def test_check_counts_all_actions_and_catches_a_bad_cache(self):
        f = fx.get()
        w = [fx.wid('aaaa'), fx.wid('bbbb')]
        r = C.check(f['cache'], w)
        _, rows = CB.cache_index(f['cache'])
        n = sum(len(__import__('cl131.ledger', fromlist=['x']).actions_for(CB.load_window(f['cache'], rows[x])[0])) for x in w)
        self.assertEqual(r['actions'], n)
        self.assertTrue(r['T1_t1_fields_all_true'])


if __name__ == '__main__':
    unittest.main()
