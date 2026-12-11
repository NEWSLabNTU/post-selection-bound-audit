import hashlib
import importlib.util
import io
import json
from pathlib import Path
import tarfile
import tempfile
import unittest
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('transfer', HERE/'skill_selector_transfer_v1.py')
t = importlib.util.module_from_spec(spec)
spec.loader.exec_module(t)


class TransferTests(unittest.TestCase):
    def test_reject_unsafe_paths(self):
        for name in ('../x', '/root/x', 'C:/x', 'envs/x.py',
                     'skill_future_selector_v1/../x', 'skill_future_selector_v1/x.db',
                     'skill_future_selector_v1/__pycache__/x.pyc', 'skill_future_selector_v1\\x'):
            with self.subTest(name=name), self.assertRaises(ValueError):
                t.safe_relative(name)

    def test_conflict_preserves_existing_and_creates_nothing(self):
        with tempfile.TemporaryDirectory() as d:
            base = Path(d)
            first = 'skill_future_selector_v1/new.py'
            second = 'skill_future_selector_v1/core.py'
            p = base/second
            p.parent.mkdir();p.write_bytes(b'original')
            records = {name: dict(bytes=3, sha256=hashlib.sha256(b'new').hexdigest())
                       for name in (first,second)}
            with self.assertRaises(ValueError):
                t.preflight_targets(base, records)
            self.assertEqual(p.read_bytes(), b'original')
            self.assertFalse((base/first).exists())

    def test_identical_file_is_reused(self):
        with tempfile.TemporaryDirectory() as d:
            base = Path(d);name='skill_future_selector_v1/core.py'
            p=base/name;p.parent.mkdir();p.write_bytes(b'original')
            record=dict(bytes=8,sha256=t.sha(p))
            self.assertEqual(t.preflight_targets(base,{name:record}),[])

    def fixture(self, root, corrupt=False, extra=False, symlink=False):
        name='skill_future_selector_workspace_v1/protocol.json'
        body=b'{"signature":"unchanged"}'
        manifest=dict(schema=1,kind='same_path_prepared_val100_gpu_transfer_v1',model=t.MODEL,
                      selector_protocol_signature='unchanged',unpacked_bytes=len(body),
                      files={name:dict(bytes=len(body),sha256=hashlib.sha256(body).hexdigest())})
        raw=json.dumps(manifest).encode()
        archive=root/'bundle.tar.gz'
        with tarfile.open(archive,'w:gz') as f:
            for n,b in [('transfer_manifest.json',raw),('payload/'+name,body if not corrupt else b'x'*len(body))]:
                info=tarfile.TarInfo(n);info.size=len(b);f.addfile(info,io.BytesIO(b))
            if extra:
                info=tarfile.TarInfo('payload/skill_future_selector_v1/unexpected.py')
                info.size=1;f.addfile(info,io.BytesIO(b'x'))
            if symlink:
                info=tarfile.TarInfo('payload/skill_future_selector_v1/link')
                info.type=tarfile.SYMTYPE;info.linkname='/tmp/elsewhere';f.addfile(info)
        receipt=root/'receipt.json'
        t.write(receipt,dict(archive_sha256=t.sha(archive),manifest_sha256=hashlib.sha256(raw).hexdigest(),
                            selector_protocol_signature='unchanged',files=1,unpacked_bytes=len(body)))
        return archive,receipt,name,body

    def deploy(self, base, archive, receipt):
        with patch.object(t,'BASE',base),patch.object(t,'PREPARED',base/'skill_future_selector_workspace_v1'), \
             patch.object(t,'RECEIVED',base/'skill_selector_transfer_received_v1'), \
             patch.object(t,'bound_inputs',return_value=({'signature':'unchanged'}, {}, {})):
            t.deploy_bundle(archive,receipt)

    def test_archive_hash_mismatch_rejected_before_write(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);archive,receipt,name,_=self.fixture(root)
            archive.write_bytes(b'broken');base=root/'target';base.mkdir()
            with self.assertRaises(ValueError):self.deploy(base,archive,receipt)
            self.assertEqual(list(base.iterdir()),[])

    def test_payload_hash_mismatch_rejected_before_write(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);archive,receipt,name,_=self.fixture(root,corrupt=True)
            base=root/'target';base.mkdir()
            with self.assertRaises(ValueError):self.deploy(base,archive,receipt)
            self.assertEqual(list(base.iterdir()),[])

    def test_extra_member_rejected_before_write(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);archive,receipt,_,_=self.fixture(root,extra=True)
            base=root/'target';base.mkdir()
            with self.assertRaises(ValueError):self.deploy(base,archive,receipt)
            self.assertEqual(list(base.iterdir()),[])

    def test_archive_symlink_rejected_before_write(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);archive,receipt,_,_=self.fixture(root,symlink=True)
            base=root/'target';base.mkdir()
            with self.assertRaises(ValueError):self.deploy(base,archive,receipt)
            self.assertEqual(list(base.iterdir()),[])

    def test_good_bundle_keeps_signature_and_data(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);archive,receipt,name,body=self.fixture(root)
            base=root/'target';base.mkdir();self.deploy(base,archive,receipt)
            self.assertEqual((base/name).read_bytes(),body)
            record=t.read(base/'skill_selector_transfer_received_v1/deployment.json')
            self.assertEqual(record['selector_protocol_signature'],'unchanged')
            self.assertFalse(record['original_protocol_changed'])


if __name__ == '__main__':
    unittest.main()
