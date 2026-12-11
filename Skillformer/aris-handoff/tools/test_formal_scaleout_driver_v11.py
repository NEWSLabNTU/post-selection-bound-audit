from __future__ import annotations

import base64
import hashlib
import io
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
import formal_scaleout_driver_v11 as target
import formal_scaleout_remote_worker_v11 as worker


HEADER = ("role", "recording_id", "vehicle_day", "city", "pool", "archive",
          "db_shards", "frames", "grid_points", "valid_anchors_provisional",
          "metadata_verified")
P1 = "2021.09.01.01.01.01_veh-01"
P2 = "2021.09.02.02.02.02_veh-02"
P3 = "2021.09.03.03.03.03_veh-03"
NOW = datetime(2026, 10, 31, 4, 0, 0, tzinfo=timezone.utc)
WORKER_SHA = "6" * 64
WORKER_PATH = target.transport.WORK + "/tools/formal_scaleout_remote_worker_v11.py"
READY = target.READY_PREFIX + WORKER_SHA.encode("ascii") + b"\n"
CURRENT_PARENTS_SHA = [None]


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

    def mono(self):
        return (self.value - NOW).total_seconds()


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
    midpoint = NOW - timedelta(seconds=age_seconds)
    epoch = datetime(1970, 1, 1, tzinfo=timezone.utc)
    server = int((midpoint - epoch).total_seconds()) + offset
    return {"schema": "skillformer_server_clock_offset_measurement_v1",
            "contract_id": target.CONTRACT, "server_clock_offset_seconds": offset,
            "round_trip_seconds": round_trip, "measured_at_utc": midpoint.isoformat(),
            "server_output": "%d.000000000" % server,
            "local_before_utc": (midpoint - timedelta(seconds=round_trip / 2)).isoformat()}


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
        CURRENT_PARENTS_SHA[0] = self.parents_pin["sha256"]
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
                "worker_request": {"path": target.transport.WORK + "/runs/request_%d.json" % index,
                                   "sha256": "7" * 64},
            })
        self.measurement_pin = put(self.work / "evidence" / "clock.json", measurement())
        self.plan = {"schema": "skillformer_scaleout_batch_plan_v6",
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
                     "remote_worker": {"python": target.transport.WORK + "/env/sf_server_cu128/bin/python",
                                       "path": WORKER_PATH, "sha256": WORKER_SHA},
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
            sleep_fn=clock.sleep, worker_fn=worker, mono_fn=clock.mono)


def remote_args(argv):
    """The worker's own arguments, exactly as the remote shell would split the command."""
    tokens = argv[-1].split(" ")
    return tokens[tokens.index(WORKER_PATH) + 1:]


def flag(args, name):
    return args[args.index(name) + 1]


def result_bytes(argv, invalid_gates=False, receipt_change=None, envelope_change=None):
    args = remote_args(argv)
    parent, attempt = flag(args, "--parent-log"), flag(args, "--attempt-id")
    request_sha = "a" * 64 if attempt == "attempt-1" else "b" * 64
    policy_sha = "c" * 64 if attempt == "attempt-1" else "d" * 64
    receipt = {"schema": "skillformer_parent_engineering_receipt_v2",
               "status": "ENGINEERING_ACCEPTED", "role": "D0",
               "parent_log": parent, "attempt_id": attempt,
               "control_sha256": {"request": request_sha, "policy": policy_sha,
                                  "freeze": "e" * 64, "parents": CURRENT_PARENTS_SHA[0]},
               "stat_report": {"path": "/server/stat.json", "sha256": flag(args, "--stat-report-sha256")},
               "map_report": {"path": "/server/map.json", "sha256": flag(args, "--map-report-sha256")},
               "limits": {"shard_bytes": int(flag(args, "--shard-bytes")),
                          "map_bytes": int(flag(args, "--map-bytes")),
                          "read_bytes": int(flag(args, "--read-bytes-limit")),
                          "rchar": int(flag(args, "--rchar-limit")),
                          "output_bytes": int(flag(args, "--output-cap-bytes"))},
               "stderr_disposition": "EMPTY"}
    receipt.update(receipt_change or {})
    receipt_raw = target.receipt_v2.canonical(receipt)
    samples = gate_samples()
    if invalid_gates:
        samples[-1]["conservative_pass"] = False
    result = {"schema": "skillformer_scaleout_worker_result_v3",
              "contract_id": target.CONTRACT, "role": "D0", "parent_log": parent,
              "attempt_id": attempt, "status": "ENGINEERING_ACCEPTED",
              "receipt_b64": base64.b64encode(receipt_raw).decode("ascii"),
              "receipt_sha256": hashlib.sha256(receipt_raw).hexdigest(),
              "server_gate_samples": samples, "worker_sha256": WORKER_SHA,
              "stderr_validation": {"disposition": "EMPTY", "warning_repetitions": 0,
                                    "whitelist_sha256": "f" * 64},
              "ssh_connections": 1, "retry_performed": False,
              "cleanup_performed": False}
    result.update(envelope_change or {})
    return READY + target.canonical(result)


