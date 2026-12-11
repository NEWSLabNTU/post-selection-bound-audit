"""Pure logic: the run comparison tool, on hand-made run directories.  A real CPU torch tensor is used where noted."""
import collections
import json
import os
import pickle
import random
import tempfile
import unittest

import numpy as np

import fixture_factory  # noqa: F401
import compare_runs as cr
import lineage_check as lc


def state(**changes):
    base = {'state_dict': {'w': np.arange(4.0)},
            'optimizer_states': [{'state': {0: {'step': 3}}, 'param_groups': [{'lr': 0.5, 'nesterov': False, 'maximize': None}]}],
            'lr_schedulers': [{'last_epoch': 3, 'milestones': collections.Counter({10: 1}), '_last_lr': [0.5]}],
            'cl89_rng': {'python': (3, (1, 2, 3), None), 'numpy': ('MT19937', np.arange(3, dtype=np.uint32), 1, 0, 0.0)},
            'cl89_meta': {'run_id': 'r1', 'branch_id': 'b1', 'checkpoint_name': 'n1', 'resume_origin': None, 'seed': 1},
            'epoch': 1}
    base.update(changes)
    return base


def write_run(base, name, *, order=('k0', 'k1'), exposure=(0, 1), loss='3f800000', lr='0x1.0p-1', tensor=1.0, ckpt=None, coverage=None):
    run = os.path.join(base, name)
    os.makedirs(run)
    with open(os.path.join(run, 'sample_manifest.jsonl'), 'w') as handle:
        handle.writelines(k + '\n' for k in order)
    with open(os.path.join(run, 'exposure_rank0.jsonl'), 'w') as handle:
        handle.write(json.dumps({'epoch': 1, 'batch_idx': 0, 'global_step': 0, 'rank': 0, 'indices': list(exposure)}) + '\n')
    with open(os.path.join(run, 'step_log_rank0.jsonl'), 'w') as handle:
        handle.write(json.dumps({'epoch': 1, 'batch_idx': 0, 'global_step': 0, 'loss_hex': loss, 'loss_dtype': 'torch.float32', 'lr_hex': [lr]}) + '\n')
    with open(os.path.join(run, 'initial_model_state.pt'), 'wb') as handle:
        pickle.dump({'w': np.full(2, tensor)}, handle)
    if coverage is not None:
        with open(os.path.join(run, 'coverage.json'), 'w') as handle:
            json.dump(coverage, handle)
    ckpt_path = os.path.join(run, 'epoch=001.ckpt')
    with open(ckpt_path, 'wb') as handle:
        pickle.dump(ckpt or state(), handle)
    lineage = os.path.join(run, 'RUN_LINEAGE.jsonl')
    lc.append_line(lineage, {'kind': 'checkpoint_complete', 'run_id': name, 'branch_id': name, 'epoch': 1, 'global_step': 1,
                             'checkpoint_path': ckpt_path, 'checkpoint_sha256': lc.sha256_file(ckpt_path),
                             'prev_same_branch': None, 'resume_origin': None})
    return run, lineage


def load(path):
    with open(path, 'rb') as handle:
        return pickle.load(handle)


