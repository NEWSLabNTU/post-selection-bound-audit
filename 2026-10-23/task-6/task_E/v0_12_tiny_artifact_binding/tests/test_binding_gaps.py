import argparse
import copy
import json
import os
import pickle
import stat
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest.mock import patch

from test_dynamic_writer import ROOT, fixture, jsonput, put, writer

A_LIST = None
FORMAL_PLAN = None


def tiny_case():
    registry = writer.load_json(ROOT / 'config/registered_tiny/REGISTRY.json')
    plan = {'mode': 'REAL_SNAPSHOT_ISOLATION', 'cohort_kind': 'REGISTERED_TINY',
            'read_config': writer.binding(ROOT / 'config/autobot_read_config.json'),
            'registered_tiny': {'source': writer.binding(ROOT / 'config/tiny_test_batches.json'),
                                'registry': writer.binding(ROOT / 'config/registered_tiny/REGISTRY.json')}}
    batches = copy.deepcopy(registry['batches'])
    for b in batches:
        for item in (b['sample'], b['identities'], b['models']['autobot']):
            item['path'] = str(ROOT / item['path'])
        b['a_targets'] = writer.binding(A_LIST)
    return plan, batches


def sibling_case(root):
    batch, _ = fixture(root, sibling=True)
    return batch