def success_worker(clock, calls, mutate=None, invalid_gates=False, receipt_change=None,
                   envelope_change=None):
    def run(argv, stdout_path, stderr_path, timeout, before_go=None, expected_ready=None):
        if before_go is not None:
            before_go()
        calls.append(flag(remote_args(argv), "--parent-log"))
        Path(stdout_path).write_bytes(result_bytes(argv, invalid_gates, receipt_change, envelope_change))
        Path(stderr_path).write_bytes(b"")
        clock.sleep(1)
        if mutate is not None:
            mutate(len(calls))
        return 0, False, None
    return run


CHILD = """
import sys
from pathlib import Path
sys.stdout.buffer.write(sys.argv[1].encode("ascii") + b"\\n")
sys.stdout.buffer.flush()
received = sys.stdin.buffer.read()
Path(sys.argv[2]).write_bytes(received)
sys.stdout.buffer.write(b"after-go\\n")
sys.stdout.buffer.flush()
"""
SILENT_CHILD = "import sys\nsys.exit(2)\n"
SLEEPING_CHILD = "import time\ntime.sleep(60)\n"


class ScaleoutDriverV11Tests(unittest.TestCase):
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

    def test_second_batch_on_the_same_ledger_also_cools_down_first(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,))
            clock, calls = FakeClock(), []
            first = context.run(clock, success_worker(clock, calls))
            self.assertEqual(first["status"], "COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED")
            ended_at = clock.mono()
            started = []
            base = success_worker(clock, calls)
            def worker_fn(argv, *rest):
                started.append(clock.mono())
                return base(argv, *rest)
            job = dict(context.plan["jobs"][0], parent_log=P2, attempt_id="attempt-2",
                       request_sha256="b" * 64, policy_sha256="d" * 64)
            context.replan("plan_second_batch.json", jobs=[job], role_ledger=first["final_ledger"])
            context.output = context.work / "runs" / "batch_attempt2"
            second = context.run(clock, worker_fn)
            self.assertEqual(second["status"], "COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED")
            self.assertGreaterEqual(started[0] - ended_at, 60)
            self.assertEqual(calls, [P1, P2])

    def test_first_parent_cooldown_that_reaches_the_cutoff_starts_nothing(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,), mainline_seconds=3180 + 59)
            clock, calls = FakeClock(), []
            result = context.run(clock, success_worker(clock, calls))
            self.assertEqual(result["status"], "STOPPED_AT_START_CUTOFF")
            self.assertEqual(calls, [])
            self.assertEqual(result["final_ledger"], context.ledger_pin)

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
            def delayed_worker(argv, stdout, stderr, timeout, before_start=None, expected_ready=None):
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
            def worker(_argv, stdout, stderr, _timeout, _before_start=None, _ready=None):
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
            stdin = mock.MagicMock()
            stdout = io.BytesIO(b"")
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
                stdin = mock.MagicMock()
                def __init__(self, stdout):
                    self.stdout = stdout
                def wait(self, timeout):
                    return 0
                def poll(self):
                    return None
            def fake_popen(argv, **kwargs):
                captured["argv"] = list(argv)
                captured["kwargs"] = dict(kwargs)
                return Completed(io.BytesIO(result_bytes(argv)))
            with mock.patch.object(target.subprocess, "Popen", side_effect=fake_popen):
                result = context.run(FakeClock(), target.run_worker)
            self.assertEqual(result["status"], "COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED")
            self.assertEqual(captured["argv"][0], target.WINDOWS_SSH)
            self.assertIs(captured["kwargs"]["shell"], False)
            self.assertEqual(captured["kwargs"]["stdin"], target.subprocess.PIPE)
            self.assertNotIn("start_new_session", captured["kwargs"])
            Completed.stdin.write.assert_called_once_with(target.GO_LINE)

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
            # The first parent's 60-second cooldown must also fit before the cutoff.
            context = Context(root, parents=(P1,), mainline_seconds=3180 + 61)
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
            def capture(argv, stdout, stderr, timeout, before_start=None, expected_ready=None):
                captured["argv"] = list(argv)
                return base(argv, stdout, stderr, timeout, before_start)
            result = context.run(clock, capture)
            self.assertEqual(result["status"], "COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED")
        argv = captured["argv"]
        # Everything after the worker path, unchanged: no argument is added by the test.
        remote = remote_args(argv)
        seen = {}
        def fake_run(request, request_sha, supplied, **kwargs):
            seen.update(supplied=supplied, **kwargs)
            return {}
        # The parser is what this checks; chdir to the server path cannot work on Windows.
        with mock.patch.object(worker, "WORK_ROOT", os.getcwd()), \
                mock.patch.object(worker, "run", side_effect=fake_run), \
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

    def test_measurement_must_agree_with_its_own_raw_evidence(self):
        good = measurement()
        epoch = datetime(1970, 1, 1, tzinfo=timezone.utc)
        slower = "%d.000000000" % (int((NOW - timedelta(seconds=600) - epoch).total_seconds()) - 700)
        cases = [
            ({"server_output": slower}, "offset differs from its raw evidence"),
            ({"server_output": "not a time"}, "raw server output"),
            ({"server_output": 1793000000}, "raw server output"),
            ({"local_before_utc": (NOW - timedelta(seconds=900)).isoformat()}, "time differs from its raw"),
            ({"local_before_utc": "not a time"}, "ValueError|Invalid isoformat"),
            ({"measured_at_utc": (NOW - timedelta(seconds=500)).isoformat()}, "time differs from its raw"),
            ({"round_trip_seconds": 3.0}, "time differs from its raw"),
        ]
        for change, message in cases:
            with self.subTest(change=change), tempfile.TemporaryDirectory() as root:
                context = Context(root, parents=(P1,))
                pin = put(context.work / "evidence" / "clock_tampered.json", dict(good, **change))
                context.replan("plan_tampered.json", clock_offset_measurement=pin)
                with self.assertRaisesRegex(ValueError, message):
                    context.run(FakeClock(), lambda *args: (0, False, None))
                self.assertFalse(context.output.exists())

    def test_saved_worker_result_is_plain_json_and_raw_stream_is_kept(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,))
            clock = FakeClock()
            context.run(clock, success_worker(clock, []))
            saved = next(context.output.glob("*/worker_result.json")).read_bytes()
            self.assertEqual(target.canonical(json.loads(saved)), saved)
            raw = next(context.output.glob("*/worker.stdout.bin")).read_bytes()
            self.assertEqual(raw, READY + saved)

    def test_pipes_are_closed_after_the_worker_ends(self):
        with tempfile.TemporaryDirectory() as root:
            argv = self.child(root, SILENT_CHILD)
            real, made = target.subprocess.Popen, []
            def tracking(*args, **kwargs):
                process = real(*args, **kwargs)
                made.append(process)
                return process
            with mock.patch.object(target.subprocess, "Popen", side_effect=tracking):
                target.run_worker(argv, Path(root) / "o", Path(root) / "e", 30.0, None, READY)
            self.assertTrue(made[0].stdout.closed)
            self.assertTrue(made[0].stdin.closed)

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
                      measurement(age_seconds=target.MAX_CLOCK_MEASUREMENT_AGE_SECONDS - 90))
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

    def child(self, root, script, *args):
        path = Path(root) / "child.py"
        path.write_text(script, encoding="utf-8")
        return [sys.executable, "-I", "-B", str(path)] + list(args)

    def test_go_is_sent_only_after_the_pinned_ready_line(self):
        with tempfile.TemporaryDirectory() as root:
            marker = Path(root) / "received"
            stdout, stderr = Path(root) / "stdout", Path(root) / "stderr"
            argv = self.child(root, CHILD, READY.decode("ascii").strip(), str(marker))
            code, timed_out, error = target.run_worker(argv, stdout, stderr, 30.0, None, READY)
            self.assertEqual((code, timed_out, error), (0, False, None))
            self.assertEqual(marker.read_bytes(), target.GO_LINE)
            self.assertEqual(stdout.read_bytes().replace(b"\r\n", b"\n"), READY + b"after-go\n")

    def test_ready_line_naming_another_worker_gets_no_go(self):
        with tempfile.TemporaryDirectory() as root:
            marker = Path(root) / "received"
            wrong = "SKILLFORMER_READY " + "0" * 64
            argv = self.child(root, CHILD, wrong, str(marker))
            with self.assertRaisesRegex(target.Refused, "pinned worker"):
                target.run_worker(argv, Path(root) / "o", Path(root) / "e", 30.0, None, READY)
            self.assertEqual(marker.read_bytes(), target.NO_GO_LINE)

    def test_failed_before_go_sends_no_go(self):
        with tempfile.TemporaryDirectory() as root:
            marker = Path(root) / "received"
            argv = self.child(root, CHILD, READY.decode("ascii").strip(), str(marker))
            def before_go():
                raise target.Refused("stop here")
            with self.assertRaisesRegex(target.Refused, "stop here"):
                target.run_worker(argv, Path(root) / "o", Path(root) / "e", 30.0, before_go, READY)
            self.assertEqual(marker.read_bytes(), target.NO_GO_LINE)

    def test_worker_that_exits_without_ready_is_reported(self):
        with tempfile.TemporaryDirectory() as root:
            argv = self.child(root, SILENT_CHILD)
            code, timed_out, error = target.run_worker(argv, Path(root) / "o", Path(root) / "e",
                                                       30.0, None, READY)
            self.assertEqual((code, timed_out, error), (2, False, None))

    def test_worker_that_never_answers_is_killed_at_the_timeout(self):
        with tempfile.TemporaryDirectory() as root:
            argv = self.child(root, SLEEPING_CHILD)
            code, timed_out, error = target.run_worker(argv, Path(root) / "o", Path(root) / "e",
                                                       0.5, None, READY)
            self.assertTrue(timed_out)
            self.assertIsNone(error)
            self.assertNotEqual(code, 0)

    def test_cutoff_reached_at_ready_gets_no_go_and_a_failure_record(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,))
            clock = FakeClock()
            marker = Path(root) / "received"
            child = self.child(root, CHILD, READY.decode("ascii").strip(), str(marker))
            def runner(_argv, stdout, stderr, timeout, before_go, expected_ready):
                clock.sleep(8000)
                return target.run_worker(child, stdout, stderr, 30.0, before_go, expected_ready)
            result = context.run(clock, runner)
            self.assertEqual(marker.read_bytes(), target.NO_GO_LINE)
            self.assertEqual(result["status"], "STOPPED_PARENT_FAILURE")
            self.assertIn("before GO was sent", result["reason"])
            ledger = ledger_v2.validate_ledger_chain(result["final_ledger"]["path"],
                                                     result["final_ledger"]["sha256"])
            states = {row["parent_log"]: row["state"] for row in ledger["entries"]}
            self.assertEqual(states[P1], "FAILED_PRESERVED")

    def test_backward_wall_clock_cannot_extend_the_window(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root)
            clock, calls = FakeClock(), []
            frozen = NOW
            mono = {"value": 0.0}
            base = success_worker(clock, calls)
            def worker_fn(*args):
                result = base(*args)
                mono["value"] = 100000.0  # Far past the cutoff, while the wall clock stands still.
                return result
            result = target.run_batch(
                context.plan_pin["path"], context.plan_pin["sha256"],
                str(context.policy_path.resolve()), context.policy_sha, "batch",
                str(context.output.resolve()), now_fn=lambda: frozen, sleep_fn=lambda _s: None,
                worker_fn=worker_fn, mono_fn=lambda: mono["value"])
            self.assertEqual(result["status"], "STOPPED_AT_START_CUTOFF")
            self.assertEqual(calls, [P1])

    def test_monotonic_deadline_stops_a_parent_when_the_wall_clock_stands_still(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,))
            calls, mono = [], {"value": 0.0}
            real, count = target.validate_policy, [0]
            def wrapped(*args):
                count[0] += 1
                if count[0] == 2:  # The per-parent check, after the deadline was fixed.
                    mono["value"] = 100000.0
                return real(*args)
            clock = FakeClock()
            with mock.patch.object(target, "validate_policy", side_effect=wrapped):
                result = target.run_batch(
                    context.plan_pin["path"], context.plan_pin["sha256"],
                    str(context.policy_path.resolve()), context.policy_sha, "batch",
                    str(context.output.resolve()), now_fn=lambda: NOW, sleep_fn=lambda _s: None,
                    worker_fn=success_worker(clock, calls), mono_fn=lambda: mono["value"])
            self.assertEqual(result["status"], "STOPPED_AT_START_CUTOFF")
            self.assertEqual(calls, [])

    def test_changed_transport_is_refused_before_output(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,))
            with mock.patch.object(target, "TRANSPORT_SHA256", "0" * 64):
                with self.assertRaisesRegex(target.Refused, "transport differs"):
                    context.run(FakeClock(), lambda *args: (0, False, None))
            self.assertFalse(context.output.exists())

    def test_result_without_the_pinned_ready_line_is_not_accepted(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,))
            clock = FakeClock()
            def worker_fn(argv, stdout, stderr, _timeout, before_go=None, _ready=None):
                raw = result_bytes(argv)
                Path(stdout).write_bytes(b"X" * len(READY) + raw[len(READY):])
                Path(stderr).write_bytes(b"")
                return 0, False, None
            result = context.run(clock, worker_fn)
            self.assertEqual(result["status"], "STOPPED_PARENT_FAILURE")
            self.assertIn("pinned READY line", result["reason"])

    def test_forward_wall_clock_cannot_skip_the_cooldown(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root)
            clock, calls = FakeClock(), []
            base = success_worker(clock, calls)
            mono = {"value": 0.0}
            slept = []
            def worker_fn(*args):
                result = base(*args)
                clock.value += timedelta(seconds=600)  # Wall clock jumps, monotonic does not.
                return result
            def sleep(seconds):
                slept.append(seconds)
                mono["value"] += seconds
            result = target.run_batch(
                context.plan_pin["path"], context.plan_pin["sha256"],
                str(context.policy_path.resolve()), context.policy_sha, "batch",
                str(context.output.resolve()), now_fn=clock.now, sleep_fn=sleep,
                worker_fn=worker_fn, mono_fn=lambda: mono["value"])
            self.assertEqual(result["status"], "COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED")
            self.assertEqual(slept, [60, 60])

    def test_ssh_command_is_built_only_from_the_fixed_layout(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,))
            clock, captured = FakeClock(), {}
            base = success_worker(clock, [])
            def capture(argv, *rest):
                captured["argv"] = list(argv)
                return base(argv, *rest)
            context.run(clock, capture)
        argv = captured["argv"]
        self.assertEqual(argv[:-1], [target.WINDOWS_SSH] + target.transport.SSH_OPTIONS + [target.transport.HOST])
        tokens = argv[-1].split(" ")
        self.assertEqual(tokens[:5], ["/usr/bin/nice", "-n", "19", "/usr/bin/env", "-i"])
        args = remote_args(argv)
        options = [item for item in args if item.startswith("--")]
        self.assertEqual(len(options), len(set(options)))
        self.assertEqual(args[:2], [target.transport.WORK + "/runs/request_1.json", "7" * 64])

    def test_shell_unsafe_or_misplaced_plan_values_are_refused_before_output(self):
        unsafe = target.transport.WORK + "/x;sleep"
        cases = [
            (lambda job, plan: job.update(attempt_id="a;/usr/bin/sleep 3600"), "shell-unsafe"),
            (lambda job, plan: job.update(attempt_id="a b"), "shell-unsafe"),
            (lambda job, plan: job.update(worker_request={"path": unsafe, "sha256": "7" * 64}), "safe path"),
            (lambda job, plan: job.update(worker_request={"path": "/tmp/request.json", "sha256": "7" * 64}), "safe path"),
            (lambda job, plan: job.update(worker_request={"path": target.transport.WORK + "/../x", "sha256": "7" * 64}), "safe path"),
            (lambda job, plan: job.update(worker_argv=["ssh"]), "job fields differ"),
            (lambda job, plan: plan["remote_worker"].update(path=unsafe), "safe path"),
            (lambda job, plan: plan["remote_worker"].update(python="/usr/bin/python3"), "safe path"),
            (lambda job, plan: plan["remote_worker"].update(extra="x"), "remote worker fields"),
        ]
        for change, message in cases:
            with self.subTest(message=message), tempfile.TemporaryDirectory() as root:
                context = Context(root, parents=(P1,))
                change(context.plan["jobs"][0], context.plan)
                context.replan("plan_bad_command.json")
                with self.assertRaisesRegex(target.Refused, message):
                    context.run(FakeClock(), lambda *args: (0, False, None))
                self.assertFalse(context.output.exists())

    def test_receipt_from_other_controls_or_limits_is_not_accepted(self):
        cases = [
            ({"control_sha256": {"request": "a" * 64, "policy": "c" * 64, "freeze": "0" * 64,
                                 "parents": None}}, "freeze/parents"),
            ({"stat_report": {"path": "/x", "sha256": "0" * 64}}, "stat/map report"),
            ({"map_report": {"path": "/x", "sha256": "0" * 64}}, "stat/map report"),
            ({"limits": {"shard_bytes": 1, "map_bytes": 1, "read_bytes": 1, "rchar": 1,
                         "output_bytes": 1}}, "receipt limits"),
        ]
        for change, message in cases:
            with self.subTest(message=message), tempfile.TemporaryDirectory() as root:
                context = Context(root, parents=(P1,))
                if "control_sha256" in change:
                    change["control_sha256"]["parents"] = context.parents_pin["sha256"]
                clock = FakeClock()
                result = context.run(clock, success_worker(clock, [], receipt_change=change))
                self.assertEqual(result["status"], "STOPPED_PARENT_FAILURE")
                self.assertIn(message, result["reason"])
                self.assertEqual(result["accepted_parents"], [])

    def test_receipt_with_other_parents_sha_is_not_accepted(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,))
            change = {"control_sha256": {"request": "a" * 64, "policy": "c" * 64,
                                         "freeze": "e" * 64, "parents": "0" * 64}}
            clock = FakeClock()
            result = context.run(clock, success_worker(clock, [], receipt_change=change))
            self.assertIn("freeze/parents", result["reason"])

    def test_result_from_another_worker_version_is_not_accepted(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,))
            clock = FakeClock()
            result = context.run(clock, success_worker(clock, [], envelope_change={"worker_sha256": "0" * 64}))
            self.assertEqual(result["status"], "STOPPED_PARENT_FAILURE")
            self.assertIn("worker result differs", result["reason"])

    def test_unwritable_ledger_names_the_unclosed_parent(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,))
            clock = FakeClock()
            real, count = target.apply_transition, [0]
            def failing(*args):
                count[0] += 1
                if count[0] == 2:
                    raise OSError("ledger disk full")
                return real(*args)
            with mock.patch.object(target, "apply_transition", side_effect=failing):
                result = context.run(clock, success_worker(clock, []))
            self.assertEqual(result["status"], "STOPPED_DRIVER_ERROR")
            self.assertEqual(result["unclosed_running_parent"], P1)

    def test_handshake_timing_is_recorded_for_success_and_refusal(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,))
            clock = FakeClock()
            context.run(clock, success_worker(clock, []))
            record = json.loads(next(context.output.glob("*/handshake_timing.json")).read_bytes())
            self.assertIn("go_decision_utc", record)
            self.assertIn("seconds_left_at_go_decision", record)
            self.assertIn("worker_returned_utc", record)
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,))
            clock = FakeClock()
            def worker_fn(_argv, stdout, stderr, _timeout, before_go, _ready):
                clock.sleep(8000)
                Path(stdout).write_bytes(b"")
                Path(stderr).write_bytes(b"")
                before_go()
            result = context.run(clock, worker_fn)
            self.assertEqual(result["status"], "STOPPED_PARENT_FAILURE")
            record = json.loads(next(context.output.glob("*/handshake_timing.json")).read_bytes())
            self.assertLessEqual(record["seconds_left_at_go_decision"], 0)

    def test_plan_policy_and_clock_record_are_kept_with_the_batch(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,))
            clock = FakeClock()
            context.run(clock, success_worker(clock, []))
            self.assertEqual(sha(context.output / "plan_used.json"), context.plan_pin["sha256"])
            self.assertEqual(sha(context.output / "policy_used.json"), context.policy_sha)
            self.assertEqual(sha(context.output / "clock_measurement_used.json"),
                             context.measurement_pin["sha256"])

    def test_unreadable_stderr_after_running_takes_the_failure_path(self):
        with tempfile.TemporaryDirectory() as root:
            context = Context(root, parents=(P1,))
            clock = FakeClock()
            def worker_fn(_argv, stdout, stderr, _timeout, _before_start=None, _ready=None):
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
            self.assertEqual(argv[0], target.WINDOWS_SSH)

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

