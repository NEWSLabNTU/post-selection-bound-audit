from __future__ import annotations

import base64
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest import mock

import formal_extraction_ledger_v2 as ledger_v2
import formal_scaleout_driver_v7 as target
import formal_scaleout_remote_worker_v6 as worker


HEADER = ("role", "recording_id", "vehicle_day", "city", "pool", "archive",
          "db_shards", "frames", "grid_points", "valid_anchors_provisional",
          "metadata_verified")
P1 = "2021.09.01.01.01.01_veh-01"
P2 = "2021.09.02.02.02.02_veh-02"
P3 = "2021.09.03.03.03.03_veh-03"
NOW = datetime(2026, 10, 31, 4, 0, 0, tzinfo=timezone.utc)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def put(path, value, *, indented=False):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = ((json.dumps(value, sort_keys=True, indent=2) + "\n").encode("utf-8")
           if indented else target.canonical(value))
    path.write_bytes(raw)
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


def gate_samples():
    return [
        {"at_utc": NOW.isoformat(), "load1": 1.0,
         "mem_available_kib": 16 * 1024 * 1024,
         "io_some_avg60": 0.5, "io_full_avg60": 0.25,
         "hard_pass": True, "conservative_pass": True},
        {"at_utc": (NOW + timedelta(seconds=30)).isoformat(), "load1": 1.0,
         "mem_available_kib": 16 * 1024 * 1024,
         "io_some_avg60": 0.5, "io_full_avg60": 0.25,
         "hard_pass": True, "conservative_pass": True},
    ]


def measurement(offset=-240, round_trip=1.5, age_seconds=600):
    return {"schema": "skillformer_server_clock_offset_measurement_v1",
            "contract_id": target.CONTRACT, "server_clock_offset_seconds": offset,
            "round_trip_seconds": round_trip,
            "measured_at_utc": (NOW - timedelta(seconds=age_seconds)).isoformat()}


