"""Synthetic contracts for preserving a sole permutation hold and I2/I3."""
import argparse
from copy import deepcopy
from pathlib import Path
import json
import sys
import unittest
from types import SimpleNamespace

import numpy as np
import torch

from controls_r5 import validate_control_results
from diagnostic_i2_r5 import diagnostic_rows, embedding_order
from diagnostic_i3_r5 import violations
from prechecks_r2 import batch_for, sorted_permutations
from production_ledger_r5 import write_packing
from test_stage_a import fixture_inputs
from wfledger.adapter import WayformerAdapter
from wfledger.history import SLOTS, build_window, load_cache_index, save_cache
from wfledger.ledger import Ledger
from wfledger.preflight import compare_permutation
from wfledger.storage import file_sha, json_new

ROOT = None
class PositionToy(torch.nn.Module):
    def __init__(self):
        super().__init__()
        self.agents_positional_embedding = torch.nn.Parameter(torch.arange(SLOTS+1, dtype=torch.float32).view(1,1,-1,1))
    def _forward(self, history):
        ego = history['ego_in'][:, -1, :1].unsqueeze(1)
        agents = history['agents_in'][:, -1, :, :1]
        both = torch.cat((ego, agents), dim=1) + self.agents_positional_embedding[0, 0]
        x = (both.square().sum((1, 2)) / 512).reshape(-1, 1, 1, 1)
        return dict(predicted_trajectory=x.expand(-1, 6, 60, 5),
                    predicted_probability=torch.ones((len(x), 6), dtype=torch.float32))

class Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        torch.set_num_threads(1)
        cls.mod = WayformerAdapter(PositionToy(), dict(model='Wayformer', epoch=150,
             checkpoint_sha256='1'*64, config_sha256='2'*64, source_sha256='3'*64))
        cls.windows = [build_window(*fixture_inputs(f'rec{i}', 3, 0)) for i in range(4)]
        cls.cache = ROOT/'cache'
        cls.cache_sha = save_cache(cls.cache, cls.windows, dict(h5_sha256='4'*64,
                                 window_manifest_sha256='5'*64, projection_sha256='6'*64, source_sha256='7'*64))
        cls.rows = load_cache_index(cls.cache, cls.cache_sha)['windows']
        cls.preflight = dict(checks='pass', cache_sha256=cls.cache_sha, speed_sha256='8'*64)
        path = ROOT/'INPUT_PREFLIGHT.json'
        json_new(path, cls.preflight)
        cls.results = []
        for w in cls.windows:
            perms = [dict(order=p, **compare_permutation(cls.mod, w, p)) for p in sorted_permutations(w.occupancy)]
            cls.results.append(dict(wid=w.identity, repeat=dict(max_xy_m=0, max_probability=0, same_top1=True),
                                    permutations=perms, passed=all(r['passed'] for r in perms)))
        cls.controls = dict(status='hold', cache_sha256=cls.cache_sha, input_preflight_sha256=file_sha(path),
                            model=cls.mod.identity, results=cls.results, speed_sha256='8'*64)
        cls.control_path = ROOT/'control.json'
        with cls.control_path.open('x', encoding='utf-8', newline='\n') as f:
            f.write(json.dumps(cls.controls, indent=2) + '\n')
        cls.ref = dict(path=cls.control_path, sha256=file_sha(cls.control_path),
                       input_preflight=dict(path=path, sha256=file_sha(path)))

    def test_control_gate_refuses_t5_and_other_unknown_results(self):
        v = lambda control: validate_control_results(control,self.cache_sha,self.mod.identity,self.rows,self.preflight)
        self.assertTrue(v(self.controls))
        wrong = deepcopy(self.controls)
        wrong['results'][0]['repeat']['max_probability'] = 2e-6
        with self.assertRaisesRegex(ValueError, 'T5 repeat'):
            v(wrong)
        wrong = deepcopy(self.controls)
        wrong['results'][0]['other_gate'] = False
        with self.assertRaisesRegex(ValueError, 'unexpected control result'):
            v(wrong)
        wrong = deepcopy(self.controls)
        wrong['results'][0]['permutations'].pop()
        with self.assertRaisesRegex(ValueError, 'incomplete'):
            v(wrong)
        print('P1 lone permutation hold accepted; T5, unregistered and incomplete controls refused',flush=True)

    def test_header_has_byte_exact_hold(self):
        path = ROOT/'formal'
        sha = write_packing(self.cache,self.cache_sha,self.mod,self.ref,path,'formal','a'*64)
        ledger = Ledger(path,sha)
        self.assertEqual(ledger.header['control_record_utf8'].encode(),self.control_path.read_bytes())
        self.assertEqual(ledger.header['controls_sha256'],self.ref['sha256'])
        self.assertIs(ledger.header['fixed_permutation_hold'],True)
        self.assertEqual(ledger.header['batch_size'],128)
        altered = ROOT/'altered_control.json'
        with altered.open('xb') as f:
            f.write(self.control_path.read_bytes()+b' ')
        with self.assertRaisesRegex(ValueError, 'control receipt bytes differ'):
            write_packing(self.cache,self.cache_sha,self.mod,{**self.ref,'path':altered},ROOT/'refused',
                          'formal','a'*64)
        print('P2 hold receipt bytes and results preserved in the formal header',flush=True)

    def test_reindex_copy_reverses_synthetic_position_sensitivity(self):
        slots, axes = embedding_order(3,[3,2,1])
        self.assertEqual(slots[:5], [0,3,2,1,4])
        self.assertEqual(axes[:6], [0,1,4,3,2,5])
        out = ROOT/'I2.json'
        diagnostic_rows(self.cache,self.cache_sha,self.mod,self.ref,SimpleNamespace(measure=lambda m:m),out)
        stats = json.loads(out.read_bytes())
        self.assertTrue(stats['all_passed'])
        self.assertEqual(len(stats['rows']),16)
        self.assertTrue(any(not row['original']['passed'] for row in stats['rows']))
        print('P3 16 isolated paired controls pass after the synthetic slot embedding is reindexed',flush=True)

    def test_monotonic_and_invalid_anchor(self):
        fields = dict(obj_trajs_pos=np.array([[[0.,0.,0.]],[[1.,0.,0.]],[[2.,0.,0.]],[[0.,0.,0.]]]),
                      obj_trajs_mask=np.array([[True],[True],[True],[False]]))
        self.assertEqual(violations(fields,('ego','a','b','c')),[])
        fields['obj_trajs_pos'][1,0,0] = 3
        found = violations(fields,('ego','a','b','c'))
        self.assertEqual([(x[0],x[1]) for x in found],[(1,2)])
        print('P4 I3 accepts ordered slots and finds the exact pair after one inversion',flush=True)

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--out', type=Path, required=True)
    ROOT = parser.parse_args().out
    ROOT.mkdir()
    unittest.main(argv=[sys.argv[0]], verbosity=2)
