import builtins
import os
import tempfile
import unittest
from unittest import mock

import stat_first_d0_shards_v1 as target


class ShardStatTests(unittest.TestCase):
    def fixture(self, root):
        parent, archive = target.PARENT, target.ARCHIVE
        directory = os.path.join(root, archive)
        os.makedirs(directory)
        shards = []
        for index, suffix in enumerate(("00016_00095", "00106_00508", "00519_01041", "01052_01259")):
            path = os.path.join(directory, "%s_%s.db" % (parent, suffix))
            with open(path, "wb") as handle:
                handle.write(bytes([index + 1]) * (index + 2))
            shards.append(path)
        return tuple(shards), parent, archive

    def test_collect_uses_metadata_only_and_sums_exactly(self):
        with tempfile.TemporaryDirectory() as root:
            shards, parent, archive = self.fixture(root)
            with mock.patch.object(builtins, "open", side_effect=AssertionError("file content opened")):
                report = target.collect(shards, root, parent, archive, "D0")
            self.assertEqual(report["shard_count"], 4)
            self.assertEqual(report["total_size_bytes"], 2 + 3 + 4 + 5)
            self.assertFalse(report["data_opened"])
            self.assertFalse(report["directory_listed"])

    def test_wrong_parent_or_count_refused(self):
        with tempfile.TemporaryDirectory() as root:
            shards, parent, archive = self.fixture(root)
            with self.assertRaises(target.Refused):
                target.collect(shards[:3], root, parent, archive, "D0")
            wrong = list(shards)
            wrong[0] = wrong[0].replace(parent, "2021.01.01.00.00.00_veh-01")
            with self.assertRaises(target.Refused):
                target.collect(tuple(wrong), root, parent, archive, "D0")

    @unittest.skipUnless(hasattr(os, "symlink"), "symlink unavailable")
    def test_symlink_refused(self):
        with tempfile.TemporaryDirectory() as root:
            shards, parent, archive = self.fixture(root)
            original = shards[0]
            linked = original + ".link.db"
            try:
                os.symlink(original, linked)
            except OSError as exc:
                self.skipTest(str(exc))
            altered = (linked,) + shards[1:]
            with self.assertRaises(target.Refused):
                target.collect(altered, root, parent, archive, "D0")


if __name__ == "__main__":
    unittest.main()
