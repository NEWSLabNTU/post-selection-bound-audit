import hashlib
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import stat_parent_shards_v3 as target


HEADER = "role,recording_id,vehicle_day,city,pool,archive,db_shards,frames,grid_points,valid_anchors_provisional,metadata_verified\n"


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write(path, data):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_bytes(data)


def frozen_line(role, parent, city, archive, shards):
    return "%s,%s,2021.01.01_veh-01,%s,reservoir,%s,%d,1000,50,40,True\n" % (
        role, parent, city, archive, shards)


class GenericStatV3Tests(unittest.TestCase):
    def prepare(self, root):
        data_root = os.path.realpath(os.path.join(root, "dataset"))
        work_root = os.path.realpath(os.path.join(root, "work"))
        os.makedirs(work_root)
        definitions = (
            ("2021.01.01.00.00.00_veh-01", "train_a", "D0", "boston", (11, 13)),
            ("2021.01.02.00.00.00_veh-02", "train_b", "A", "singapore", (17,)),
        )
        parents, csv_rows = [], []
        for parent, archive, role, city, sizes in definitions:
            rows = []
            for index, size in enumerate(sizes):
                path = os.path.join(data_root, "data", "cache", archive,
                                    "%s_%05d_%05d.db" % (parent, index, index + 1))
                write(path, bytes([index + 1]) * size)
                rows.append({"path": path, "expected_size_bytes": size})
            parents.append({"role": role, "parent_log": parent, "archive": archive, "city": city,
                            "expected_shard_count": len(rows),
                            "expected_total_size_bytes": sum(sizes), "db_files": rows})
            csv_rows.append(frozen_line(role, parent, city, archive, len(rows)))
        parents_csv = os.path.join(work_root, "controls", "parents.csv")
        write(parents_csv, (HEADER + "".join(csv_rows)).encode("utf-8"))
        parents_pin = {"path": parents_csv, "sha256": sha(parents_csv)}
        maps = []
        for location, version, size in (("sg-one-north", "9.17", 19), ("us-ma-boston", "9.12", 23)):
            path = os.path.join(work_root, "maps", location, version, "map.gpkg")
            write(path, b"m" * size)
            maps.append({"location": location, "version": version, "path": path,
                         "expected_size_bytes": size, "approved_sha256": "a" * 64})
        maps.sort(key=lambda row: row["location"])
        request = {"schema": "skillformer_parent_shard_stat_request_v3",
                   "contract_id": target.CONTRACT, "parents_csv": parents_pin,
                   "parents": parents, "map_files": maps}
        request_path = os.path.join(work_root, "request.json")
        Path(request_path).write_bytes(target.canonical(request))
        return data_root, work_root, request_path, sha(request_path), request

    def rewrite_csv(self, request, text):
        path = request["parents_csv"]["path"]
        Path(path).write_bytes(text.encode("utf-8"))
        request["parents_csv"]["sha256"] = sha(path)

    def test_frozen_parents_and_maps_are_stat_only(self):
        with tempfile.TemporaryDirectory() as root:
            data_root, work_root, path, request_sha, request = self.prepare(root)
            report = target.collect(request, data_root, work_root)
            self.assertEqual(report["db_file_count"], 3)
            self.assertEqual(report["db_total_size_bytes"], 41)
            self.assertEqual(report["parents_csv"], request["parents_csv"])
            self.assertFalse(report["data_opened"])
            self.assertFalse(report["map_content_opened"])
            self.assertFalse(report["directory_listed"])
            self.assertEqual(target.run(path, request_sha, data_root, work_root)["request_sha256"], request_sha)

    def test_role_archive_city_and_shard_count_refuse_before_stat(self):
        with tempfile.TemporaryDirectory() as root:
            data_root, work_root, _, _, request = self.prepare(root)
            mutations = (
                (lambda value: value["parents"][0].__setitem__("role", "V0"), "role differs"),
                (lambda value: value["parents"][0].__setitem__("archive", "train_wrong"), "archive differs"),
                (lambda value: value["parents"][0].__setitem__("city", "pittsburgh"), "city differs"),
                (lambda value: value["parents"][0].__setitem__("expected_shard_count", 3), "shard count"),
            )
            for mutate, pattern in mutations:
                bad = json.loads(json.dumps(request))
                mutate(bad)
                with mock.patch.object(target, "identity", side_effect=AssertionError("file stat reached")):
                    with self.assertRaisesRegex(target.Refused, pattern):
                        target.collect(bad, data_root, work_root)

    def test_b_and_outside_parent_refuse_before_stat(self):
        with tempfile.TemporaryDirectory() as root:
            data_root, work_root, _, _, request = self.prepare(root)
            bad = json.loads(json.dumps(request))
            bad["parents"][0]["role"] = "B"
            with mock.patch.object(target, "identity", side_effect=AssertionError("file stat reached")):
                with self.assertRaisesRegex(target.Refused, "invalid or B"):
                    target.collect(bad, data_root, work_root)
            bad = json.loads(json.dumps(request))
            bad["parents"][0]["parent_log"] = "2020.01.03.00.00.00_veh-03"
            with mock.patch.object(target, "identity", side_effect=AssertionError("file stat reached")):
                with self.assertRaisesRegex(target.Refused, "outside frozen"):
                    target.collect(bad, data_root, work_root)

    def test_parents_sha_and_file_identity_refuse(self):
        with tempfile.TemporaryDirectory() as root:
            data_root, work_root, path, _, request = self.prepare(root)
            request["parents_csv"]["sha256"] = "f" * 64
            with mock.patch.object(target, "identity", side_effect=AssertionError("file stat reached")):
                with self.assertRaisesRegex(target.Refused, "parents.csv SHA"):
                    target.collect(request, data_root, work_root)
            second_root = os.path.join(root, "second")
            request = self.prepare(second_root)[4]
            request["parents"][0]["db_files"][0]["expected_size_bytes"] += 1
            request["parents"][0]["expected_total_size_bytes"] += 1
            with self.assertRaisesRegex(target.Refused, "size differs"):
                target.collect(request, os.path.realpath(os.path.join(second_root, "dataset")),
                               os.path.realpath(os.path.join(second_root, "work")))
            with self.assertRaisesRegex(target.Refused, "request SHA-256 differs"):
                target.run(path, "b" * 64, data_root, work_root)


if __name__ == "__main__":
    unittest.main()