class Gaps(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='task_e_v012_')
        self.root = Path(self.temp.name)
    def tearDown(self):
        self.temp.cleanup()

    def test_exact_tiny_two_batches_42_36_and_A(self):
        plan, batches = tiny_case()
        totals = []
        for b in batches:
            evidence = writer.validate_cohort(plan, b)
            _, expected, _ = writer.expectations(b)
            self.assertEqual(expected['anchor_count'], 2)
            self.assertEqual(expected['expected_ego_training_targets'], 2)
            self.assertEqual(evidence['registered_targets'], expected['target_count'])
            totals.append(expected['target_count'])
        self.assertEqual(totals, [42, 36])

    def test_wrong_declared_tiny_hash_rejected(self):
        plan, batches = tiny_case()
        plan['registered_tiny']['source']['sha256'] = '0' * 64
        with self.assertRaisesRegex(ValueError, 'tiny source/registry hash'):
            writer.validate_cohort(plan, batches[0])

    def test_changed_tiny_file_with_original_hash_rejected(self):
        plan, batches = tiny_case()
        changed = self.root / 'changed.json'
        changed.write_text('[]', encoding='utf-8')
        plan['registered_tiny']['source']['path'] = str(changed)
        with self.assertRaisesRegex(ValueError, 'hash mismatch'):
            writer.validate_cohort(plan, batches[0])

    def test_changed_tiny_identities_even_with_new_hash_rejected(self):
        plan, batches = tiny_case()
        ids = writer.load_json(batches[0]['identities']['path'])
        ids.reverse()
        batches[0]['identities'] = jsonput(self.root / 'ids.json', ids)
        with self.assertRaisesRegex(ValueError, 'exact registered files'):
            writer.validate_cohort(plan, batches[0])

    def test_tiny_mode_cannot_accept_ordinary_or_production(self):
        plan, batches = tiny_case()
        ordinary = copy.deepcopy(batches[0])
        ordinary['batch_id'] = 'train-s02-batch-0002'
        with self.assertRaises(ValueError):
            writer.validate_cohort(plan, ordinary)
        plan['mode'] = 'PRODUCTION'
        with self.assertRaisesRegex(ValueError, 'isolation-only'):
            writer.validate_cohort(plan, batches[0])

    def test_formal_branch_all_twenty_unchanged_and_tiny_rejected(self):
        formal = writer.load_json(FORMAL_PLAN)
        plan = {'cohort_kind': 'FORMAL_20', 'formal_plan': writer.binding(FORMAL_PLAN),
                'read_config': writer.binding(ROOT / 'config/autobot_read_config.json')}
        for b in formal['batches']:
            self.assertEqual(writer.validate_cohort(plan, b)['kind'], 'FORMAL_20')
        _, tiny = tiny_case()
        with self.assertRaisesRegex(ValueError, 'frozen D batch'):
            writer.validate_cohort(plan, tiny[0])
        altered = copy.deepcopy(formal['batches'][0])
        altered['sample']['sha256'] = '0' * 64
        with self.assertRaises(ValueError):
            writer.validate_cohort(plan, altered)

    def test_legal_sibling_mapping_allowed_without_scene_copy(self):
        batch = sibling_case(self.root)
        sample, _, members = writer.expectations(batch)
        root, mapping, names = writer.native_inputs(batch, sample, members)
        self.assertEqual(root.name, 'index')
        self.assertEqual(mapping[names[0]], '../recordings/000000/scenarios')
        self.assertEqual(len(list(Path(batch['batch_artifact_root']).rglob('sd_*.pkl'))), 1)

    def test_outside_artifact_manifest_rejected(self):
        batch = sibling_case(self.root)
        manifest = writer.load_json(batch['scene_manifest']['path'])
        manifest['scenes'][0].update(put(self.root / 'outside.pkl', b'outside'))
        batch['scene_manifest'] = jsonput(Path(batch['scene_manifest']['path']), manifest)
        sample, _, members = writer.expectations(batch)
        with self.assertRaisesRegex(ValueError, 'outside bound batch artifact root'):
            writer.native_inputs(batch, sample, members)

    def test_mapping_outside_artifact_rejected(self):
        batch = sibling_case(self.root)
        outside = self.root / 'outside'
        outside.mkdir()
        (outside / 'sd_nuplan_v1.1_start-1.pkl').write_bytes(b'outside')
        batch['dataset_mapping'] = put(Path(batch['dataset_mapping']['path']), pickle.dumps({
            'sd_nuplan_v1.1_start-1.pkl': '../../outside'}))
        sample, _, members = writer.expectations(batch)
        with self.assertRaisesRegex(ValueError, 'outside bound batch artifact root'):
            writer.native_inputs(batch, sample, members)

    def test_symlink_component_rejected_before_realpath(self):
        batch = sibling_case(self.root)
        sample, _, members = writer.expectations(batch)
        original = Path.lstat
        def lstat(path):
            if path.name == 'recordings':
                return types.SimpleNamespace(st_mode=stat.S_IFLNK, st_file_attributes=0)
            return original(path)
        with patch.object(Path, 'lstat', lstat):
            with self.assertRaisesRegex(ValueError, 'symlink/reparse'):
                writer.native_inputs(batch, sample, members)

    def test_hard_link_metadata_rejected(self):
        batch = sibling_case(self.root)
        scene = Path(writer.load_json(batch['scene_manifest']['path'])['scenes'][0]['path'])
        sample, _, members = writer.expectations(batch)
        original = Path.stat
        def stat_result(path, **kwargs):
            result = original(path, **kwargs)
            if path == scene:
                return types.SimpleNamespace(st_mode=result.st_mode, st_nlink=2)
            return result
        with patch.object(Path, 'stat', stat_result):
            with self.assertRaisesRegex(ValueError, 'hard links'):
                writer.native_inputs(batch, sample, members)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--a-list', type=Path, required=True)
    parser.add_argument('--formal-plan', type=Path, required=True)
    args = parser.parse_args()
    A_LIST, FORMAL_PLAN = args.a_list, args.formal_plan
    result = unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(Gaps))
    document = {'status': 'PASS' if result.wasSuccessful() else 'FAIL', 'tests': result.testsRun,
                'failures': len(result.failures), 'errors': len(result.errors),
                'writer_sha256': writer.file_sha256(ROOT / 'code/run_dynamic_autobot_sample.py'),
                'registered_tiny_sha256': writer.TINY_SOURCE_SHA, 'tiny_registry_sha256': writer.TINY_REGISTRY_SHA,
                'tiny_targets': [42, 36], 'formal_batches_validated': 20,
                'symlink_test': 'synthetic lstat injection; no real symlink created',
                'hardlink_test': 'synthetic st_nlink=2 injection; Windows sandbox disallows creating hard links',
                'server_connected': False, 'native_h5_written': False}
    with (ROOT / 'outputs/BINDING_GAP_TEST_RESULT.json').open('x', encoding='utf-8') as handle:
        json.dump(document, handle, indent=2)
    raise SystemExit(0 if result.wasSuccessful() else 1)
