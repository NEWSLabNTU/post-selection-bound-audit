import collections
import copy
import csv
import gzip
import hashlib
import importlib.util
import io
import json
import pickle
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'code'))
import run_dynamic_autobot_sample as writer
import corrected_target_gate as checker


def put(path, data):
    path.write_bytes(data)
    return writer.binding(path)


def jsonput(path, value):
    return put(path, json.dumps(value).encode())


def fixture(root, targets=('track-a', 'track-b'), sibling=False):
    ids = [['recording-one', 100]]
    row = {'recording_id': 'recording-one', 'actual_anchor_timestamp_us': 100,
           'start_token': 'start-1', 'eligible_vehicle_track_ids_json': json.dumps(list(targets))}
    sample = {'batch_id': 'dynamic-fixture-0031', 'anchors': [row]}
    stream = io.StringIO(newline='')
    out = csv.DictWriter(stream, fieldnames=['recording_id', 'actual_anchor_timestamp_us',
                                           'eligible_vehicle_target_count', 'eligible_vehicle_track_ids_json'])
    out.writeheader()
    out.writerow({k: v for k, v in dict(row, eligible_vehicle_target_count=len(targets)).items() if k != 'start_token'})
    a = put(root / 'a.csv.gz', gzip.compress(stream.getvalue().encode()))
    sample_binding = jsonput(root / 'sample.json', sample)
    expected = {'batch_id': sample['batch_id'], 'a_sha256': a['sha256'],
                'sample_sha256': sample_binding['sha256'], 'model': 'autobot',
                'expected_target_count': len(targets), 'expected_ego_training_targets': int('ego' in targets),
                'expected_scene_sdc_mappings': 1,
                'expected_training_triplets': [['recording-one', 100, t] for t in targets]}
    scene_root = root / 'scenes_root'
    reader_root = scene_root / 'index' if sibling else scene_root
    scene_directory = scene_root / 'recordings/000000/scenarios' if sibling else scene_root / 'scenarios'
    scene_directory.mkdir(parents=True)
    reader_root.mkdir(parents=True, exist_ok=True)
    scene = {'metadata': {'scenario_id': 'start-1', 'sdc_id': 'ego', 'log_name': 'recording-one_shard'},
             'tracks': {'ego': {'type': 'VEHICLE',
                                'metadata': {'object_id': 'ego', 'nuplan_id': 'ego', 'type': 'VEHICLE', 'track_length': 81},
                                'state': {'position': [[0, 0, 0]] * 81, 'valid': [1] * 81}}}}
    name = 'sd_nuplan_v1.1_start-1.pkl'
    scene_binding = put(scene_directory / name, pickle.dumps(scene))
    batch = {'batch_id': sample['batch_id'], 'sample': sample_binding,
             'a_targets': a, 'identities': jsonput(root / 'identities.json', ids),
             'models': {'autobot': jsonput(root / 'expected.json', expected)},
             'model_window_frames': 81, 'scenario_root': str(reader_root), 'batch_artifact_root': str(scene_root),
             'dataset_mapping': put(reader_root / 'dataset_mapping.pkl', pickle.dumps({name: '../recordings/000000/scenarios' if sibling else 'scenarios'})),
             'scene_manifest': jsonput(reader_root / 'manifest.json', {'batch_id': sample['batch_id'], 'scenes': [
                 {**scene_binding, 'recording_id': 'recording-one', 'actual_anchor_timestamp_us': 100}]}),
             'target_artifact': {**jsonput(root / 'records.json', {'synthetic': True, 'records': [
                 {'scenario_id': 'start-1', 'center_objects_id': target} for target in targets]}),
                 'format': 'synthetic_target_table_json'}}
    return batch, scene


