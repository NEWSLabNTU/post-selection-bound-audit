import hashlib
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import stat_parent_shards_v2 as target


def write(path, data):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_bytes(data)


class GenericStatTests(unittest.TestCase):
    def prepare(self, root):
        data_root = os.path.realpath(os.path.join(root, "dataset"))
        work_root = os.path.realpath(os.path.join(root, "work"))
        os.makedirs(work_root)
        parents = []
        for parent, archive, role, city, sizes in (
                ("2021.01.01.00.00.00_veh-01", "train_a", "D0", "boston", (11, 13)),
                ("2021.01.02.00.00.00_veh-02", "train_b", "A", "singapore", (17,))):
            rows = []
            for index, size in enumerate(sizes):
                path = os.path.join(data_root, "data", "cache", archive,
                                    "%s_%05d_%05d.db" % (parent, index, index + 1))
                write(path, bytes([index + 1]) * size)
                rows.append({"path": path, "expected_size_bytes": size})
            parents.append({"role": role, "parent_log": parent, "archive": archive, "city": city,
                            "expected_shard_count": len(rows),
                            "expected_total_size_bytes": sum(sizes), "db_files": rows})
        maps = []
        for location, version, size in (("sg-one-north", "9.17", 19), ("us-ma-boston", "9.12", 23)):
            path = os.path.join(work_root, "maps", location, version, "map.gpkg")
            write(path, b"m" * size)
            maps.append({"location": location, "version": version, "path": path,
                         "expected_size_bytes": size, "approved_sha256": "a" * 64})
        maps.sort(key=lambda row: row["location"])
        request = {"schema": "skillformer_parent_shard_stat_request_v2",
                   "contract_id": target.CONTRACT, "parents": parents, "map_files": maps}
        request_path = os.path.join(work_root, "request.json")
        Path(request_path).write_bytes(target.canonical(request))
        request_sha = hashlib.sha256(Path(request_path).read_bytes()).hexdigest()
        return data_root, work_root, request_path, request_sha, request

    def test_multiple_parents_and_maps_are_stat_only(self):
        with tempfile.TemporaryDirectory() as root:
            data_root, work_root, path, sha, request = self.prepare(root)
            with mock.patch("builtins.open", side_effect=AssertionError("content open attempted")):
                report = target.collect(request, data_root, work_root)
            self.assertEqual(report["db_file_count"], 3)
            self.assertEqual(report["db_total_size_bytes"], 41)
            self.assertFalse(report["data_opened"])
            self.assertFalse(report["map_content_opened"])
            self.assertFalse(report["directory_listed"])
            report = target.run(path, sha, data_root, work_root)
            self.assertEqual(report["request_sha256"], sha)
            self.assertEqual([row["role"] for row in report["parents"]], ["D0", "A"])

    def test_b_and_unsorted_or_incomplete_scope_refuse(self):
        with tempfile.TemporaryDirectory() as root:
            data_root, work_root, _, _, request = self.prepare(root)
            bad = json.loads(json.dumps(request))
            bad["parents"][0]["role"] = "B"
            with self.assertRaisesRegex(target.Refused, "invalid or B"):
                target.collect(bad, data_root, work_root)
            bad = json.loads(json.dumps(request))
            bad["parents"][0]["expected_shard_count"] += 1
            with self.assertRaisesRegex(target.Refused, "shard count"):
                target.collect(bad, data_root, work_root)
            bad = json.loads(json.dumps(request))
            bad["parents"].reverse()
            with self.assertRaisesRegex(target.Refused, "sorted"):
                target.collect(bad, data_root, work_root)

    def test_size_symlink_and_request_hash_refuse(self):
        with tempfile.TemporaryDirectory() as root:
            data_root, work_root, path, sha, request = self.prepare(root)
            request["parents"][0]["db_files"][0]["expected_size_bytes"] += 1
            request["parents"][0]["expected_total_size_bytes"] += 1
            with self.assertRaisesRegex(target.Refused, "size differs"):
                target.collect(request, data_root, work_root)
            with self.assertRaisesRegex(target.Refused, "SHA-256 differs"):
                target.run(path, "b" * 64, data_root, work_root)
            original = request["parents"][1]["db_files"][0]["path"]
            link = original + ".link.db"
            os.symlink(original, link)
            request["parents"][1]["db_files"][0]["path"] = link
            with self.assertRaises(target.Refused):
                target.collect(request, data_root, work_root)


if __name__ == "__main__":
    unittest.main()