class DeepCompareTests(unittest.TestCase):
    def test_deep_compare_identical_with_volatile_excluded(self):
        other = state(cl89_meta={'run_id': 'r2', 'branch_id': 'b2', 'checkpoint_name': 'n2', 'resume_origin': {'x': 1}, 'seed': 1})
        self.assertEqual(cr.deep_compare(state(), other), [])

    def test_deep_compare_detects_scheduler_scalar(self):
        other = state(lr_schedulers=[{'last_epoch': 4, 'milestones': collections.Counter({10: 1}), '_last_lr': [0.5]}])
        self.assertEqual(cr.deep_compare(state(), other)[0]['path'], '$.lr_schedulers[0].last_epoch')
        other = state(lr_schedulers=[{'last_epoch': 3, 'milestones': collections.Counter({10: 2}), '_last_lr': [0.5]}])
        self.assertTrue(cr.deep_compare(state(), other))

    def test_deep_compare_detects_python_rng_tuple(self):
        a = state(cl89_rng={'python': random.getstate(), 'numpy': None})
        random.random()
        b = state(cl89_rng={'python': random.getstate(), 'numpy': None})
        self.assertTrue(any(d['path'].startswith('$.cl89_rng.python') for d in cr.deep_compare(a, b)))

    def test_deep_compare_detects_numpy_rng_array(self):
        other = state(cl89_rng={'python': (3, (1, 2, 3), None), 'numpy': ('MT19937', np.array([0, 1, 9], dtype=np.uint32), 1, 0, 0.0)})
        self.assertEqual(cr.deep_compare(state(), other)[0]['what'], 'array bits')

    def test_deep_compare_key_set_difference(self):
        other = state()
        other['extra_loop_state'] = {'x': 1}
        self.assertEqual(cr.deep_compare(state(), other)[0]['what'], 'keys')

    def test_deep_compare_type_difference(self):
        self.assertEqual(cr.deep_compare({'x': 1}, {'x': 1.0})[0]['what'], 'type')
        self.assertEqual(cr.deep_compare({'x': (1,)}, {'x': [1]})[0]['what'], 'type')
        self.assertEqual(cr.deep_compare({'x': True}, {'x': 1})[0]['what'], 'type')
        self.assertEqual(cr.deep_compare(np.zeros(1, np.float32), np.zeros(1, np.float64))[0]['what'], 'array dtype/shape')

    def test_deep_compare_unknown_type_not_skipped(self):
        class Opaque:
            pass
        self.assertIn('not skipped', cr.deep_compare({'x': Opaque()}, {'x': Opaque()})[0]['what'])

    def test_deep_compare_float_last_bit_and_signed_zero(self):
        self.assertEqual(cr.deep_compare(1.0, float.fromhex('0x1.0000000000001p+0'))[0]['what'], 'float bits')
        self.assertTrue(cr.deep_compare(0.0, -0.0))
        self.assertEqual(cr.deep_compare(float('nan'), float('nan')), [])

    def test_deep_compare_real_cpu_tensor(self):
        import torch
        self.assertEqual(cr.deep_compare(torch.ones(2), torch.ones(2)), [])
        self.assertEqual(cr.deep_compare(torch.ones(2), torch.tensor([1.0, 1.0000001]))[0]['what'], 'tensor bits')
        self.assertEqual(cr.deep_compare(torch.ones(2), torch.ones(2, dtype=torch.float64))[0]['what'], 'tensor dtype')


class CompareRunsTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()

    def tearDown(self):
        self.tmp.cleanup()

    def compare(self, a, b, declared=None):
        return cr.compare_runs(a[0], b[0], a[1], b[1], [1], declared, loader=load)

    def test_compare_identical_runs_pass(self):
        result = self.compare(write_run(self.tmp.name, 'a'), write_run(self.tmp.name, 'b'))
        self.assertTrue(result['identical'], result['differences'])
        self.assertEqual(result['conclusion'], cr.CONCLUSION_PASS)
        self.assertEqual(result['checkpoint_epochs_compared'], [1])

    def test_compare_last_ulp_loss_differs(self):
        result = self.compare(write_run(self.tmp.name, 'a', loss='0000803f'), write_run(self.tmp.name, 'b', loss='0100803f'))
        self.assertFalse(result['identical'])
        self.assertEqual(result['differences'][0]['fields'], ['loss_hex'])

    def test_compare_one_tensor_differs(self):
        other = state(state_dict={'w': np.array([0.0, 1.0, 2.0, np.nextafter(3.0, 4.0)])})
        result = self.compare(write_run(self.tmp.name, 'a'), write_run(self.tmp.name, 'b', ckpt=other))
        self.assertEqual(result['differences'][0]['path'], '$.state_dict.w')
        self.assertEqual(result['conclusion'], cr.CONCLUSION_FAIL)

    def test_compare_order_differs(self):
        result = self.compare(write_run(self.tmp.name, 'a'), write_run(self.tmp.name, 'b', order=('k1', 'k0')))
        self.assertTrue(any(d['path'] == 'sample_manifest' for d in result['differences']))
        result = self.compare(write_run(self.tmp.name, 'c'), write_run(self.tmp.name, 'd', exposure=(1, 0)))
        self.assertTrue(any('consumed samples' in d['what'] for d in result['differences']))

    def test_compare_initial_state_differs(self):
        result = self.compare(write_run(self.tmp.name, 'a'), write_run(self.tmp.name, 'b', tensor=2.0))
        self.assertTrue(any('initial_model_state' in d['path'] for d in result['differences']))

    def test_compare_ignores_file_sha_same_state(self):
        a, b = write_run(self.tmp.name, 'a'), write_run(self.tmp.name, 'b')
        with open(lc.load_lines(b[1])[0]['checkpoint_path'], 'wb') as handle:
            pickle.dump(state(), handle, protocol=2)
        self.assertNotEqual(lc.sha256_file(lc.load_lines(a[1])[0]['checkpoint_path']),
                            lc.sha256_file(lc.load_lines(b[1])[0]['checkpoint_path']))
        self.assertTrue(self.compare(a, b)['identical'])

    def test_conclusion_wording_limited(self):
        result = self.compare(write_run(self.tmp.name, 'a'), write_run(self.tmp.name, 'b'))
        text = json.dumps(result, ensure_ascii=False)
        self.assertEqual(result['conclusion'], '在本绑定环境与本测试范围内复现')
        for word in ('入口已验证', '可复现已证', 'dev 零访问已证'):
            self.assertNotIn(word, text)
        self.assertIn('只限实际覆盖范围', result['scope_limit'])

    def test_coverage_lists_uncovered(self):
        result = self.compare(write_run(self.tmp.name, 'a'), write_run(self.tmp.name, 'b'))
        names = {u['item'] for u in result['coverage']['uncovered']}
        self.assertEqual(names, set(cr.COVERAGE_ITEMS))

    def test_coverage_separates_observed_declared(self):
        seen = {'input_shapes': ['x:[4]'], 'optimizer_state_first_created': {'epoch': 1, 'batch_idx': 0},
                'checkpoint_save_restore': {'saved_epochs': [1], 'resumed_from_epoch': None}, 'tail_batch': None}
        declared = {'agent_mask_branches': ['b1'], 'deterministic_op_paths': ['p1']}
        result = self.compare(write_run(self.tmp.name, 'a', coverage=seen), write_run(self.tmp.name, 'b', coverage=seen), declared)
        coverage = result['coverage']
        self.assertEqual(set(coverage['covered_observed']), {'input_shapes', 'optimizer_state_first_created', 'checkpoint_save_restore'})
        self.assertEqual(set(coverage['covered_declared']), {'agent_mask_branches', 'deterministic_op_paths'})

    def test_coverage_tail_batch_observed_only(self):
        """drop_last=False does not imply a tail batch: only what the runs recorded counts (1417 line 24)."""
        none = {'tail_batch': None}
        result = self.compare(write_run(self.tmp.name, 'a', coverage=none), write_run(self.tmp.name, 'b', coverage=none))
        self.assertIn('tail_batch', {u['item'] for u in result['coverage']['uncovered']})
        tail = {'tail_batch': {'sizes': [2]}}
        result = self.compare(write_run(self.tmp.name, 'c', coverage=tail), write_run(self.tmp.name, 'd', coverage=tail))
        self.assertEqual(result['coverage']['covered_observed']['tail_batch'], {'sizes': [2]})


if __name__ == '__main__':
    unittest.main()