class Tests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='task_e_v0_11_')
        self.root = Path(self.temp.name)
        self.batch, self.scene = fixture(self.root)

    def tearDown(self):
        self.temp.cleanup()

    def test_dynamic_zero_ego_native_input_and_sdc(self):
        sample, expected, members = writer.expectations(self.batch)
        self.assertEqual(expected['target_count'], 2)
        self.assertEqual(expected['expected_ego_training_targets'], 0)
        self.assertEqual(len(writer.native_inputs(self.batch, sample, members)[2]), 1)
        result = checker.evaluate(batch=self.batch, synthetic=True)
        writer.validate_gate(result, expected)
        self.assertEqual(result['scene_sdc_mappings_passed'], 1)

    def test_count_table_mismatch_rejected(self):
        table = writer.load_json(self.batch['models']['autobot']['path'])
        table['expected_target_count'] = 292
        self.batch['models']['autobot'] = jsonput(self.root / 'expected.json', table)
        with self.assertRaisesRegex(ValueError, 'count table'):
            writer.expectations(self.batch)

    def test_sample_not_A_rejected(self):
        sample = writer.load_json(self.batch['sample']['path'])
        sample['anchors'][0]['eligible_vehicle_track_ids_json'] = '["other", "track-b"]'
        self.batch['sample'] = jsonput(self.root / 'sample.json', sample)
        with self.assertRaisesRegex(ValueError, 'differ from frozen A'):
            writer.expectations(self.batch)

    def test_missing_duplicate_equal_total_replacement_unknown(self):
        original = writer.load_json(self.batch['target_artifact']['path'])
        cases = [original['records'][:-1], original['records'] + [original['records'][0]],
                 [original['records'][0], {'scenario_id': 'start-1', 'center_objects_id': 'replaced'}],
                 [original['records'][0], {'scenario_id': 'unknown', 'center_objects_id': 'track-b'}]]
        for records in cases:
            self.batch['target_artifact'].update(jsonput(self.root / 'records.json', {'synthetic': True, 'records': records}))
            result = checker.evaluate(batch=self.batch, synthetic=True)
            self.assertEqual(result['status'], 'FAIL')

    def test_sdc_failure_independent_of_zero_ego_training(self):
        self.scene['tracks']['ego']['state']['valid'] = [1] * 80
        manifest = writer.load_json(self.batch['scene_manifest']['path'])
        manifest['scenes'][0].update(put(Path(manifest['scenes'][0]['path']), pickle.dumps(self.scene)))
        self.batch['scene_manifest'] = jsonput(self.root / 'manifest.json', manifest)
        result = checker.evaluate(batch=self.batch, synthetic=True)
        self.assertEqual(result['expected_ego_training_targets'], 0)
        self.assertEqual(result['scene_sdc_status'], 'FAIL')
        self.assertEqual(result['status'], 'FAIL')

    def test_checker_real_subprocess_exit_codes(self):
        plan = self.root / 'check_plan.json'
        def run():
            jsonput(plan, {'mode': 'SYNTHETIC_ISOLATION', 'batches': [self.batch]})
            return subprocess.run([sys.executable, '-B', str(ROOT / 'code/corrected_target_gate.py'),
                                   '--plan', str(plan), '--plan-sha256', writer.file_sha256(plan),
                                   '--batch-id', self.batch['batch_id']], capture_output=True, text=True)
        passed = run()
        self.assertEqual(passed.returncode, 0, passed.stderr)
        self.batch['target_artifact'].update(jsonput(self.root / 'records.json', {'synthetic': True, 'records': []}))
        failed = run()
        self.assertEqual(failed.returncode, 1, failed.stderr)
        self.assertEqual(json.loads(failed.stdout)['missing_count'], 2)

    def test_sizing_single_round_and_hard_cap(self):
        spec = {'h5_bytes_per_target_limit': 1048576, 'h5_fixed_limit_bytes': 65536,
                'auxiliary_limit_bytes': 67108864, 'batch_logical_hard_limit_bytes': 2147483648}
        sized = writer.limits_for(782, spec)
        self.assertEqual(sized['reservation_bytes'], ((sized['logical_limit_bytes'] + 4095) // 4096) * 4096 + 65536)
        with self.assertRaisesRegex(ValueError, 'hard limit'):
            writer.limits_for(5000, spec)

    def test_C_authorize_logical_once_and_hold_keeps_temporary_files(self):
        calls = []
        class Client:
            def authorize_write(self, **payload):
                calls.append(('authorize_write', payload))
                return {'authorized': True}
            def hold(self, **payload):
                calls.append(('hold', payload))
                return {'state': 'HELD'}
        output = self.root / 'accounted'
        session = writer.LedgerBackedWriterSession(Client(), 'test-token', output)
        session.before_chunk(4097)
        self.assertEqual(calls[0][1]['next_write_bytes'], 73728)
        output.mkdir()
        (output / '.work').mkdir()
        (output / '.work/tmp').write_bytes(b'keep this failed temporary data')
        held = session.hold('synthetic failure')
        self.assertEqual(held['state'], 'HELD')
        self.assertGreater(calls[-1][1]['actual_written_bytes'], 0)
        self.assertTrue((output / '.work/tmp').exists())

    def test_preprocessing_fields_equal_frozen_config(self):
        config_path = ROOT / 'config/autobot_read_config.json'
        self.assertEqual(writer.file_sha256(config_path), 'c99862092c8ae3445968f6cdca3250eae4d524dc0efa6140584fb543fbdb4103')
        self.assertEqual(writer.load_json(config_path), writer.CONFIG)

    def test_file_boundary_rejects_before_growth_and_keeps_file(self):
        root = self.root / 'quota'
        root.mkdir()
        limits = {'h5_limit_bytes': 10, 'auxiliary_limit_bytes': 20,
                  'logical_limit_bytes': 30, 'reservation_bytes': 131072}
        quota = writer.Quota(root, limits)
        f = writer.BoundedFile(root / '0.h5', quota)
        try:
            f.write(b'1234567890')
            with self.assertRaisesRegex(RuntimeError, 'H5 logical ceiling'):
                f.write(b'x')
        finally:
            f.close()
        self.assertEqual((root / '0.h5').read_bytes(), b'1234567890')
        with self.assertRaises(RuntimeError):
            quota.write_new(root / 'log', b'x' * 21)
        self.assertFalse((root / 'log').exists())
        with self.assertRaises(FileExistsError):
            writer.BoundedFile(root / '0.h5', quota)

    def test_new_plan_template_fails_without_writer(self):
        plan = self.root / 'template.json'
        jsonput(plan, {'mode': 'REAL_SNAPSHOT_ISOLATION', 'replace_before_run': True,
                       'batches': [{'batch_id': 'any'}]})
        result = subprocess.run([sys.executable, '-B', str(ROOT / 'code/run_dynamic_autobot_sample.py'),
                                 '--plan', str(plan), '--plan-sha256', writer.file_sha256(plan),
                                 '--batch-id', 'any', '--reservation-token', 'synthetic-never-used'],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertFalse(json.loads(result.stdout)['writer_started'])


if __name__ == '__main__':
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(Tests)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    evidence = {'status': 'PASS' if result.wasSuccessful() else 'FAIL', 'tests': result.testsRun,
                'writer_sha256': writer.file_sha256(ROOT / 'code/run_dynamic_autobot_sample.py'),
                'checker_sha256': writer.file_sha256(ROOT / 'code/corrected_target_gate.py'),
                'failures': len(result.failures), 'errors': len(result.errors),
                'server_connected': False, 'native_h5_written': False,
                'checker_cli_subprocess_pass_and_fail': True}
    output = ROOT / 'outputs/LOCAL_TEST_RESULT.json'
    with output.open('x', encoding='utf-8') as handle:
        json.dump(evidence, handle, indent=2)
    raise SystemExit(0 if result.wasSuccessful() else 1)
