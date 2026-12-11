import copy
import dataclasses
import importlib.util
import math
from pathlib import Path
import tempfile
import unittest
import numpy as np
from controlled_seed_training_v1_1.common import (array_record, checked, digest, load,
                                               relative_path, save, sha, signed)
from controlled_seed_training_v1_1.protocol import read_sample, split_parents, transform
from controlled_seed_training_v1_1.runtime import batches, native_config


class ProtocolTests(unittest.TestCase):
    def test_frozen_real_parent_counts_and_disjoint_roles(self):
        reference = load(Path(__file__).parents[1] / 'reference.json')
        rows = [{'parent': p} for p, n in reference['parent_sample_counts'].items() for _ in range(n)]
        roles = split_parents(rows)
        self.assertEqual(roles, reference['parent_roles'])
        self.assertEqual(len(roles['train']), 33)
        self.assertEqual(len(roles['dev']), 9)
        self.assertFalse(set(roles['train']) & set(roles['dev']))
        self.assertEqual({r: sum(x['parent'] in ps for x in rows) for r, ps in roles.items()},
                         {'train': 888, 'dev': 307})
        self.assertEqual(split_parents(list(reversed(rows))), roles)

    def test_batch_budget_includes_each_sample_once(self):
        data = list(range(888))
        pieces = list(batches(data, list(reversed(data))))
        self.assertEqual(len(pieces), 56)
        self.assertEqual(len(pieces[-1]), 8)
        self.assertEqual([v for b in pieces for v in b], list(reversed(data)))
        self.assertEqual(56 * 70, 3920)

    def arrays(self, n=20):
        return dict(agents=np.arange(n * 20 * 9, dtype=np.float32).reshape(n, 20, 9),
                    matrix=np.ones((3, 20, 32), dtype=np.float32),
                    labels=np.ones((30, 3), dtype=np.float32))

    def test_prefix_preserves_ego_order_and_other_arrays(self):
        raw = self.arrays()
        after = transform(raw)
        np.testing.assert_array_equal(after['agents'], raw['agents'][:19])
        self.assertEqual(after['agents'].shape[0], 19)
        for field in ('matrix', 'labels'):
            self.assertEqual(array_record(raw[field]), array_record(after[field]))
        self.assertEqual(raw['agents'].shape[0], 20)

    def test_ego_only_and_under_budget_no_synthetic_padding(self):
        for n in (1, 4, 18, 19):
            raw = self.arrays(n)
            self.assertEqual(array_record(transform(raw)['agents']), array_record(raw['agents']))

    def test_bad_shapes_and_nonfinite_fail(self):
        for field, shape in [('agents', (0, 20, 9)), ('matrix', (3, 19, 32)), ('labels', (29, 3))]:
            raw = self.arrays()
            raw[field] = np.zeros(shape, dtype=np.float32)
            with self.assertRaises(ValueError):
                transform(raw)
        with self.assertRaises(ValueError):
            array_record(np.asarray([float('nan')], dtype=np.float32))

    def test_verified_numeric_load_rejects_payload_and_file_mutation(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'samples').mkdir()
            raw = self.arrays()
            path = root / 'samples' / '000000.npz'
            np.savez_compressed(path, **raw)
            row = {'sample_file': 'samples/000000.npz', 'sample_file_sha256': sha(path),
                   'arrays': {k: array_record(v) for k, v in raw.items()}}
            np.testing.assert_array_equal(read_sample(root, row)['agents'], raw['agents'][:19])
            corrupt = copy.deepcopy(row)
            corrupt['arrays']['labels']['sha256'] = '0' * 64
            with self.assertRaises(ValueError):
                read_sample(root, corrupt)
            path.write_bytes(b'changed')
            with self.assertRaises(ValueError):
                read_sample(root, row)

    def test_manifest_change_and_path_escape_fail(self):
        good = signed({'roles': {'train': ['A'], 'dev': ['B']}})
        checked(good)
        good['roles']['dev'] = ['A']
        with self.assertRaises(ValueError):
            checked(good)
        for name in ('../x', '/x', 'C:/x', 'a\\x', './x'):
            with self.assertRaises(ValueError):
                relative_path('.', name)

    def test_config_unannotated_heads_and_relocated_frozen_assets(self):
        # Mirrors the relevant native dataclass schema without importing Torch/nuPlan.
        @dataclasses.dataclass
        class Config:
            exp_name: str
            NUM_HEADS = 2
            output_dir: str = ''
            temp_file_dir: str = ''
            NUM_AGENTS: int = 20
            USE_HISTORY: bool = True
            DIM_T: int = 20
            pred_horizon: int = 30
            do_train: bool = True
            do_eval: bool = False
            do_test: bool = False
            batch_size: int = 16
            data_workers: int = 8
            max_epochs: int = 1
            learning_rate: float = .01
            use_z_norm: bool = False
            vae_weight_path: str = ''
            z_stats_path: str = ''
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'template.json'
            save(path, {'exp_name': 'old', 'vae_ckpt_path': 'stale_local_path', 'traj_loss_weight': 9.})
            contract = {'template_config': str(path), 'training': {'learning_rate': .0003, 'trajectory_loss_weight': 2.},
                        'native': {'vae': '/frozen/vae.pth', 'z_stats': '/frozen/z.pt'}}
            cfg = native_config(contract, Config, Path(tmp))
            self.assertEqual(cfg.NUM_HEADS, 2)
            self.assertEqual(cfg.NUM_AGENTS, 19)
            self.assertFalse(cfg.USE_HISTORY)
            self.assertEqual(cfg.traj_loss_weight, 2.)
            self.assertEqual(cfg.vae_weight_path, '/frozen/vae.pth')
            self.assertEqual(cfg.z_stats_path, '/frozen/z.pt')
            self.assertEqual(cfg.max_epochs, 70)


if __name__ == '__main__':
    unittest.main()