class Context:
    def __init__(self, root, parents=(P1, P2), role="D0", policy_open=True,
                 deadline_seconds=7200, mainline_seconds=10800, ledger_parents=None):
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
        maps = [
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
                "map_files": maps, "db_file_count": 4, "db_total_size_bytes": 4500,
                "data_opened": False, "map_content_opened": False, "directory_listed": False,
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
            # Match verify_server_parent_map_v4.py's real writer.
            map_reports[city] = put(self.work / "evidence" / (city + "_map.json"),
                                    report, indented=True)
        full_role = sorted([P1, P2] if role == "D0" else [P3])
        ledger_set = sorted(ledger_parents if ledger_parents is not None else full_role)
        ledger_dir = self.work / "ledgers" / role
        ledger_dir.mkdir(parents=True)
        ledger_plan = {"schema": "skillformer_extraction_ledger_plan_v2",
                       "contract_id": target.CONTRACT, "role": role,
                       "freeze_sha256": "e" * 64,
                       "parents_sha256": self.parents_pin["sha256"],
                       "parents": ledger_set, "created_at_utc": NOW.isoformat()}
        ledger_plan_pin = put(ledger_dir / "ledger_plan.json", ledger_plan)
        self.ledger_path = ledger_dir / "ledger_revision_000000.json"
        ledger_v2.init(ledger_plan_pin["path"], ledger_plan_pin["sha256"],
                       str(self.ledger_path.resolve()))
        self.ledger_pin = {"path": str(self.ledger_path.resolve()), "sha256": sha(self.ledger_path)}
        self.ssh = Path(target.WINDOWS_SSH)
        jobs = []
        for index, parent in enumerate(parents, 1):
            jobs.append({
                "parent_log": parent, "attempt_id": "attempt-%d" % index,
                "request_sha256": ("a" if index == 1 else "b") * 64,
                "policy_sha256": ("c" if index == 1 else "d") * 64,
                "worker_argv": [str(self.ssh), "synthetic-host", "/remote/python",
                                "-E", "-s", "-B", "/remote/formal_scaleout_remote_worker_v6.py",
                                "/remote/request.json", "9" * 64,
                                "--parent-log", "{parent_log}", "--attempt-id", "{attempt_id}",
                                "--max-records", "{max_records}", "--fsize-bytes", "{fsize_bytes}",
                                "--output-cap-bytes", "{output_cap_bytes}",
                                "--read-bytes-limit", "{read_bytes_limit}",
                                "--rchar-limit", "{rchar_limit}",
                                "--shard-bytes", "{shard_bytes}", "--map-bytes", "{map_bytes}",
                                "--grid-points", "{grid_points}",
                                "--per-record-bytes", "{per_record_bytes}",
                                "--start-cutoff-utc", "{start_cutoff_utc}",
                                "--stat-report-sha256", "{stat_report_sha256}",
                                "--map-report-sha256", "{map_report_sha256}",
                                "--clock-binding-sha256", "{clock_binding_sha256}",
                                "--driver-now-utc", "{driver_now_utc}",
                                "--remaining-start-seconds", "{remaining_start_seconds}"],
            })
        self.measurement_pin = put(self.work / "evidence" / "clock.json", measurement())
        self.plan = {"schema": "skillformer_scaleout_batch_plan_v5",
                     "contract_id": target.CONTRACT, "role": role,
                     "work_root": str(self.work.resolve()), "parents_csv": self.parents_pin,
                     "freeze_sha256": "e" * 64, "stat_report": self.stat_pin,
                     "map_reports": map_reports, "role_ledger": self.ledger_pin,
                     "jobs": jobs, "gates": target.GATE_VALUES,
                     "true_start_deadline_utc": (NOW + timedelta(seconds=deadline_seconds)).isoformat(),
                     "true_next_mainline_action_utc": (NOW + timedelta(seconds=mainline_seconds)).isoformat(),
                     "mainline_time_clock_basis": "local",
                     "server_clock_offset_seconds": -240,
                     "clock_safety_margin_seconds": 300,
                     "clock_offset_measurement": self.measurement_pin,
                     "disk_reserve_bytes": 8 * target.GIB, "created_at_utc": NOW.isoformat()}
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
        self.policy_path.write_bytes(json.dumps({"batch": entry}, sort_keys=True, indent=2).encode() + b"\n")
        self.policy_sha = sha(self.policy_path)
        self.output = self.work / "runs" / "batch_attempt1"
        self.output.parent.mkdir(parents=True)

    def replan(self, name, **changes):
        """Rewrite the plan and re-approve it, leaving every other binding as it was."""
        self.plan.update(changes)
        self.plan_pin = put(self.work / "controls" / name, self.plan)
        policy = json.loads(self.policy_path.read_bytes())
        policy["batch"]["approved_plan_sha256"] = self.plan_pin["sha256"]
        self.policy_path.write_bytes(json.dumps(policy, sort_keys=True, indent=2).encode() + b"\n")
        self.policy_sha = sha(self.policy_path)

    def run(self, clock, worker):
        return target.run_batch(
            self.plan_pin["path"], self.plan_pin["sha256"], str(self.policy_path.resolve()),
            self.policy_sha, "batch", str(self.output.resolve()), now_fn=clock.now,
            sleep_fn=clock.sleep, worker_fn=worker)


def success_worker(clock, calls, mutate=None, invalid_gates=False):
    def run(argv, stdout_path, stderr_path, timeout, before_start=None):
        if before_start is not None:
            before_start()
        parent = argv[argv.index("--parent-log") + 1]
        attempt = argv[argv.index("--attempt-id") + 1]
        calls.append(parent)
        request_sha = "a" * 64 if attempt == "attempt-1" else "b" * 64
        policy_sha = "c" * 64 if attempt == "attempt-1" else "d" * 64
        receipt = {"schema": "skillformer_parent_engineering_receipt_v2",
                   "status": "ENGINEERING_ACCEPTED", "role": "D0",
                   "parent_log": parent, "attempt_id": attempt,
                   "control_sha256": {"request": request_sha, "policy": policy_sha},
                   "stderr_disposition": "EMPTY"}
        receipt_raw = target.receipt_v2.canonical(receipt)
        samples = gate_samples()
        if invalid_gates:
            samples[-1]["conservative_pass"] = False
        result = {"schema": "skillformer_scaleout_worker_result_v3",
                  "contract_id": target.CONTRACT, "role": "D0", "parent_log": parent,
                  "attempt_id": attempt, "status": "ENGINEERING_ACCEPTED",
                  "receipt_b64": base64.b64encode(receipt_raw).decode("ascii"),
                  "receipt_sha256": hashlib.sha256(receipt_raw).hexdigest(),
                  "server_gate_samples": samples,
                  "stderr_validation": {"disposition": "EMPTY", "warning_repetitions": 0,
                                        "whitelist_sha256": "f" * 64},
                  "ssh_connections": 1, "retry_performed": False,
                  "cleanup_performed": False}
        Path(stdout_path).write_bytes(target.canonical(result))
        Path(stderr_path).write_bytes(b"")
        clock.sleep(1)
        if mutate is not None:
            mutate(len(calls))
        return 0, False, None
    return run


class ScaleoutDriverV7Tests(unittest.TestCase):
    def test_runtime_is_windows_python39_with_fixed_system_ssh(self):
        self.assertEqual(sys.version_info[:2], (3, 9))
        self.assertEqual(os.name, "nt")
        self.assertEqual(target.validate_windows_runtime(), target.WINDOWS_SSH)

    def test_limit_formulas_remain_exact_and_output_cap_scales_per_parent(self):
        small = target.derive_limits("D0", 100, 1000, 3000)
        large = target.derive_limits("D0", 1000, 1000, 3000)
        self.assertEqual(small["max_records"], 108)
        self.assertEqual(small["read_bytes_limit"], 4000 + 2 * target.GIB)
        self.assertEqual(small["rchar_limit"], 4 * 4000 + 512 * target.MIB)
        self.assertGreater(large["output_cap_bytes"], small["output_cap_bytes"])

    def test_map_fixture_uses_real_indented_writer_and_is_accepted_by_sha(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,))
            raw = Path(context.plan["map_reports"]["boston"]["path"]).read_bytes()
            self.assertNotEqual(raw, target.canonical(json.loads(raw)))
            result = context.run(FakeClock(), success_worker(FakeClock(), []))
            self.assertEqual(result["status"], "COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED")

    def test_full_role_ledger_persists_across_subset_batch(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,))
            clock, calls = FakeClock(), []
            result = context.run(clock, success_worker(clock, calls))
            ledger = ledger_v2.validate_ledger_chain(result["final_ledger"]["path"],
                                                     result["final_ledger"]["sha256"])
            states = {row["parent_log"]: row["state"] for row in ledger["entries"]}
            self.assertEqual(states, {P1: "ENGINEERING_ACCEPTED", P2: "NOT_STARTED"})
            self.assertEqual(calls, [P1])

    def test_subset_ledger_is_refused_before_output(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,), ledger_parents=(P1,))
            with self.assertRaisesRegex(target.Refused, "single complete frozen-role ledger"):
                context.run(FakeClock(), lambda *args: (0, False, None))
            self.assertFalse(context.output.exists())

    def test_ledger_path_outside_work_root_is_refused_before_output(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,))
            outside = Path(root) / "outside_ledger.json"
            outside.write_bytes(context.ledger_path.read_bytes())
            context.plan["role_ledger"] = {"path": str(outside.resolve()),
                                           "sha256": sha(outside)}
            context.plan_pin = put(context.work / "controls" / "plan_outside_ledger.json",
                                   context.plan)
            policy = json.loads(context.policy_path.read_bytes())
            policy["batch"]["approved_plan_sha256"] = context.plan_pin["sha256"]
            context.policy_path.write_bytes(
                json.dumps(policy, sort_keys=True, indent=2).encode() + b"\n")
            context.policy_sha = sha(context.policy_path)
            with self.assertRaisesRegex(target.Refused, "ledger path escapes"):
                context.run(FakeClock(), lambda *args: (0, False, None))
            self.assertFalse(context.output.exists())

    def test_load_frozen_parents_path_outside_work_root_is_refused(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,))
            outside = Path(root) / "outside_parents.csv"
            outside.write_bytes(context.parents_path.read_bytes())
            context.plan["parents_csv"] = {"path": str(outside.resolve()),
                                           "sha256": sha(outside)}
            context.plan_pin = put(context.work / "controls" / "plan_outside_parents.json",
                                   context.plan)
            policy = json.loads(context.policy_path.read_bytes())
            policy["batch"]["approved_plan_sha256"] = context.plan_pin["sha256"]
            context.policy_path.write_bytes(
                json.dumps(policy, sort_keys=True, indent=2).encode() + b"\n")
            context.policy_sha = sha(context.policy_path)
            with self.assertRaisesRegex(target.Refused, "parents.csv is outside"):
                context.run(FakeClock(), lambda *args: (0, False, None))
            self.assertFalse(context.output.exists())

    def test_non_not_started_parent_is_refused_by_stale_plan(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,))
            clock = FakeClock()
            first = context.run(clock, success_worker(clock, []))
            context.plan["role_ledger"] = first["final_ledger"]
            context.output = context.work / "runs" / "batch_attempt2"
            context.plan_pin = put(context.work / "controls" / "plan2.json", context.plan)
            policy = json.loads(context.policy_path.read_bytes())
            policy["batch"]["approved_plan_sha256"] = context.plan_pin["sha256"]
            context.policy_path.write_bytes(json.dumps(policy, sort_keys=True, indent=2).encode() + b"\n")
            context.policy_sha = sha(context.policy_path)
            with self.assertRaisesRegex(target.Refused, "not NOT_STARTED"):
                context.run(clock, success_worker(clock, []))

    def test_two_parents_are_sequential_and_cool_for_sixty_seconds(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root)
            clock, calls = FakeClock(), []
            result = context.run(clock, success_worker(clock, calls))
            self.assertEqual(result["status"], "COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED")
            self.assertEqual(calls, [P1, P2])
            self.assertGreaterEqual(sum(clock.sleeps), 60)
            self.assertEqual(result["events"][1]["local_cooldown_seconds"], 60)

    def test_local_ssh_timeout_covers_gate_wait_extraction_and_margin(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,))
            clock, calls, observed = FakeClock(), [], []
            base = success_worker(clock, calls)
            def delayed_worker(argv, stdout, stderr, timeout, before_start=None):
                observed.append(timeout)
                clock.sleep(target.GATE_VALUES["max_gate_wait_seconds"])
                clock.sleep(target.GATE_VALUES["parent_timeout_seconds"])
                return base(argv, stdout, stderr, timeout, before_start)
            result = context.run(clock, delayed_worker)
            self.assertEqual(result["status"],
                             "COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED")
            self.assertEqual(observed, [target.LOCAL_SSH_TIMEOUT_SECONDS])
            self.assertEqual(target.LOCAL_SSH_TIMEOUT_SECONDS, 3000)
            self.assertGreater(target.LOCAL_SSH_TIMEOUT_SECONDS,
                               target.GATE_VALUES["max_gate_wait_seconds"]
                               + target.GATE_VALUES["parent_timeout_seconds"])

    def test_invalid_remote_gate_result_stops_batch(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,))
            clock = FakeClock()
            result = context.run(clock, success_worker(clock, [], invalid_gates=True))
            self.assertEqual(result["status"], "STOPPED_PARENT_FAILURE")
            self.assertIn("conservative gate", result["reason"])

    def test_nonempty_ssh_transport_stderr_stops_batch(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,))
            def worker(_argv, stdout, stderr, _timeout, _before_start=None):
                Path(stdout).write_bytes(b"{}\n")
                Path(stderr).write_bytes(b"unexpected ssh warning\n")
                return 0, False, None
            result = context.run(FakeClock(), worker)
            self.assertEqual(result["status"], "STOPPED_PARENT_FAILURE")
            self.assertIn("transport stderr", result["reason"])

    def test_timeout_cleanup_timeout_becomes_bounded_failure_record(self):
        class NeverWaits:
            pid = 424242
            returncode = None
            killed = False
            def wait(self, timeout):
                raise subprocess.TimeoutExpired(["ssh"], timeout)
            def poll(self):
                return None
            def kill(self):
                self.killed = True
        process = NeverWaits()
        with tempfile.TemporaryDirectory() as root:
            stdout, stderr = Path(root) / "stdout", Path(root) / "stderr"
            with mock.patch.object(target.subprocess, "Popen", return_value=process):
                code, timed_out, error = target.run_worker(
                    [target.WINDOWS_SSH, "host"], stdout, stderr, 0.01)
            self.assertIsNone(code)
            self.assertTrue(timed_out)
            self.assertTrue(process.killed)
            self.assertIn("bounded Windows kill wait", error)

    def test_default_runner_uses_shell_false_windows_ssh_without_posix_session(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,))
            captured = {}
            class Completed:
                returncode = 0
                def wait(self, timeout):
                    captured["wait_timeout"] = timeout
                    return 0
                def poll(self):
                    return 0
            def fake_popen(argv, **kwargs):
                captured["argv"] = list(argv)
                captured["kwargs"] = dict(kwargs)
                parent = argv[argv.index("--parent-log") + 1]
                attempt = argv[argv.index("--attempt-id") + 1]
                receipt = {"schema": "skillformer_parent_engineering_receipt_v2",
                           "status": "ENGINEERING_ACCEPTED", "role": "D0",
                           "parent_log": parent, "attempt_id": attempt,
                           "control_sha256": {"request": "a" * 64, "policy": "c" * 64},
                           "stderr_disposition": "EMPTY"}
                raw = target.receipt_v2.canonical(receipt)
                sample = gate_samples()[0]
                result = {"schema": "skillformer_scaleout_worker_result_v3",
                          "contract_id": target.CONTRACT, "role": "D0",
                          "parent_log": parent, "attempt_id": attempt,
                          "status": "ENGINEERING_ACCEPTED",
                          "receipt_b64": base64.b64encode(raw).decode("ascii"),
                          "receipt_sha256": hashlib.sha256(raw).hexdigest(),
                          "server_gate_samples": [sample, sample],
                          "stderr_validation": {"disposition": "EMPTY",
                                                "warning_repetitions": 0,
                                                "whitelist_sha256": "f" * 64},
                          "ssh_connections": 1, "retry_performed": False,
                          "cleanup_performed": False}
                kwargs["stdout"].write(target.canonical(result))
                return Completed()
            with mock.patch.object(target.subprocess, "Popen", side_effect=fake_popen):
                result = context.run(FakeClock(), target.run_worker)
            self.assertEqual(result["status"], "COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED")
            self.assertEqual(len(result["events"]), 1)
            self.assertEqual(captured["argv"][0], target.WINDOWS_SSH)
            self.assertIs(captured["kwargs"]["shell"], False)
            self.assertNotIn("start_new_session", captured["kwargs"])

    def test_policy_change_stops_before_second_ssh(self):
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

    def test_cutoff_formula_applies_margin_once_for_each_clock_basis(self):
        start = NOW + timedelta(hours=10)
        mainline = NOW + timedelta(hours=2)
        local = target.compute_start_cutoff(start, mainline, "local", -240)
        self.assertEqual(local, mainline - timedelta(seconds=2880 + 300))
        server = target.compute_start_cutoff(start, mainline, "server", -240)
        self.assertEqual(server, mainline + timedelta(seconds=240 - 2880 - 300))
        early = NOW + timedelta(minutes=30)
        self.assertEqual(target.compute_start_cutoff(early, mainline, "local", -240),
                         early - timedelta(seconds=300))

    def test_margin_leaves_49_minutes_on_a_server_slow_by_240_seconds(self):
        mainline = NOW + timedelta(hours=2)
        cutoff = target.compute_start_cutoff(NOW + timedelta(hours=10), mainline, "local", -240)
        self.assertEqual((mainline - cutoff).total_seconds() / 60, 53)
        # The worker compares this value on its own clock, which reads 240 s behind.
        real_time_at_server_cutoff = cutoff + timedelta(seconds=240)
        self.assertEqual((mainline - real_time_at_server_cutoff).total_seconds() / 60, 49)

    def test_driver_and_worker_compute_the_same_cutoff(self):
        for basis in ("local", "server"):
            for offset in (-300, -240, 0, 120):
                for hours in (1, 2, 5):
                    start = NOW + timedelta(hours=3)
                    mainline = NOW + timedelta(hours=hours)
                    self.assertEqual(
                        target.compute_start_cutoff(start, mainline, basis, offset),
                        worker.compute_start_cutoff(start, mainline, basis, offset))

    def test_bad_clock_fields_are_refused_before_output(self):
        cases = [
            ({"server_clock_offset_seconds": -301}, "slower than the margin"),
            ({"server_clock_offset_seconds": -240.0}, "non-integer"),
            ({"server_clock_offset_seconds": True}, "non-integer"),
            ({"server_clock_offset_seconds": None}, "non-integer"),
            ({"clock_safety_margin_seconds": 299}, "safety margin"),
            ({"mainline_time_clock_basis": "utc"}, "clock basis"),
            ({"server_clock_offset_seconds": 3601}, "implausibly fast"),
            ({"server_clock_offset_seconds": 10 ** 100}, "implausibly fast"),
        ]
        for changes, message in cases:
            with self.subTest(changes=changes), tempfile.TemporaryDirectory() as root:
                context = Context(root, parents=(P1,))
                context.replan("plan_bad_clock.json", **changes)
                with self.assertRaisesRegex(target.Refused, message):
                    context.run(FakeClock(), lambda *args: (0, False, None))
                self.assertFalse(context.output.exists())

    def test_hand_adjusted_or_missing_clock_keys_are_refused(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,))
            context.replan("plan_old_key.json", start_deadline_utc=NOW.isoformat())
            with self.assertRaisesRegex(target.Refused, "plan schema/role"):
                context.run(FakeClock(), lambda *args: (0, False, None))
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,))
            del context.plan["server_clock_offset_seconds"]
            context.replan("plan_missing_key.json")
            with self.assertRaisesRegex(target.Refused, "plan schema/role"):
                context.run(FakeClock(), lambda *args: (0, False, None))

    def test_clock_measurement_must_match_be_recent_and_have_short_round_trip(self):
        cases = [
            (measurement(offset=-120), "differs from the plan"),
            (measurement(round_trip=11), "round trip"),
            (measurement(offset=-280, round_trip=1), "error does not fit"),
            (measurement(age_seconds=86401), "stale or in the future"),
            (measurement(age_seconds=-1), "stale or in the future"),
        ]
        for value, message in cases:
            with self.subTest(message=message), tempfile.TemporaryDirectory() as root:
                context = Context(root, parents=(P1,))
                pin = put(context.work / "evidence" / "clock_bad.json", value)
                plan_offset = value["server_clock_offset_seconds"]
                if message == "differs from the plan":
                    plan_offset = -240
                context.replan("plan_bad_measure.json", clock_offset_measurement=pin,
                               server_clock_offset_seconds=plan_offset)
                with self.assertRaisesRegex(target.Refused, message):
                    context.run(FakeClock(), lambda *args: (0, False, None))
                self.assertFalse(context.output.exists())

    def test_no_parent_starts_inside_the_margin(self):
        # 2880 + 300 = 3180 s before the mainline action is the cutoff itself.
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,), mainline_seconds=3180)
            calls = []
            clock = FakeClock()
            result = context.run(clock, success_worker(clock, calls))
            self.assertEqual(result["status"], "STOPPED_AT_START_CUTOFF")
            self.assertEqual(calls, [])
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,), mainline_seconds=3181)
            calls = []
            clock = FakeClock()
            result = context.run(clock, success_worker(clock, calls))
            self.assertEqual(result["status"],
                             "COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED")
            self.assertEqual(calls, [P1])

    def test_expanded_argv_is_accepted_by_the_worker_parser(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,))
            clock, captured = FakeClock(), {}
            base = success_worker(clock, [])
            def capture(argv, stdout, stderr, timeout, before_start=None):
                captured["argv"] = list(argv)
                return base(argv, stdout, stderr, timeout, before_start)
            result = context.run(clock, capture)
            self.assertEqual(result["status"], "COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED")
        argv = captured["argv"]
        self.assertFalse([item for item in argv if item.startswith("{")])
        # Everything after the worker path, unchanged: no argument is added by the test.
        remote = argv[argv.index("/remote/formal_scaleout_remote_worker_v6.py") + 1:]
        seen = {}
        def fake_run(request, request_sha, supplied, **kwargs):
            seen.update(supplied=supplied, **kwargs)
            return {}
        with mock.patch.object(worker, "run", side_effect=fake_run), \
                mock.patch.object(worker, "canonical", return_value=b""), \
                mock.patch.object(worker, "sys", wraps=sys) as fake_sys:
            fake_sys.stdout = mock.MagicMock()
            self.assertEqual(worker.main(remote), 0)
        self.assertEqual(set(seen["supplied"]), set(worker.LIMIT_KEYS))
        expected = target.derive_limits("D0", 100, 1000, 3000)
        self.assertEqual(seen["supplied"], {key: expected[key] for key in worker.LIMIT_KEYS})
        self.assertEqual(seen["expected_stat_sha"], context.plan["stat_report"]["sha256"])
        self.assertEqual(seen["expected_map_sha"], context.plan["map_reports"]["boston"]["sha256"])
        self.assertEqual(seen["expected_start_cutoff"],
                         (NOW + timedelta(seconds=7200 - 300)).isoformat())
        self.assertEqual(seen["driver_now"], NOW.isoformat())
        self.assertEqual(seen["remaining_start_seconds"], 7200 - 300)
        self.assertEqual(seen["expected_clock_binding"], target.clock_binding_sha256(
            NOW + timedelta(seconds=7200), NOW + timedelta(seconds=10800), "local", -240, 300))

    def test_reports_with_server_paths_are_matched_by_parents_sha(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,))
            server_pin = {"path": "/mnt/server/parents.csv",
                          "sha256": context.parents_pin["sha256"]}
            stat = json.loads(Path(context.stat_pin["path"]).read_bytes())
            stat["parents_csv"] = server_pin
            stat_pin = put(context.work / "evidence" / "stat_server.json", stat)
            maps = {}
            for city, pin in context.plan["map_reports"].items():
                report = json.loads(Path(pin["path"]).read_bytes())
                report["parents_csv"] = server_pin
                maps[city] = put(context.work / "evidence" / (city + "_server.json"),
                                 report, indented=True)
            context.replan("plan_server_paths.json", stat_report=stat_pin, map_reports=maps)
            clock = FakeClock()
            result = context.run(clock, success_worker(clock, []))
            self.assertEqual(result["status"], "COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED")
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,))
            stat = json.loads(Path(context.stat_pin["path"]).read_bytes())
            stat["parents_csv"] = {"path": "/mnt/server/parents.csv", "sha256": "0" * 64}
            stat_pin = put(context.work / "evidence" / "stat_wrong.json", stat)
            context.replan("plan_wrong_parents.json", stat_report=stat_pin)
            with self.assertRaisesRegex(target.Refused, "stat report identity"):
                context.run(FakeClock(), lambda *args: (0, False, None))

    def test_driver_and_worker_compute_the_same_clock_binding(self):
        for basis in ("local", "server"):
            for offset in (-300, -240, 0, 120):
                args = (NOW + timedelta(hours=3), NOW + timedelta(hours=5), basis, offset, 300)
                self.assertEqual(target.clock_binding_sha256(*args),
                                 worker.clock_binding_sha256(*args))
        base = (NOW, NOW + timedelta(hours=5), "local", -240, 300)
        self.assertNotEqual(target.clock_binding_sha256(*base),
                            target.clock_binding_sha256(NOW, NOW + timedelta(hours=5), "local", -300, 300))

    def test_measurement_error_at_the_edge_of_the_budget(self):
        # -300 + 30 drift + ceil(1.5) round trip = -268 is the slowest accepted estimate.
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,))
            pin = put(context.work / "evidence" / "clock_edge.json", measurement(offset=-268))
            context.replan("plan_edge.json", clock_offset_measurement=pin,
                           server_clock_offset_seconds=-268)
            clock = FakeClock()
            result = context.run(clock, success_worker(clock, []))
            self.assertEqual(result["status"], "COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED")
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,))
            pin = put(context.work / "evidence" / "clock_edge.json", measurement(offset=-269))
            context.replan("plan_edge.json", clock_offset_measurement=pin,
                           server_clock_offset_seconds=-269)
            with self.assertRaisesRegex(target.Refused, "error does not fit"):
                context.run(FakeClock(), lambda *args: (0, False, None))

    def test_measurement_expiring_during_the_batch_stops_before_the_next_parent(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root)
            pin = put(context.work / "evidence" / "clock_old.json",
                      measurement(age_seconds=target.MAX_CLOCK_MEASUREMENT_AGE_SECONDS - 30))
            context.replan("plan_old.json", clock_offset_measurement=pin)
            clock, calls = FakeClock(), []
            result = context.run(clock, success_worker(clock, calls))
            self.assertEqual(result["status"], "STOPPED_DRIVER_ERROR")
            self.assertIn("stale", result["reason"])
            self.assertEqual(calls, [P1])

    def advance_on_policy_call(self, clock, call_number):
        real, count = target.validate_policy, [0]
        def wrapped(*args):
            count[0] += 1
            if count[0] == call_number:
                clock.sleep(8000)
            return real(*args)
        return mock.patch.object(target, "validate_policy", side_effect=wrapped)

    def test_cutoff_reached_before_local_attempt_leaves_the_ledger_untouched(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,))
            clock, calls = FakeClock(), []
            # Call 1 is in plan validation, call 2 is the per-parent check.
            with self.advance_on_policy_call(clock, 2):
                result = context.run(clock, success_worker(clock, calls))
            self.assertEqual(result["status"], "STOPPED_AT_START_CUTOFF")
            self.assertEqual(calls, [])
            self.assertEqual(result["final_ledger"], context.ledger_pin)

    def test_cutoff_reached_after_running_takes_the_failure_path_without_ssh(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,))
            clock, calls = FakeClock(), []
            # Call 3 is the final check, after the ledger entered RUNNING.
            with self.advance_on_policy_call(clock, 3):
                result = context.run(clock, success_worker(clock, calls))
            self.assertEqual(result["status"], "STOPPED_PARENT_FAILURE")
            self.assertIn("before the SSH started", result["reason"])
            self.assertEqual(calls, [])
            ledger = ledger_v2.validate_ledger_chain(result["final_ledger"]["path"],
                                                     result["final_ledger"]["sha256"])
            states = {row["parent_log"]: row["state"] for row in ledger["entries"]}
            self.assertEqual(states[P1], "FAILED_PRESERVED")

    def test_cutoff_reached_inside_the_runner_never_starts_ssh(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,))
            clock = FakeClock()
            def runner(argv, stdout, stderr, timeout, before_start):
                clock.sleep(8000)
                return target.run_worker(argv, stdout, stderr, timeout, before_start)
            with mock.patch.object(target.subprocess, "Popen") as popen:
                result = context.run(clock, runner)
            popen.assert_not_called()
            self.assertEqual(result["status"], "STOPPED_PARENT_FAILURE")
            self.assertIn("inside the runner", result["reason"])
            ledger = ledger_v2.validate_ledger_chain(result["final_ledger"]["path"],
                                                     result["final_ledger"]["sha256"])
            states = {row["parent_log"]: row["state"] for row in ledger["entries"]}
            self.assertEqual(states[P1], "FAILED_PRESERVED")

    def test_runner_checks_after_the_output_files_are_open(self):
        with tempfile.TemporaryDirectory() as root:
            stdout, stderr = Path(root) / "stdout", Path(root) / "stderr"
            seen = []
            def before_start():
                seen.append((stdout.exists(), stderr.exists()))
                raise target.Refused("stop")
            with mock.patch.object(target.subprocess, "Popen") as popen:
                with self.assertRaisesRegex(target.Refused, "stop"):
                    target.run_worker([target.WINDOWS_SSH], stdout, stderr, 1.0, before_start)
            popen.assert_not_called()
            self.assertEqual(seen, [(True, True)])

    def test_unreadable_stderr_after_running_takes_the_failure_path(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,))
            clock = FakeClock()
            def worker_fn(_argv, stdout, stderr, _timeout, _before_start=None):
                Path(stdout).write_bytes(b"")
                Path(stderr).write_bytes(b"")
                Path(stderr).unlink()
                return 0, False, None
            result = context.run(clock, worker_fn)
            self.assertEqual(result["status"], "STOPPED_PARENT_FAILURE")
            self.assertIn("worker result invalid", result["reason"])
            ledger = ledger_v2.validate_ledger_chain(result["final_ledger"]["path"],
                                                     result["final_ledger"]["sha256"])
            states = {row["parent_log"]: row["state"] for row in ledger["entries"]}
            self.assertEqual(states[P1], "FAILED_PRESERVED")
            self.assertEqual(len(list(context.output.glob("*/failure_record.json"))), 1)

    def test_expanded_argv_is_recorded_before_the_ssh(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,))
            clock = FakeClock()
            result = context.run(clock, success_worker(clock, []))
            self.assertEqual(result["status"], "COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED")
            records = list(context.output.glob("*/worker_argv.json"))
            self.assertEqual(len(records), 1)
            argv = json.loads(records[0].read_bytes())["argv"]
            self.assertFalse([item for item in argv if item.startswith("{")])

    def test_output_root_with_parent_reference_is_refused(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,))
            escaping = str(context.work) + "\\runs\\..\\runs\\batch"
            with self.assertRaisesRegex(target.Refused, "normalized"):
                target.run_batch(context.plan_pin["path"], context.plan_pin["sha256"],
                                 str(context.policy_path.resolve()), context.policy_sha, "batch",
                                 escaping, now_fn=FakeClock().now, sleep_fn=FakeClock().sleep,
                                 worker_fn=lambda *args: (0, False, None))

    def test_closed_policy_refuses_before_output(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,), policy_open=False)
            with self.assertRaisesRegex(target.Refused, "policy switch is closed"):
                context.run(FakeClock(), lambda *args: (0, False, None))
            self.assertFalse(context.output.exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)

