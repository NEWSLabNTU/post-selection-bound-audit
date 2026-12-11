"""Exercise real CPU preparation/verification with signed staged numeric inputs."""
import copy
from contextlib import redirect_stdout
import io
from pathlib import Path
from types import SimpleNamespace
import tempfile
import unittest
from unittest.mock import patch

import numpy as np

from controlled_seed_training_v1_1 import protocol
from controlled_seed_training_v1_1.common import array_record, checked, digest, load, save, sha, signed


class PrepareEndToEndTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.samples = self.base / 'numeric_samples'
        self.samples.mkdir()
        self.native = self.base / 'native_source'
        self.native.mkdir()
        (self.native / 'source.py').write_text('FROZEN_SOURCE = True\n', encoding='utf-8')
        (self.native / 'vae.pth').write_bytes(b'fixed fixture VAE bytes; no Torch deserialization')
        (self.native / 'z_stats.pt').write_bytes(b'fixed fixture z statistics bytes')
        self.binding = {
            'project': str(self.native.resolve()),
            'code_sha256': {'source.py': sha(self.native / 'source.py')},
            'vae': str(self.native / 'vae.pth'),
            'vae_sha256': sha(self.native / 'vae.pth'),
            'z_stats': str(self.native / 'z_stats.pt'),
            'z_stats_sha256': sha(self.native / 'z_stats.pt'),
            'models_config_sha256': digest({'fixture': 'native source binding'}),
        }
        self.reference_path = Path(protocol.__file__).with_name('reference.json')
        self.reference = copy.deepcopy(load(self.reference_path))
        self.cache_path = '/fixture/explicitly_selected_training_cache.pkl'
        self.cache_sha256 = digest({'fixture_cache': '1195 numeric rows'})
        template = self.samples / 'source_snapshot' / 'config' / 'wayformer.1.json'
        save(template, {'exp_name': 'fixture', 'use_z_norm': True})
        self.reference['template_config_sha256'] = sha(template)
        self.reference['selected_cache_sha256'] = self.cache_sha256

        groups = ['2022.01.%02d.12.%02d.00_veh-99' % (i // 60 + 1, i % 60)
                  for i in range(100)]
        self.panel_path = self.base / 'confirmation_panel' / 'panel.json'
        self.panel = signed({'entries': [{'group': p} for p in groups]})
        save(self.panel_path, self.panel)
        self.exclusions = signed({'panel_signature': self.panel['signature'],
                                  'excluded_parents': sorted(groups)})
        self.reference['confirmation_panel_signature'] = self.panel['signature']
        self.reference['exclusion_contract_signature'] = self.exclusions['signature']

        rows = []
        sample_dir = self.samples / 'samples'
        sample_dir.mkdir()
        for parent, count in self.reference['parent_sample_counts'].items():
            for _ in range(count):
                index = len(rows)
                # Small map payloads retain real shape contracts. Exactly 997 rows
                # exercise the explicit 20 -> 19 prefix transform; remaining rows
                # are under budget, with no synthetic padding.
                agents_count = 20 if index < 997 else 4
                values = {
                    'agents': np.full((agents_count, 20, 9), index / 1000., dtype=np.float32),
                    'matrix': np.full((1, 20, 32), index / 100., dtype=np.float32),
                    'labels': np.full((30, 3), index / 10., dtype=np.float32),
                }
                relative = 'samples/%06d.npz' % index
                path = self.samples / relative
                np.savez_compressed(path, **values)
                rows.append({
                    'index': index,
                    'sample_id': digest({'fixture_index': index, 'parent': parent}),
                    'scenario_token': '%016x' % index,
                    'iteration': None,
                    'timestamp_us': None,
                    'parent': parent,
                    'arrays': {key: array_record(value) for key, value in values.items()},
                    'sample_file': relative,
                    'sample_file_sha256': sha(path),
                })
        self.assertEqual(len(rows), 1195)
        audited_rows = [{key: value for key, value in row.items()
                         if key not in ('sample_file', 'sample_file_sha256')} for row in rows]
        audit = signed({'caches': [{'sha256': self.cache_sha256, 'path': self.cache_path,
                                   'portable_samples_ready': True, 'rows': audited_rows}]})
        save(self.samples / 'audit.json', audit)
        self.reference['audit_signature'] = audit['signature']
        save(self.samples / 'samples.json', signed({'cache_path': self.cache_path,
                                                   'cache_sha256': self.cache_sha256,
                                                   'samples': rows}))
        self.rebind_package(audit['signature'])
        self.args = SimpleNamespace(samples=str(self.samples), models=str(self.base / 'models.json'),
                                    panel=str(self.panel_path), output=str(self.base / 'prepared'))

    def rebind_package(self, audit_signature):
        """Create real signature chains, including an adversarial valid re-sign."""
        filehashes = {path.relative_to(self.samples).as_posix(): sha(path)
                      for path in self.samples.rglob('*') if path.is_file()
                      and path.name not in ('package_manifest.json', 'verification.json')}
        package = signed({'protocol': 'controlled_seed_mini_numeric_assets_v1',
                          'audit_signature': audit_signature, 'filehashes': filehashes,
                          'exclusion_contract': self.exclusions})
        save(self.samples / 'package_manifest.json', package)
        verification = signed({'manifest_signature': package['signature'], 'verified_samples': 1195,
                               'verified_mini_parents': 42, 'confirmation_parent_overlap': 0})
        save(self.samples / 'verification.json', verification)

    def fixture_load(self, path):
        # Only the package's frozen reference is substituted. Every staged JSON,
        # input file hash, signed manifest and numeric NPZ is read by real code.
        if Path(path).resolve() == self.reference_path.resolve():
            return self.reference
        return load(path)

    def patches(self):
        return (patch.object(protocol, 'load', side_effect=self.fixture_load),
                patch.object(protocol, 'source_binding', return_value=copy.deepcopy(self.binding)))

    def test_prepare_verify_exact_counts_transform_and_changed_sample_rejection(self):
        reference_patch, binding_patch = self.patches()
        with reference_patch, binding_patch, redirect_stdout(io.StringIO()):
            protocol.prepare(self.args)
            contract, manifest, data = protocol.verify_prepared(self.args.output)
            self.assertEqual(manifest['counts'], {'train': 888, 'dev': 307})
            self.assertEqual({key: len(value) for key, value in data.items()}, {'train': 888, 'dev': 307})
            self.assertEqual(len(manifest['parent_roles']['train']), 33)
            self.assertEqual(len(manifest['parent_roles']['dev']), 9)
            self.assertFalse(set(manifest['parent_roles']['train']) & set(manifest['parent_roles']['dev']))
            self.assertEqual(sum(row['clipped_agent_rows'] > 0 for row in manifest['samples']), 997)
            self.assertEqual(contract['training']['total_updates'], 3920)
            self.assertEqual(contract['seeds'], [20261003, 20261004])
            self.assertFalse(contract['GPU_training_started'])
            checked(contract)
            checked(manifest)
            for role, values in data.items():
                self.assertTrue(all(sample['agents'].shape[0] in (4, 19) for sample in values))
                self.assertTrue(all('labels' in sample and 'token' in sample for sample in values))
            for row in manifest['samples']:
                for key in ('matrix', 'labels'):
                    self.assertEqual(row['arrays'][key], row['transformed_arrays'][key])
                self.assertIsNone(row['iteration'])
                self.assertIsNone(row['timestamp_us'])
            # A numeric change in a staged sample must invalidate later training
            # verification, even though the prepared JSON remains untouched.
            row = manifest['samples'][0]
            path = self.samples / row['sample_file']
            with np.load(path, allow_pickle=False) as archive:
                changed = {key: archive[key].copy() for key in archive.files}
            changed['labels'][0, 0] += 1.
            np.savez_compressed(path, **changed)
            with self.assertRaisesRegex(ValueError, 'Sample file changed'):
                protocol.verify_prepared(self.args.output)

    def test_valid_resigned_sample_metadata_cannot_override_bound_audit(self):
        samples = checked(load(self.samples / 'samples.json'))
        unsigned = {key: value for key, value in samples.items() if key != 'signature'}
        unsigned['samples'][0]['scenario_token'] = 'ffffffffffffffff'
        save(self.samples / 'samples.json', signed(unsigned))
        # Re-sign package/verification around the edited samples JSON, while the
        # local audit remains the unchanged reference-bound ground truth.
        self.rebind_package(self.reference['audit_signature'])
        reference_patch, binding_patch = self.patches()
        with reference_patch, binding_patch, redirect_stdout(io.StringIO()):
            with self.assertRaisesRegex(ValueError, 'Sample records differ from the bound local audit'):
                protocol.prepare(self.args)
        self.assertFalse(Path(self.args.output).exists())

    def test_prepared_native_source_change_rejected(self):
        reference_patch, binding_patch = self.patches()
        with reference_patch, binding_patch, redirect_stdout(io.StringIO()):
            protocol.prepare(self.args)
            (self.native / 'source.py').write_text('FROZEN_SOURCE = False\n', encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'Native source changed'):
                protocol.verify_prepared(self.args.output)


if __name__ == '__main__':
    unittest.main()
