"""CL135 tool change: cache_build binds the writer that built the H5 (--provenance-base-dataset-sha256).

The native fallback (all native centres) must run the same writer as the H5; with the CL133 writer (ego exemption,
651d3030) a slow ego stays a centre and T1 is met bit for bit after an ego-only attempt fails on map tie order.
The tie-order failure itself cannot be produced reliably on a synthetic map, so the ego-only attempt is made to swap
two map rows (what an unstable argsort over a different candidate array does on real scenes, CL135 §3)."""
import copy
import importlib.util
import os
import pickle
import sys
import unittest

import numpy as np

import harness as H
from cl131 import cache_build as CB
from cl131 import native_rows as NR
from cl131.common import InvariantFailed

CL133 = os.path.join(H.FIX, 'base_dataset_provenance_cl133.py')
CL133_SHA = '651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7'


def load_cls(path, name):
    H.install_stubs()
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(name, path)
        mod = importlib.util.module_from_spec(spec)
        sys.modules[name] = mod
        spec.loader.exec_module(mod)
    return sys.modules[name]


def write_with(mod, scene, prefix='syn-0-%d'):
    """What the writer `mod` puts into the H5 for one scene (native centres, postprocess included)."""
    inst = object.__new__(mod.BaseDataset)
    inst.config = NR.make_config(H.read_config())
    inst.starting_frame = 0
    inst._cl61_slots = None
    out = inst.postprocess(inst.process(inst.preprocess(copy.deepcopy(scene))))
    slots = mod._cl61_take_slots(inst, len(out))
    recs, prov = {}, []
    for i, rec in enumerate(out):
        g = (prefix % 0) + '-%d' % i
        recs[g] = {k: (np.bytes_(v) if isinstance(v, str) else v) for k, v in rec.items()}
        prov.append({'group_name': g, 'scenario_id': str(rec['scenario_id']), 'center_objects_id': str(rec['center_objects_id']),
                     'slot_object_ids': slots[i]['slot_object_ids'], 'n_valid_slots': slots[i]['n_valid_slots']})
    return recs, prov


def tie_swapping(cls):
    """Subclass: in ego-only mode, swap map rows 0 and 1 (stands in for the tie-order difference)."""
    class Swapped(cls):
        def get_map_data(self, center_objects, map_infos):
            mp, mm, mc = super().get_map_data(center_objects, map_infos)
            if self.config.get('only_train_on_ego'):
                for a in (mp, mm, mc):
                    a[:, [0, 1]] = a[:, [1, 0]]
            return mp, mm, mc
    return Swapped


class WriterBinding(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.m133 = load_cls(CL133, 'cl133_writer_for_test')
        cls.m8 = load_cls(H.PROVENANCE, 'cl8eb_writer_for_test')
        cls.scene = H.make_scene(seed=11, n_hist=18, ego_v=0.1, sid='slow')      # slow ego: the 8eb457b6 filter drops it
        cls.recs, cls.prov = write_with(cls.m133, cls.scene)
        cls.tmp = __import__('tempfile').mkdtemp(prefix='cl135_wb_')
        p = os.path.join(cls.tmp, 'sd_slow.pkl')
        data = pickle.dumps(cls.scene, protocol=4)
        open(p, 'wb').write(data)
        cls.entry = {'path': p, 'sha256': __import__('hashlib').sha256(data).hexdigest(), 'scenario_id': 'slow'}
        cls.w = {'window_id': 'r|1|ego', 'vehicle_day': 'd', 'recording_id': 'r', 'anchor_us': 1}

    def build(self, cls):
        return CB.build_window(self.w, self.entry, self.prov, CB.DictInputSource(self.recs), cls, H.read_config())

    def test_cl133_writer_has_an_ego_record_and_ego_only_passes(self):
        self.assertTrue(any(p['center_objects_id'] == 'ego' for p in self.prov))
        meta, arr = self.build(self.m133.BaseDataset)
        self.assertEqual(meta['status'], 'cached')
        self.assertEqual(meta['t1_centers'], 'ego')
        self.assertTrue(all(meta['t1'].values()))

    def test_fallback_with_the_h5_writer_after_a_map_tie_failure(self):
        meta, arr = self.build(tie_swapping(self.m133.BaseDataset))
        self.assertEqual(meta['status'], 'cached')
        self.assertEqual(meta['t1_centers'], 'native')
        self.assertTrue(all(meta['t1'].values()))                               # judged bit for bit, unchanged criterion
        failed = set(meta['t1_attempts']['ego']['t1_failed_fields'])
        self.assertIn('map_polylines', failed)               # the swapped rows have equal masks here, so the mask may not differ
        self.assertTrue(failed <= {'map_polylines', 'map_polylines_center', 'map_polylines_mask'})
        self.assertTrue(meta['t1_attempts']['ego']['map_polyline_multiset_equal'])
        self.assertEqual(meta['t1_attempts']['native']['t1_failed_fields'], [])

    def test_wrong_writer_cannot_fall_back_and_is_recorded_not_crashed(self):
        meta, arr = self.build(tie_swapping(self.m8.BaseDataset))
        self.assertIsNone(arr)
        self.assertEqual(meta['status'], 't1_fail')
        self.assertIn('error', meta['t1_attempts']['native'])

    def test_writer_sha_is_enforced(self):
        with self.assertRaises(InvariantFailed):
            NR.load_native_class(H.UNITRAJ_ROOT, CL133, NR.PROVENANCE_BASE_DATASET_SHA256)
        self.assertEqual(NR.sha256_file(CL133), CL133_SHA)


if __name__ == '__main__':
    unittest.main()
