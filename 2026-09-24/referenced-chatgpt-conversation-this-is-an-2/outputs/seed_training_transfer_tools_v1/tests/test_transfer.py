import io
import json
from pathlib import Path
import tempfile
import tarfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import seed_training_transfer_v1 as transfer
from controlled_seed_training_v1.common import checked, load, save, sha, signed


class TransferTests(unittest.TestCase):
    def test_archive_rejects_escape_and_symlink(self):
        for name, kind in [('../escape', tarfile.REGTYPE), ('absolute/link', tarfile.SYMTYPE)]:
            stream = io.BytesIO()
            with tarfile.open(fileobj=stream, mode='w') as archive:
                item = tarfile.TarInfo(name)
                item.type = kind
                archive.addfile(item, io.BytesIO())
            stream.seek(0)
            with tarfile.open(fileobj=stream, mode='r') as archive:
                with self.assertRaises(ValueError):
                    transfer.safe_members(archive)

    def test_selected_assets_exclude_maps_and_old_checkpoints(self):
        vae, stats = 'projects/skillformer/vae.pth', 'projects/skillformer/z.pt'
        for name in ['nuplan-devkit/setup.py', 'projects/skillformer/Wayformer/model.py', vae, stats]:
            self.assertTrue(transfer.selected_asset(name, vae, stats))
        for name in ['maps/map.sqlite', 'projects/direct_wayformer/model.py',
                     'projects/skillformer/output/old.ckpt']:
            self.assertFalse(transfer.selected_asset(name, vae, stats))

    def test_lightweight_package_signature_chain_and_omissions(self):
        with tempfile.TemporaryDirectory() as temp:
            base = Path(temp)
            source = base / 'export' / 'portable'
            source.mkdir(parents=True)
            contents = {'projects/skillformer/Wayformer/model.py': b'frozen source',
                        'projects/skillformer/vae.pth': b'vae', 'projects/skillformer/z.pt': b'z',
                        'nuplan-devkit/setup.py': b'sdk', 'nuplan-devkit/nuplan/__init__.py': b'',
                        'maps/map.sqlite': b'map not used in numeric training',
                        'projects/skillformer/output/old.ckpt': b'not predictor initialization'}
            for name, data in contents.items():
                path = source / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)
            hashes = {name: sha(source / name) for name in contents}
            v3 = {'spec': {'id': 'skillformer_v3'},
                  'sourcefingerprints': {'Wayformer/model.py': hashes['projects/skillformer/Wayformer/model.py']},
                  'vae_rel': 'projects/skillformer/vae.pth', 'z_stats_source_rel': 'projects/skillformer/z.pt'}
            manifest = signed({'models': [v3], 'filehashes': hashes})
            save(source / 'asset_manifest.json', manifest)
            panel = signed({'entries': [{'group': 'fixture'}]})
            models = signed({'models': []})
            samples_meta = signed({'audit_signature': 'fixture_audit', 'sample_count': 1195})
            archives = base / 'archives'
            archives.mkdir()

            def make_archive(name, records):
                path = archives / name
                with tarfile.open(path, 'w:gz') as tar:
                    for key, value in records.items():
                        data = json.dumps(value).encode()
                        item = tarfile.TarInfo(key)
                        item.size = len(data)
                        tar.addfile(item, io.BytesIO(data))
                return path

            samples = make_archive('mini.tar.gz', {'package_manifest.json': samples_meta})
            results = make_archive('results.tar.gz', {'panel/panel.json': panel, 'models.json': models})
            reference = {'skillformer_v3_source_sha256': v3['sourcefingerprints'],
                         'frozen_vae_sha256': hashes[v3['vae_rel']],
                         'frozen_z_stats_sha256': hashes[v3['z_stats_source_rel']],
                         'audit_signature': 'fixture_audit', 'confirmation_panel_signature': panel['signature']}
            original_load = transfer.load

            def fixture_load(path):
                return reference if Path(path).name == 'reference.json' else original_load(path)

            args = SimpleNamespace(assets=str(source), samples=str(samples), results=str(results),
                                   output=str(base / 'delivery'))
            with patch.object(transfer, 'ASSET_SIGNATURE', manifest['signature']), \
                    patch.object(transfer, 'RESULT_SHA256', sha(results)), \
                    patch.object(transfer, 'load', side_effect=fixture_load):
                transfer.local_package(args)
            delivery = Path(args.output)
            receipt = checked(load(delivery / 'transfer_receipt.json'))
            self.assertEqual(sha(delivery / 'training_transfer.tar.gz'), receipt['archive_sha256'])
            with tarfile.open(delivery / 'training_transfer.tar.gz', 'r:gz') as archive:
                names = {x.name for x in transfer.safe_members(archive)}
                meta = checked(transfer.json_member(archive, 'transfer_manifest.json'))
                self.assertEqual(meta['signature'], receipt['manifest_signature'])
                self.assertFalse(meta['maps_included'])
                self.assertFalse(meta['old_predictor_checkpoints_included'])
                self.assertNotIn('assets/maps/map.sqlite', names)
                self.assertNotIn('assets/projects/skillformer/output/old.ckpt', names)
                self.assertIn('assets/' + v3['vae_rel'], names)
                self.assertIn('archives/mini_training_samples.tar.gz', names)
                for name, fingerprint in meta['filehashes'].items():
                    import hashlib
                    self.assertEqual(hashlib.sha256(archive.extractfile(name).read()).hexdigest(), fingerprint)


if __name__ == '__main__':
    unittest.main()
