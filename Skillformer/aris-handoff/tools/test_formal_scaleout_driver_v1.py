from __future__ import annotations

import csv
import hashlib
import json
import os
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

import formal_extraction_ledger_v2 as ledger_v2
import formal_scaleout_driver_v1 as target


HEADER = ("role", "recording_id", "vehicle_day", "city", "pool", "archive",
          "db_shards", "frames", "grid_points", "valid_anchors_provisional",
          "metadata_verified")
P1 = "2021.09.01.01.01.01_veh-01"
P2 = "2021.09.02.02.02.02_veh-02"
P3 = "2021.09.03.03.03.03_veh-03"
NOW = datetime(2026, 10, 31, 4, 0, 0, tzinfo=timezone.utc)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def put(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(target.canonical(value))
    return {"path": str(path.resolve()), "sha256": sha(path)}


class FakeClock:
    def __init__(self, start=NOW):
        self.value = start
        self.sleeps = []

    def now(self):
        return self.value

    def sleep(self, seconds):
        self.sleeps.append(seconds)
        self.value += timedelta(seconds=seconds)


class Context:
    def __init__(self, root, parents=(P1, P2), role="D0", policy_open=True,
                 deadline_seconds=7200, mainline_seconds=10800, worker_script=None):
        self.root = Path(root)
        self.work = self.root / "work"
        self.work.mkdir()
        self.parents_path = self.work / "controls" / "parents.csv"
        self.parents_path.parent.mkdir()
        rows = [
            ("D0", P1, "2021.09.01_veh-01", "boston", "d0", "train_boston", 1, 1000, 100, 90, "True"),
            ("D0", P2, "2021.09.02_veh-02", "boston", "d0", "train_boston", 2, 2000, 200, 180, "True"),
            ("V0", P3, "2021.09.03_veh-03", "las_vegas", "v0", "train_vegas_1", 1, 1500, 150, 130, "True"),
        ]
        text = ",".join(HEADER) + "\n" + "".join(",".join(map(str, row)) + "\n" for row in rows)
        self.parents_path.write_bytes(text.encode("utf-8"))
        self.parents_pin = {"path": str(self.parents_path.resolve()), "sha256": sha(self.parents_path)}
        identities = {
            P1: {"role": "D0", "archive": "train_boston", "city": "boston",
                 "shard_count": 1, "total_size_bytes": 1000},
            P2: {"role": "D0", "archive": "train_boston", "city": "boston",
                 "shard_count": 2, "total_size_bytes": 2000},
            P3: {"role": "V0", "archive": "train_vegas_1", "city": "las_vegas",
                 "shard_count": 1, "total_size_bytes": 1500},
        }
        stat_parents = []
        for parent, item in identities.items():
            sizes = [item["total_size_bytes"]] if item["shard_count"] == 1 else [800, 1200]
            files = [{"path": str(self.work / "db" / (parent + "_%d.db" % i)),
                      "size_bytes": size, "mtime_ns": 10 + i, "ctime_ns": 20 + i,
                      "device": 1, "inode": 100 + i, "hard_links": 1,
                      "regular_file": True, "symlink": False}
                     for i, size in enumerate(sizes)]
            stat_parents.append({**item, "parent_log": parent, "db_files": files})
        self.map_rows = [
            {"path": str(self.work / "maps" / "us-ma-boston" / "9.12.1817" / "map.gpkg"),
             "size_bytes": 3000, "mtime_ns": 30, "ctime_ns": 31, "device": 1,
             "inode": 200, "hard_links": 1, "regular_file": True, "symlink": False,
             "location": "us-ma-boston", "version": "9.12.1817",
             "approved_sha256": "1" * 64, "sha256_recomputed_this_run": False},
            {"path": str(self.work / "maps" / "us-nv-las-vegas-strip" / "9.15.1915" / "map.gpkg"),
             "size_bytes": 4000, "mtime_ns": 40, "ctime_ns": 41, "device": 1,
             "inode": 201, "hard_links": 1, "regular_file": True, "symlink": False,
             "location": "us-nv-las-vegas-strip", "version": "9.15.1915",
             "approved_sha256": "2" * 64, "sha256_recomputed_this_run": False},
        ]
        stat = {"schema": "skillformer_parent_shard_stat_report_v3",
                "contract_id": target.CONTRACT, "parents_csv": self.parents_pin,
                "parents": sorted(stat_parents, key=lambda row: row["parent_log"]),
                "map_files": self.map_rows, "db_file_count": 4,
                "db_total_size_bytes": 4500, "data_opened": False,
                "map_content_opened": False, "directory_listed": False,
                "scope": "synthetic metadata-only", "request_sha256": "3" * 64,
                "script_sha256": "4" * 64}
        self.stat_pin = put(self.work / "evidence" / "stat.json", stat)
        map_reports = {}
        for city, location, version, size, parent in (
                ("boston", "us-ma-boston", "9.12.1817", 3000, P1),
                ("las_vegas", "us-nv-las-vegas-strip", "9.15.1915", 4000, P3)):
            report = {"schema": "skillformer_server_parent_map_report_v4",
                      "contract_id": target.CONTRACT, "role": "D0", "city": city,
                      "parent_log": parent, "parents_csv": self.parents_pin,
                      "aligned_by_precommitted_rule": True,
                      "map": {"location": location, "version": version, "size_bytes": size}}
            map_reports[city] = put(self.work / "evidence" / (city + "_map.json"), report)
        jobs = []
        for index, parent in enumerate(parents, 1):
            script = worker_script or "/synthetic/worker.py"
            jobs.append({"parent_log": parent, "attempt_id": "attempt-%d" % index,
                         "request_sha256": ("a" if index == 1 else "b") * 64,
                         "policy_sha256": ("c" if index == 1 else "d") * 64,
                         "worker_argv": [sys.executable if worker_script else "/synthetic/python",
                                         "-E", "-s", "-B", str(script), "{parent_log}",
                                         "{attempt_id}", "{limits_json}", "{result_json}"]})
        self.plan = {"schema": "skillformer_scaleout_batch_plan_v1",
                     "contract_id": target.CONTRACT, "role": role,
                     "work_root": str(self.work.resolve()), "parents_csv": self.parents_pin,
                     "freeze_sha256": "e" * 64, "stat_report": self.stat_pin,
                     "map_reports": map_reports, "jobs": jobs, "gates": target.GATE_VALUES,
                     "start_deadline_utc": (NOW + timedelta(seconds=deadline_seconds)).isoformat(),
                     "next_mainline_action_utc":
                         (NOW + timedelta(seconds=mainline_seconds)).isoformat(),
                     "disk_reserve_bytes": 8 * target.GIB,
                     "created_at_utc": NOW.isoformat()}
        self.plan_pin = put(self.work / "controls" / "plan.json", self.plan)
        entry = {"batch_driver_execution_authorized": policy_open,
                 "formal_extraction_authorized": policy_open,
                 "real_data_read_authorized": policy_open,
                 "server_write_authorized": policy_open,
                 "execution_forbidden": not policy_open,
                 "approved_plan_sha256": self.plan_pin["sha256"],
                 "approved_driver_sha256": sha(target.__file__),
                 "approved_ledger_v2_sha256": sha(ledger_v2.__file__),
                 "approved_role": role, "B_access_authorized": False,
                 "mini_read_authorized": False, "installation_authorized": False,
                 "gpu_authorized": False, "loader_execution_authorized": False,
                 "model_execution_authorized": False, "scientific_analysis_authorized": False,
                 "automatic_retry_authorized": False, "automatic_cleanup_authorized": False}
        self.policy_path = self.work / "controls" / "execution_policy.json"
        self.policy_path.write_bytes(json.dumps({"batch": entry}, sort_keys=True, indent=2).encode("utf-8") + b"\n")
        self.policy_sha = sha(self.policy_path)
        self.output = self.work / "runs" / "batch_attempt1"
        self.output.parent.mkdir(parents=True)

    def run(self, clock, worker, pressure=None, disk_free=None):
        return target.run_batch(
            self.plan_pin["path"], self.plan_pin["sha256"], str(self.policy_path.resolve()),
            self.policy_sha, "batch", str(self.output.resolve()), now_fn=clock.now,
            sleep_fn=clock.sleep, pressure_fn=pressure or passing_pressure,
            disk_free_fn=disk_free or (lambda _: 1 << 50), worker_fn=worker)


def passing_pressure():
    return {"load1": 1.0, "mem_available_kib": 16 * 1024 * 1024,
            "io_some_avg60": 0.5, "io_full_avg60": 0.25}


def success_worker(clock, calls, mutate=None):
    def run(argv, stdout_path, stderr_path, timeout):
        calls.append(argv[5])
        self_active = len(calls) - len(calls) + 1
        if self_active != 1:
            raise AssertionError("unexpected concurrency")
        Path(stdout_path).write_bytes(b"")
        Path(stderr_path).write_bytes(b"")
        parent, attempt, result_path = argv[5], argv[6], Path(argv[8])
        limits = json.loads(Path(argv[7]).read_bytes())
        receipt = {"schema": "skillformer_parent_engineering_receipt_v2",
                   "status": "ENGINEERING_ACCEPTED", "role": limits["role"],
                   "parent_log": parent, "attempt_id": attempt,
                   "control_sha256": {"request": "a" * 64 if attempt == "attempt-1" else "b" * 64,
                                      "policy": "c" * 64 if attempt == "attempt-1" else "d" * 64}}
        receipt_pin = put(result_path.parent / "parent_receipt.json", receipt)
        result = {"schema": "skillformer_scaleout_worker_result_v1",
                  "contract_id": target.CONTRACT, "role": limits["role"],
                  "parent_log": parent, "attempt_id": attempt,
                  "status": "ENGINEERING_ACCEPTED", "record": receipt_pin}
        result_path.write_bytes(target.canonical(result))
        clock.sleep(1)
        if mutate is not None:
            mutate(len(calls))
        return 0, False
    return run


class ScaleoutDriverTests(unittest.TestCase):
    def test_limit_formulas_are_exact(self):
        value = target.derive_limits("D0", 100, 1000, 3000)
        self.assertEqual(value["max_records"], 108)
        self.assertEqual(value["fsize_bytes"], target.ceil_mib(target.MIB + 153600 * 108))
        self.assertEqual(value["output_cap_bytes"],
                         target.ceil_mib(2 * target.MIB + (5 * 108 * 171208 + 3) // 4))
        self.assertEqual(value["read_bytes_limit"], 1000 + 3000 + 2 * target.GIB)
        self.assertEqual(value["rchar_limit"], 4 * 4000 + 512 * target.MIB)

    def test_wrong_role_parent_refused_before_output_or_worker(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P3,), role="D0")
            clock, calls = FakeClock(), []
            with self.assertRaisesRegex(target.Refused, "outside the selected frozen role"):
                context.run(clock, success_worker(clock, calls))
            self.assertFalse(context.output.exists())
            self.assertEqual(calls, [])

    def test_sequential_success_cooling_and_ledger_v2(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root)
            clock, calls = FakeClock(), []
            result = context.run(clock, success_worker(clock, calls))
            self.assertEqual(result["status"], "COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED")
            self.assertEqual(calls, [P1, P2])
            self.assertGreaterEqual(sum(clock.sleeps), 90)
            self.assertEqual([len(row["gate_samples"]) for row in result["events"]], [2, 2])
            ledger = json.loads(Path(result["final_ledger"]["path"]).read_bytes())
            self.assertEqual(ledger["schema"], "skillformer_extraction_ledger_v2")
            self.assertEqual(ledger["revision"], 4)
            self.assertTrue(all(row["state"] == "ENGINEERING_ACCEPTED" for row in ledger["entries"]))

    def test_hard_gate_failure_stops_before_worker(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root)
            clock, calls = FakeClock(), []
            def hard_fail_pressure():
                return {"load1": 24.01, "mem_available_kib": 16 * 1024 * 1024,
                        "io_some_avg60": 0.5, "io_full_avg60": 0.25}
            result = context.run(clock, success_worker(clock, calls),
                                 pressure=hard_fail_pressure)
            self.assertEqual(result["status"], "STOPPED_HARD_GATE_FAILURE")
            self.assertEqual(calls, [])
            ledger = json.loads(Path(result["final_ledger"]["path"]).read_bytes())
            self.assertTrue(all(row["state"] == "NOT_STARTED" for row in ledger["entries"]))

    def test_disk_reserve_and_remaining_caps_stop_before_worker(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root)
            clock, calls = FakeClock(), []
            result = context.run(clock, success_worker(clock, calls), disk_free=lambda _: 8 * target.GIB)
            self.assertEqual(result["status"], "STOPPED_INSUFFICIENT_DISK")
            self.assertEqual(calls, [])

    def test_first_worker_failure_stops_batch_and_preserves_next_not_started(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root)
            clock, calls = FakeClock(), []
            def fail(argv, stdout_path, stderr_path, timeout):
                calls.append(argv[5])
                Path(stdout_path).write_bytes(b"")
                Path(stderr_path).write_bytes(b"synthetic failure\n")
                return 7, False
            result = context.run(clock, fail)
            self.assertEqual(result["status"], "STOPPED_PARENT_FAILURE")
            self.assertEqual(calls, [P1])
            ledger = json.loads(Path(result["final_ledger"]["path"]).read_bytes())
            states = {row["parent_log"]: row["state"] for row in ledger["entries"]}
            self.assertEqual(states, {P1: "FAILED_PRESERVED", P2: "NOT_STARTED"})

    def test_cutoff_prevents_any_parent_start(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, deadline_seconds=0)
            clock, calls = FakeClock(), []
            result = context.run(clock, success_worker(clock, calls))
            self.assertEqual(result["status"], "STOPPED_AT_START_CUTOFF")
            self.assertEqual(calls, [])
            ledger = json.loads(Path(result["final_ledger"]["path"]).read_bytes())
            self.assertTrue(all(row["state"] == "NOT_STARTED" for row in ledger["entries"]))

    def test_closed_policy_refuses_before_output(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, policy_open=False)
            with self.assertRaisesRegex(target.Refused, "policy switch is closed"):
                context.run(FakeClock(), lambda *args: (0, False))
            self.assertFalse(context.output.exists())

    def test_policy_change_stops_before_second_worker(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root)
            clock, calls = FakeClock(), []
            def mutate(count):
                if count == 1:
                    value = json.loads(context.policy_path.read_bytes())
                    value["batch"]["batch_driver_execution_authorized"] = False
                    context.policy_path.write_bytes(json.dumps(value, sort_keys=True, indent=2).encode() + b"\n")
            result = context.run(clock, success_worker(clock, calls, mutate))
            self.assertEqual(result["status"], "STOPPED_DRIVER_ERROR")
            self.assertEqual(calls, [P1])

    def test_real_subprocess_path_with_synthetic_worker(self):
        with tempfile.TemporaryDirectory() as root:
            worker = Path(root) / "synthetic_worker.py"
            worker.write_text(
                "import hashlib,json,pathlib,sys\n"
                "parent,attempt,limits_path,result_path=sys.argv[1:]\n"
                "limits=json.loads(pathlib.Path(limits_path).read_bytes())\n"
                "canon=lambda v:(json.dumps(v,sort_keys=True,separators=(',',':'))+'\\n').encode()\n"
                "receipt={'schema':'skillformer_parent_engineering_receipt_v2','status':'ENGINEERING_ACCEPTED','role':limits['role'],'parent_log':parent,'attempt_id':attempt,'control_sha256':{'request':'a'*64,'policy':'c'*64}}\n"
                "rp=pathlib.Path(result_path).parent/'parent_receipt.json'; raw=canon(receipt); rp.write_bytes(raw)\n"
                "pin={'path':str(rp.resolve()),'sha256':hashlib.sha256(raw).hexdigest()}\n"
                "result={'schema':'skillformer_scaleout_worker_result_v1','contract_id':'SF-OBS-BOUNDARY-20261026-v1','role':limits['role'],'parent_log':parent,'attempt_id':attempt,'status':'ENGINEERING_ACCEPTED','record':pin}\n"
                "pathlib.Path(result_path).write_bytes(canon(result))\n",
                encoding="utf-8")
            context = Context(root, parents=(P1,), worker_script=worker)
            result = context.run(FakeClock(), target.run_worker)
            self.assertEqual(result["status"], "COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED")
            attempt = next(context.output.glob("001_*"))
            self.assertEqual((attempt / "worker.stdout.bin").read_bytes(), b"")
            self.assertEqual((attempt / "worker.stderr.bin").read_bytes(), b"")


if __name__ == "__main__":
    unittest.main(verbosity=2)
