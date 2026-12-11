import json
from pathlib import Path
import sqlite3
import stat
import tempfile
from types import SimpleNamespace as Args
import unittest
from unittest.mock import patch
import zipfile

from confirmation_experiment_v1 import data


def make_db(path, logfile, count=3):
    db = sqlite3.connect(path)
    db.executescript("""CREATE TABLE log(token BLOB,logfile TEXT,location TEXT,map_version TEXT);
        CREATE TABLE lidar_pc(token BLOB,timestamp INTEGER);
        CREATE TABLE scenario_tag(lidar_pc_token BLOB,type TEXT);""")
    db.execute("INSERT INTO log VALUES(?,?,?,?)", (bytes.fromhex("1111111111111111"), logfile, "us-nv-las-vegas", "v1"))
    for number in range(1, count + 1):
        token = bytes.fromhex("%016x" % number)
        db.execute("INSERT INTO lidar_pc VALUES(?,?)", (token, number * 1000000))
        db.execute("INSERT INTO scenario_tag VALUES(?,?)", (token, "starting_left_turn"))
        db.execute("INSERT INTO scenario_tag VALUES(?,?)", (token, "starting_right_turn"))
    db.commit()
    db.close()


class DataTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def archive(self, members):
        path = self.root / "data.zip"
        with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as z:
            for name, payload in members:
                member = zipfile.ZipInfo(name)
                # ZipInfo normalizes backslashes on Windows; deliberately keep
                # the hostile raw name to exercise Linux-server validation.
                member.filename = name
                z.writestr(member, payload)
        return path

    def test_archive_rejects_traversal_and_backslash(self):
        for name in ("../escape.db", "/absolute.db", "C:/escape.db", "safe\\escape.db"):
            path = self.archive([(name, b"x")])
            with self.assertRaises(ValueError):
                data.archive_records(path)

    def test_archive_rejects_symlink_and_duplicate(self):
        path = self.root / "link.zip"
        with zipfile.ZipFile(path, "w") as z:
            member = zipfile.ZipInfo("link.db")
            member.create_system = 3
            member.external_attr = (stat.S_IFLNK | 0o777) << 16
            z.writestr(member, b"../../x")
        with self.assertRaises(ValueError):
            data.archive_records(path)

    def test_inspection_declares_not_full_crc_verified(self):
        path = self.archive([("val/a.db", b"123"), ("readme.txt", b"four")])
        result = data.inspect_zip(Args(zip=path, output=self.root / "inspect"))
        self.assertEqual(result["database_uncompressed_bytes"], 3)
        self.assertFalse(result["full_crc_test_performed"])
        self.assertFalse(result["extraction_performed"])

    @patch.object(data.shutil, "disk_usage", return_value=Args(free=100 * data.GIB))
    def test_extract_only_dbs_resume_and_do_not_clobber(self, disk):
        path = self.archive([("val/a.db", b"database"), ("readme.txt", b"ignore")])
        args = Args(zip=path, data_root=self.root / "dbs", output=self.root / "ledger")
        state = data.extract_db(args)
        self.assertTrue(state["completed"]["val/a.db"]["zip_crc_verified"])
        self.assertEqual((args.data_root / "val/a.db").read_bytes(), b"database")
        self.assertFalse((args.data_root / "readme.txt").exists())
        again = data.extract_db(args)
        self.assertEqual(state["completed"], again["completed"])
        (args.data_root / "val/a.db").write_bytes(b"corrupt")
        with self.assertRaises(ValueError):
            data.extract_db(args)

    @patch.object(data.shutil, "disk_usage", return_value=Args(free=100 * data.GIB))
    def test_untracked_database_is_preserved(self, disk):
        path = self.archive([("a.db", b"source")])
        folder = self.root / "dbs"
        folder.mkdir()
        (folder / "a.db").write_bytes(b"already-here")
        with self.assertRaises(FileExistsError):
            data.extract_db(Args(zip=path, data_root=folder, output=self.root / "ledger"))
        self.assertEqual((folder / "a.db").read_bytes(), b"already-here")

    @patch.object(data.shutil, "disk_usage", return_value=Args(free=1))
    def test_disk_reserve_stops_before_extract(self, disk):
        path = self.archive([("a.db", b"source")])
        folder = self.root / "dbs"
        with self.assertRaises(ValueError):
            data.extract_db(Args(zip=path, data_root=folder, output=self.root / "ledger"))
        self.assertFalse((folder / "a.db").exists())

    def test_inventory_is_read_only_metadata_blind_and_parent_grouped(self):
        dbs = self.root / "dbs"
        dbs.mkdir()
        first = dbs / "a.db"
        make_db(first, "2022.01.01.12.00.00_veh-1_00001_00300", 30)
        ignored = dbs / "b.db"
        make_db(ignored, "2021.01.01.00.00.00_veh-1_00001_00300")
        audit = self.root / "audit.json"
        data.write_json(audit, dict(summary={"inspection_issues": [], "user_reported_training_scopes": {
            key: "nuplan-mini" for key in ("skillformer_v3", "skillformer_v2", "direct_wayformer", "vae")}}, known_evidence={
            "inspected_mini_recordings": ["2021.01.01.00.00.00_veh-%d" % n for n in range(1, 53)],
            "old_diagnostic_recordings": [], "observed_cache_recordings": []}))
        before = data.sha256(first)
        plan = data.inventory(Args(data_root=dbs, audit=audit, output=self.root / "plan", size=1,
                                   seed=42, max_candidates_per_recording=5))
        self.assertEqual(data.sha256(first), before)
        self.assertEqual(len(plan["groups"]), 1)
        group = plan["groups"][0]
        self.assertEqual(group["total_metadata_candidates"], 30)
        self.assertEqual(len(group["candidates"]), 5)
        expected = sorted(["%016x__0" % n for n in range(1, 31)],
                          key=lambda sid: data.order_key(42, "scene", sid))[:5]
        self.assertEqual([r["scene_id"] for r in group["candidates"]], expected)
        self.assertEqual(group["candidates"][0]["scenario_type"], "starting_left_turn")
        self.assertFalse(plan["inference_performed"])
        self.assertEqual(plan["model_seed"], 20260930)
        with self.assertRaises(FileExistsError):
            data.inventory(Args(data_root=dbs, audit=audit, output=self.root / "plan", size=1))

    def test_exclusion_requires_complete_known_mini(self):
        with self.assertRaises(ValueError):
            data.exclusion_groups(dict(summary={"inspection_issues": []}, known_evidence={}))

    def test_signed_plan_detects_mutation(self):
        path = self.root / "signed.json"
        data.write_json(path, data.signed({"size": 100}))
        self.assertEqual(data.verified(path)["size"], 100)
        value = data.read_json(path)
        value["size"] = 99
        data.write_json(path, value)
        with self.assertRaises(ValueError):
            data.verified(path)


if __name__ == "__main__":
    unittest.main()
