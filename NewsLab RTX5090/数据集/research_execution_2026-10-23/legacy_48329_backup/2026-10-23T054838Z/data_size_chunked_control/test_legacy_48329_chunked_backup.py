import hashlib
import io
import tarfile
import tempfile
import unittest
from pathlib import Path

import legacy_48329_chunked_backup as backup


class ChunkSafety(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.original = backup.CONTROL, backup.DEST
        backup.CONTROL, backup.DEST = self.root / "control", self.root / "dest"

    def tearDown(self):
        backup.CONTROL, backup.DEST = self.original
        self.temp.cleanup()

    def archive(self, name, content):
        p = self.root / "test.tar"
        with tarfile.open(p, "w") as t:
            info = tarfile.TarInfo(name); info.size = len(content)
            t.addfile(info, io.BytesIO(content))
        return p

    def test_verified_payload_publishes(self):
        data = b"synthetic backup fixture"
        e = dict(path="nested/item.txt", size=len(data), sha256=hashlib.sha256(data).hexdigest())
        backup.verify_and_publish(self.archive(e["path"], data), [e], "test")
        self.assertEqual((backup.DEST / e["path"]).read_bytes(), data)

    def test_corrupt_payload_does_not_publish(self):
        e = dict(path="item.txt", size=3, sha256=hashlib.sha256(b"abc").hexdigest())
        with self.assertRaises(ValueError):
            backup.verify_and_publish(self.archive("item.txt", b"xyz"), [e], "test")
        self.assertFalse((backup.DEST / "item.txt").exists())

    def test_traversal_rejected(self):
        e = dict(path="item.txt", size=3, sha256=hashlib.sha256(b"abc").hexdigest())
        with self.assertRaises(ValueError):
            backup.verify_and_publish(self.archive("../escaped.txt", b"abc"), [e], "test")
        self.assertFalse((self.root / "escaped.txt").exists())

    def test_chunk_membership_and_count(self):
        entries = [dict(path=str(i), size=1, sha256="0" * 64) for i in range(2001)]
        chunks = backup.group_chunks(entries)
        self.assertEqual([len(x) for x in chunks], [1000, 1000, 1])
        self.assertEqual([e for c in chunks for e in c], entries)


if __name__ == "__main__": unittest.main()
