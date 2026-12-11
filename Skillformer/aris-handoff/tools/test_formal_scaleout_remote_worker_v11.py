from __future__ import annotations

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

import formal_scaleout_remote_worker_v11 as target


PARENT = "2021.09.01.01.01.01_veh-01"
NOW = datetime(2026, 10, 31, 4, 0, 0, tzinfo=timezone.utc)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def pin(path):
    return {"path": str(Path(path).resolve()), "sha256": sha(path)}


class Fixture:
    def __init__(self, root, stderr=b""):
        self.root = Path(root)
        self.work = self.root / "work"
        self.work.mkdir()
        self.attempt = self.work / "runs" / "attempt1"
        self.attempt.parent.mkdir()
        self.role_dir = self.attempt / "formal_output" / "D0"
        self.stderr = stderr
        self.supervisor = self.work / "tools" / "proc_io_supervisor_v5.py"
        self.supervisor.parent.mkdir()
        self.supervisor.write_text("# synthetic pinned supervisor\n", encoding="utf-8")
        self.receipt_tool = self.work / "tools" / "formal_parent_receipt_v3.py"
        self.receipt_tool.write_text(
            "import json,pathlib\n"
            "def canon(v): return (json.dumps(v,sort_keys=True,separators=(',',':'))+'\\n').encode()\n"
            "def run(spec_path,spec_sha,output):\n"
            " s=json.loads(pathlib.Path(spec_path).read_bytes()); d={'schema':'skillformer_parent_engineering_receipt_v2','status':'ENGINEERING_ACCEPTED','role':s['role'],'parent_log':s['parent_log'],'attempt_id':s['attempt_id'],'control_sha256':s['control_sha256'],'stderr_disposition':json.loads(pathlib.Path(s['acceptance_decision']['path']).read_bytes())['stderr_disposition']}; pathlib.Path(output).write_bytes(canon(d)); return d\n",
            encoding="utf-8")
        self.db_row = {"path": "/data/%s_0.db" % PARENT, "size_bytes": 1000, "mtime_ns": 11}
        self.map_row = {"path": "/maps/x/map.gpkg", "size_bytes": 3000, "mtime_ns": 22,
                        "version": "9.1", "location": "us-ma-boston"}
        self.stat = self.work / "evidence" / "stat.json"
        self.stat.parent.mkdir()
        self.stat.write_bytes(target.canonical({
            "parents": [{"parent_log": PARENT, "role": "D0", "archive": "train_boston",
                         "db_files": [self.db_row]}],
            "map_files": [self.map_row]}))
        self.map = self.work / "evidence" / "map.json"
        self.map.write_bytes(target.canonical({"map": self.map_row}))
        limits = {"max_records": 108, "fsize_bytes": 50331648,
                  "output_cap_bytes": 100663296,
                  "read_bytes_limit": 1000 + 3000 + (2 << 30),
                  "rchar_limit": 4 * 4000 + (512 << 20),
                  "shard_bytes": 1000, "map_bytes": 3000,
                  "grid_points": 100, "per_record_bytes": 171208}
        self.limits = limits
        evidence = {name: str((self.attempt / filename).resolve()) for name, filename in {
            "supervisor_receipt": "supervisor_receipt.json", "stdout": "stdout.bin",
            "stderr": "stderr.bin", "gnu_time": "gnu_time.txt",
            "exit_code": "supervisor_exit_code.txt"}.items()}
        self.extract_tool = self.work / "tools" / "formal_data_extract_v5.py"
        self.extract_tool.write_text("# synthetic pinned extractor\n", encoding="utf-8")
        controls_dir = self.work / "extraction_controls"
        controls_dir.mkdir()
        self.scope = {"role": "D0", "parent_logs": [PARENT], "max_records": limits["max_records"],
                      "archive": "train_boston", "all_registered_shards_included": True,
                      "db_files": [dict(self.db_row, parent_log=PARENT, map_name="us-ma-boston")],
                      "map_files": {"us-ma-boston": {"path": "/maps/x/map.gpkg", "size_bytes": 3000,
                                                     "mtime_ns": 22, "version": "9.1"}}}
        controls = {}
        for name in target.CONTROL_NAMES:
            path = controls_dir / (name + ".json")
            path.write_bytes(target.canonical(self.scope) if name == "request" else b"{}\n")
            controls[name] = pin(path)
        self.request_stub = {
            "supervisor_tool": pin(self.supervisor), "extraction_tool": pin(self.extract_tool),
            "extraction_controls": controls,
        }
        argv = target.expected_extraction_argv(
            self.request_stub, limits, self.work.resolve(), self.attempt.resolve(),
            self.role_dir.resolve(), evidence)
        self.request = {
            "schema": "skillformer_scaleout_remote_worker_request_v6",
            "contract_id": target.CONTRACT, "role": "D0", "parent_log": PARENT,
            "attempt_id": "attempt-1", "work_root": str(self.work.resolve()),
            "attempt_root": str(self.attempt.resolve()), "role_output_dir": str(self.role_dir.resolve()),
            "expected_limits": limits, "extraction_argv": argv, "evidence": evidence,
            "stat_report": pin(self.stat), "map_report": pin(self.map),
            "control_sha256": {name: controls[name]["sha256"] for name in target.CONTROL_NAMES},
            "extraction_tool": pin(self.extract_tool), "extraction_controls": controls,
            "parent_receipt_tool": pin(self.receipt_tool), "supervisor_tool": pin(self.supervisor),
            "gates": target.GATES,
            "true_start_deadline_utc": (NOW + timedelta(hours=2)).isoformat(),
            "true_next_mainline_action_utc": (NOW + timedelta(hours=3)).isoformat(),
            "mainline_time_clock_basis": "local", "server_clock_offset_seconds": -240,
            "clock_safety_margin_seconds": 300,
            "disk_reserve_bytes": 8 * (1 << 30), "created_at_utc": NOW.isoformat(),
        }
        self.request_path = self.work / "controls" / "request.json"
        self.request_path.parent.mkdir()
        self.request_path.write_bytes(target.canonical(self.request))
        self.request_sha = sha(self.request_path)

    def process(self, argv, stdout_path, stderr_path, timeout, before_start=None):
        self.role_dir.mkdir(parents=True)
        Path(self.request["evidence"]["supervisor_receipt"]).write_bytes(b"{}\n")
        Path(stdout_path).write_bytes(b"{}\n")
        Path(stderr_path).write_bytes(self.stderr)
        Path(self.request["evidence"]["gnu_time"]).write_text("synthetic\n", encoding="utf-8")
        return 0, False, None

    def rewrite(self, **changes):
        self.request.update(changes)
        self.request_path.write_bytes(target.canonical(self.request))
        self.request_sha = sha(self.request_path)

    def cutoff(self):
        return (NOW + timedelta(hours=2) - timedelta(seconds=300)).isoformat()

    def binding(self):
        return target.clock_binding_sha256(
            target.parse_time(self.request["true_start_deadline_utc"], "start"),
            target.parse_time(self.request["true_next_mainline_action_utc"], "mainline"),
            self.request["mainline_time_clock_basis"],
            self.request["server_clock_offset_seconds"],
            self.request["clock_safety_margin_seconds"])

    def rewrite_scope(self, **changes):
        self.scope.update(changes)
        path = Path(self.request["extraction_controls"]["request"]["path"])
        path.write_bytes(target.canonical(self.scope))
        new = sha(path)
        self.request["extraction_controls"]["request"]["sha256"] = new
        self.request["control_sha256"]["request"] = new
        self.request["extraction_argv"] = target.expected_extraction_argv(
            self.request, self.limits, self.work.resolve(), self.attempt.resolve(),
            self.role_dir.resolve(), self.request["evidence"])
        self.rewrite()

    def run(self, pressure=None, process=None, now=None, sleep=None, disk_free=None,
            cutoff=None, stat_sha=None, map_sha=None, binding=None, mono=None, handshake=None):
        now_fn = now or (lambda: NOW)
        self.patch_root = mock.patch.object(target, "WORK_ROOT", str(self.work.resolve()))
        pressure = pressure or (lambda: {"load1": 1.0,
                                         "mem_available_kib": 16 * 1024 * 1024,
                                         "io_some_avg60": 0.5, "io_full_avg60": 0.25})
        with self.patch_root:
            return target.run(
            str(self.request_path.resolve()), self.request_sha, self.limits,
            expected_start_cutoff=cutoff or self.cutoff(),
            expected_stat_sha=stat_sha or sha(self.stat),
            expected_map_sha=map_sha or sha(self.map),
            expected_clock_binding=binding or self.binding(),
            mono_fn=mono or (lambda: (now_fn() - NOW).total_seconds()),
            handshake_fn=handshake or (lambda: None),
            expected_parent=PARENT, expected_attempt="attempt-1",
            now_fn=now_fn, sleep_fn=sleep or (lambda _seconds: None),
            pressure_fn=pressure, disk_free_fn=disk_free or (lambda _path: 1 << 50),
            process_fn=process or self.process)


def sys_executable():
    import sys
    return str(Path(sys.executable).resolve())


class RemoteWorkerV10Tests(unittest.TestCase):
    def test_registered_warning_block_matches_first_d0_readback_exactly(self):
        evidence = (Path(__file__).resolve().parents[1] / "runs" /
                    "SF-OBS-BOUNDARY-20261026-v1" / "local_engineering_batch3" /
                    "FIRST_D0_PREP_20261030" / "server_requests_20261030" /
                    "FIRST_D0_READONLY_ACCEPTANCE_V1_ATTEMPT1" / "readback" / "stderr.bin")
        raw = evidence.read_bytes()
        self.assertEqual(raw, target.WARNING_BLOCK * 76)
        self.assertEqual(hashlib.sha256(target.WARNING_BLOCK).hexdigest(),
                         target.WARNING_BLOCK_SHA256)

    def test_empty_stderr_creates_decision_receipt_and_envelope(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            result = fixture.run()
            self.assertEqual(result["status"], "ENGINEERING_ACCEPTED")
            self.assertEqual(result["stderr_validation"]["disposition"], "EMPTY")
            self.assertEqual(result["ssh_connections"], 1)
            self.assertTrue((fixture.attempt / "parent_receipt.json").is_file())

    def test_exact_first_d0_warning_can_repeat(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root, target.WARNING_BLOCK * 76)
            result = fixture.run()
            self.assertEqual(result["stderr_validation"]["disposition"], "REVIEWED_NONFATAL")
            self.assertEqual(result["stderr_validation"]["warning_repetitions"], 76)

    def test_any_other_stderr_byte_fails_and_no_receipt_is_created(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root, target.WARNING_BLOCK + b"extra\n")
            with self.assertRaisesRegex(target.Refused, "outside the exact"):
                fixture.run()
            self.assertFalse((fixture.attempt / "parent_receipt.json").exists())

    def test_output_cap_mismatch_fails_before_attempt_or_process(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            fixture.request["extraction_argv"][fixture.request["extraction_argv"].index(
                "--output-bytes-limit") + 1] = "1"
            fixture.request_path.write_bytes(target.canonical(fixture.request))
            fixture.request_sha = sha(fixture.request_path)
            with self.assertRaisesRegex(target.Refused, "one fixed command"):
                fixture.run()
            self.assertFalse(fixture.attempt.exists())

    def test_address_space_limit_must_be_exact(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            index = fixture.request["extraction_argv"].index("--as=8589934592")
            fixture.request["extraction_argv"][index] = "--as=8589934591"
            fixture.request_path.write_bytes(target.canonical(fixture.request))
            fixture.request_sha = sha(fixture.request_path)
            with self.assertRaisesRegex(target.Refused, "one fixed command"):
                fixture.run()
            self.assertFalse(fixture.attempt.exists())

    def test_inner_timeout_values_must_be_exact(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            index = fixture.request["extraction_argv"].index("/usr/bin/timeout")
            fixture.request["extraction_argv"][index + 3] = "899"
            fixture.request_path.write_bytes(target.canonical(fixture.request))
            fixture.request_sha = sha(fixture.request_path)
            with self.assertRaisesRegex(target.Refused, "one fixed command"):
                fixture.run()
            self.assertFalse(fixture.attempt.exists())

    def test_hard_gate_failure_stops_before_attempt(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            pressure = lambda: {"load1": 24.1, "mem_available_kib": 16 * 1024 * 1024,
                                "io_some_avg60": 0.5, "io_full_avg60": 0.25}
            with self.assertRaisesRegex(target.Refused, "hard resource gate"):
                fixture.run(pressure=pressure)
            self.assertFalse(fixture.attempt.exists())

    def test_read_error_at_the_gate_keeps_the_samples_already_taken(self):
        calls = []
        def pressure():
            calls.append(1)
            if len(calls) == 2:
                raise OSError("pressure file vanished")
            return {"load1": 1.0, "mem_available_kib": 16 * 1024 * 1024,
                    "io_some_avg60": 0.5, "io_full_avg60": 0.25}
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            with self.assertRaisesRegex(target.Refused, "pressure file vanished; gate samples: .*io_some_avg60"):
                fixture.run(pressure=pressure, sleep=lambda _seconds: None)
            self.assertFalse(fixture.attempt.exists())

    def test_gate_wait_completes_before_extraction_starts(self):
        class Clock:
            def __init__(self):
                self.value = NOW
                self.sleeps = []
            def now(self):
                return self.value
            def sleep(self, seconds):
                self.sleeps.append(seconds)
                self.value += timedelta(seconds=seconds)
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            clock = Clock()
            samples = iter([
                {"load1": 1.0, "mem_available_kib": 16 * 1024 * 1024,
                 "io_some_avg60": 2.1, "io_full_avg60": 1.1},
                {"load1": 1.0, "mem_available_kib": 16 * 1024 * 1024,
                 "io_some_avg60": 0.5, "io_full_avg60": 0.25},
                {"load1": 1.0, "mem_available_kib": 16 * 1024 * 1024,
                 "io_some_avg60": 0.4, "io_full_avg60": 0.2},
            ])
            process_started_at = []
            def process(argv, stdout, stderr, timeout, before_start=None):
                process_started_at.append(clock.value)
                return fixture.process(argv, stdout, stderr, timeout, before_start)
            result = fixture.run(pressure=lambda: next(samples), process=process,
                                 now=clock.now, sleep=clock.sleep)
            self.assertEqual(result["status"], "ENGINEERING_ACCEPTED")
            self.assertEqual(clock.sleeps, [30, 30])
            self.assertEqual(process_started_at, [NOW + timedelta(seconds=60)])

    def test_disk_gate_matches_one_parent_cap_plus_fixed_eight_gib_reserve(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            threshold = fixture.limits["output_cap_bytes"] + target.FIXED_DISK_RESERVE_BYTES
            with self.assertRaisesRegex(target.Refused, "one parent cap plus reserve"):
                fixture.run(disk_free=lambda _path: threshold - 1)
            self.assertFalse(fixture.attempt.exists())

    def test_bad_clock_fields_stop_before_attempt(self):
        cases = [
            ({"server_clock_offset_seconds": -301}, "slower than the margin"),
            ({"server_clock_offset_seconds": -240.0}, "non-integer"),
            ({"server_clock_offset_seconds": False}, "non-integer"),
            ({"clock_safety_margin_seconds": 0}, "safety margin"),
            ({"mainline_time_clock_basis": ""}, "clock basis"),
            ({"server_clock_offset_seconds": 3601}, "implausibly fast"),
        ]
        for changes, message in cases:
            with self.subTest(changes=changes), tempfile.TemporaryDirectory() as root:
                fixture = Fixture(root)
                fixture.rewrite(**changes)
                with self.assertRaisesRegex(target.Refused, message):
                    fixture.run()
                self.assertFalse(fixture.attempt.exists())

    def test_old_hand_adjusted_time_keys_are_refused(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            fixture.rewrite(start_deadline_utc=NOW.isoformat())
            with self.assertRaisesRegex(target.Refused, "schema/identity"):
                fixture.run()
            self.assertFalse(fixture.attempt.exists())

    def test_driver_cutoff_must_equal_the_request_cutoff(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            wrong = (NOW + timedelta(hours=2)).isoformat()
            with self.assertRaisesRegex(target.Refused, "start cutoff differs"):
                fixture.run(cutoff=wrong)
            self.assertFalse(fixture.attempt.exists())

    def test_cutoff_uses_the_server_mainline_basis(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            fixture.rewrite(mainline_time_clock_basis="server",
                            true_start_deadline_utc=(NOW + timedelta(hours=9)).isoformat())
            expected = NOW + timedelta(hours=3, seconds=240 - 2880 - 300)
            result = fixture.run(cutoff=expected.isoformat())
            self.assertEqual(result["status"], "ENGINEERING_ACCEPTED")

    def test_server_clock_at_cutoff_stops_before_attempt(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            at_cutoff = NOW + timedelta(hours=2) - timedelta(seconds=300)
            with self.assertRaisesRegex(target.Refused, "cutoff reached"):
                fixture.run(now=lambda: at_cutoff)
            self.assertFalse(fixture.attempt.exists())

    def test_driver_report_sha_must_equal_the_request_pin(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            with self.assertRaisesRegex(target.Refused, "stat/map report SHA"):
                fixture.run(stat_sha="0" * 64)
            with self.assertRaisesRegex(target.Refused, "stat/map report SHA"):
                fixture.run(map_sha="0" * 64)
            self.assertFalse(fixture.attempt.exists())

    def test_server_report_copy_must_exist_and_match_before_attempt(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            wanted = sha(fixture.stat)
            fixture.stat.write_bytes(b"[]\n")
            with self.assertRaisesRegex(target.Refused, "server copy SHA"):
                fixture.run(stat_sha=wanted)
            self.assertFalse(fixture.attempt.exists())
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            wanted = sha(fixture.map)
            fixture.map.unlink()
            with self.assertRaisesRegex(target.Refused, "missing or a symlink"):
                fixture.run(map_sha=wanted)
            self.assertFalse(fixture.attempt.exists())

    def test_clock_binding_refuses_a_difference_the_cutoff_hides(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            driver_binding = fixture.binding()
            # With a local basis the cutoff does not use the offset, so it stays equal.
            fixture.rewrite(server_clock_offset_seconds=-300)
            with self.assertRaisesRegex(target.Refused, "clock binding differs"):
                fixture.run(binding=driver_binding)
            self.assertFalse(fixture.attempt.exists())

    def test_cutoff_reached_during_the_disk_gate_stops_before_attempt(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            moment = [NOW]
            def slow_disk(_path):
                moment[0] = NOW + timedelta(hours=2)
                return 1 << 50
            processes = []
            with self.assertRaisesRegex(target.Refused, "after the disk gate"):
                fixture.run(now=lambda: moment[0], disk_free=slow_disk,
                            process=lambda *args: processes.append(args))
            self.assertEqual(processes, [])
            self.assertFalse(fixture.attempt.exists())

    def test_cutoff_reached_after_request_copy_stops_before_extraction(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            moment = [NOW]
            real = target.new_file
            def slow_copy(path, raw, what):
                pin = real(path, raw, what)
                moment[0] = NOW + timedelta(hours=2)
                return pin
            processes = []
            with mock.patch.object(target, "new_file", side_effect=slow_copy):
                with self.assertRaisesRegex(target.Refused, "before the extraction started"):
                    fixture.run(now=lambda: moment[0],
                                process=lambda *args: processes.append(args))
            self.assertEqual(processes, [])
            self.assertTrue((fixture.attempt / "remote_worker_request.json").is_file())

    def test_cutoff_reached_inside_the_runner_never_starts_the_extraction(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            moment = [NOW]
            def runner(argv, stdout, stderr, timeout, before_start):
                moment[0] = NOW + timedelta(hours=2)
                return target.bounded_process(argv, stdout, stderr, timeout, before_start)
            with mock.patch.object(target.subprocess, "Popen") as popen:
                with self.assertRaisesRegex(target.Refused, "inside the runner"):
                    fixture.run(now=lambda: moment[0], process=runner)
            popen.assert_not_called()
            self.assertTrue(Path(fixture.request["evidence"]["stdout"]).is_file())

    def test_parent_reference_paths_are_refused_before_any_directory(self):
        for field in ("attempt_root", "role_output_dir"):
            with self.subTest(field=field), tempfile.TemporaryDirectory() as root:
                fixture = Fixture(root)
                other = Path(root) / "other"
                other.mkdir()
                escaping = str(fixture.work.resolve()) + "/../other/new_attempt"
                fixture.rewrite(**{field: escaping})
                with self.assertRaisesRegex(target.Refused, "normalized"):
                    fixture.run()
                self.assertEqual(list(other.iterdir()), [])
                self.assertFalse(fixture.attempt.exists())

    def test_evidence_parent_reference_is_refused(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            evidence = dict(fixture.request["evidence"])
            evidence["stdout"] = str(fixture.attempt.resolve()) + "/../../../outside.bin"
            fixture.rewrite(evidence=evidence)
            with self.assertRaisesRegex(target.Refused, "normalized"):
                fixture.run()
            self.assertFalse(fixture.attempt.exists())

    def test_symlink_ancestor_outside_the_work_root_is_refused(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            other = Path(root) / "other"
            other.mkdir()
            link = fixture.work / "linked"
            link.symlink_to(other)
            fixture.rewrite(attempt_root=str(fixture.work.resolve() / "linked" / "attempt"))
            with self.assertRaisesRegex(target.Refused, "resolves outside"):
                fixture.run()
            self.assertEqual(list(other.iterdir()), [])

    def test_contradictory_or_reordered_wrappers_are_refused(self):
        def duplicate_as(argv):
            argv.insert(argv.index("--as=8589934592") + 1, "--as=17179869184")
        def duplicate_fsize(argv):
            argv.insert(argv.index("--as=8589934592") + 1, "--fsize=999999999999")
        def swap_wrappers(argv):
            first, second = argv.index("/usr/bin/choom"), argv.index("/usr/bin/prlimit")
            argv[first], argv[second] = argv[second], argv[first]
        def drop_prlimit(argv):
            at = argv.index("/usr/bin/prlimit")
            del argv[at:at + 4]
        def extra_tool_argument(argv):
            argv.append("--extra")
        def another_output(argv):
            argv[-1] = "/tmp/elsewhere"
        def extra_environment(argv):
            argv.insert(argv.index("/usr/bin/choom"), "LD_PRELOAD=/tmp/x.so")
        for change in (duplicate_as, duplicate_fsize, swap_wrappers, drop_prlimit,
                       extra_tool_argument, another_output, extra_environment):
            with self.subTest(change=change.__name__), tempfile.TemporaryDirectory() as root:
                fixture = Fixture(root)
                argv = list(fixture.request["extraction_argv"])
                change(argv)
                fixture.rewrite(extraction_argv=argv)
                with self.assertRaisesRegex(target.Refused, "one fixed command"):
                    fixture.run()
                self.assertFalse(fixture.attempt.exists())

    def test_extraction_request_must_name_the_same_role_parent_and_limits(self):
        cases = [
            ({"role": "V0"}, "role/parent/record"),
            ({"parent_logs": ["2021.09.09.09.09.09_veh-09"]}, "role/parent/record"),
            ({"parent_logs": [PARENT, "2021.09.09.09.09.09_veh-09"]}, "role/parent/record"),
            ({"max_records": 109}, "role/parent/record"),
            ({"all_registered_shards_included": False}, "role/parent/record"),
            ({"archive": "train_other"}, "differs from the stat report"),
            ({"db_files": []}, "DB files differ"),
            ({"map_files": {"us-pa": {}}}, "map location"),
            ({"map_files": {"us-ma-boston": {"path": "/maps/y/map.gpkg", "size_bytes": 3000,
                                             "mtime_ns": 22, "version": "9.1"}}}, "map differs"),
            ({"map_files": {"us-ma-boston": {"path": "/maps/x/map.gpkg", "size_bytes": 3000,
                                             "mtime_ns": 23, "version": "9.1"}}}, "map differs"),
        ]
        for changes, message in cases:
            with self.subTest(changes=changes), tempfile.TemporaryDirectory() as root:
                fixture = Fixture(root)
                fixture.rewrite_scope(**changes)
                with self.assertRaisesRegex(target.Refused, message):
                    fixture.run()
                self.assertFalse(fixture.attempt.exists())

    def test_expired_go_is_refused_even_when_it_is_complete(self):
        # select returned, then the process stalled past the wait: 0 start, 5 at select, 11 at accept.
        times = iter([0.0, 5.0, 11.0])
        with mock.patch.object(target.sys, "stdout"), \
                mock.patch.object(target.time, "monotonic", side_effect=lambda: next(times)), \
                mock.patch.object(target.select, "select", return_value=([0], [], [])), \
                mock.patch.object(target.os, "read", return_value=target.GO_LINE):
            with self.assertRaisesRegex(target.Refused, "handshake wait"):
                target.stdio_handshake("a" * 64)

    def test_server_cutoff_reached_during_the_handshake_never_starts_the_extraction(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            moment = [NOW]
            def handshake():
                moment[0] = NOW + timedelta(hours=2)
            def runner(argv, stdout, stderr, timeout, before_start):
                return target.bounded_process(argv, stdout, stderr, timeout, before_start)
            with mock.patch.object(target.subprocess, "Popen") as popen:
                with self.assertRaisesRegex(target.Refused, "after the handshake"):
                    fixture.run(now=lambda: moment[0], process=runner, handshake=handshake)
            popen.assert_not_called()

    def test_request_cannot_widen_the_work_root(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            parent = fixture.work.resolve().parent
            other = parent / "other_project"
            other.mkdir()
            fixture.rewrite(work_root=str(parent), attempt_root=str(other / "new_attempt"))
            with self.assertRaisesRegex(target.Refused, "fixed root"):
                fixture.run()
            self.assertEqual(list(other.iterdir()), [])

    def test_attempt_outside_the_fixed_root_is_refused(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            other = fixture.work.resolve().parent / "other_project"
            other.mkdir()
            fixture.rewrite(attempt_root=str(other / "new_attempt"))
            with self.assertRaisesRegex(target.Refused, "escapes work root"):
                fixture.run()
            self.assertEqual(list(other.iterdir()), [])

    def test_receipt_tool_outside_the_fixed_root_is_refused(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            outside = fixture.work.resolve().parent / "formal_parent_receipt_v3.py"
            outside.write_bytes(fixture.receipt_tool.read_bytes())
            fixture.rewrite(parent_receipt_tool=pin(outside))
            with self.assertRaisesRegex(target.Refused, "parent receipt tool escapes"):
                fixture.run()
            self.assertFalse(fixture.attempt.exists())

    def test_main_runs_from_the_fixed_root(self):
        with tempfile.TemporaryDirectory() as root:
            seen = []
            previous = os.getcwd()
            def fake_run(*_args, **_kwargs):
                seen.append(os.getcwd())
                return {}
            args = ["request.json", "9" * 64, "--parent-log", PARENT, "--attempt-id", "a",
                    "--start-cutoff-utc", NOW.isoformat(), "--stat-report-sha256", "1" * 64,
                    "--map-report-sha256", "2" * 64, "--clock-binding-sha256", "3" * 64]
            for name in target.LIMIT_KEYS:
                args += ["--" + name.replace("_", "-"), "1"]
            real_root = os.path.realpath(root)
            try:
                with mock.patch.object(target, "WORK_ROOT", real_root), \
                        mock.patch.object(target, "run", side_effect=fake_run), \
                        mock.patch.object(target.sys, "stdout"):
                    self.assertEqual(target.main(args), 0)
            finally:
                os.chdir(previous)
            self.assertEqual(seen, [real_root])

    def test_db_file_with_equal_total_bytes_but_other_identity_is_refused(self):
        changes = [{"path": "/data/other_parent_0.db"}, {"mtime_ns": 12},
                   {"parent_log": "2021.09.09.09.09.09_veh-09"}]
        for change in changes:
            with self.subTest(change=change), tempfile.TemporaryDirectory() as root:
                fixture = Fixture(root)
                fixture.rewrite_scope(db_files=[dict(fixture.scope["db_files"][0], **change)])
                with self.assertRaisesRegex(target.Refused, "DB files differ"):
                    fixture.run()
                self.assertFalse(fixture.attempt.exists())

    def test_map_report_must_name_the_requested_map(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            fixture.map.write_bytes(target.canonical({"map": dict(fixture.map_row, mtime_ns=99)}))
            fixture.rewrite(map_report=pin(fixture.map))
            with self.assertRaisesRegex(target.Refused, "map differs from the map report"):
                fixture.run(map_sha=sha(fixture.map))
            self.assertFalse(fixture.attempt.exists())

    def test_map_report_and_stat_report_must_agree(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            stat = json.loads(fixture.stat.read_bytes())
            stat["map_files"][0]["mtime_ns"] = 99
            fixture.stat.write_bytes(target.canonical(stat))
            fixture.rewrite(stat_report=pin(fixture.stat))
            with self.assertRaisesRegex(target.Refused, "map differs from the stat report"):
                fixture.run()
            self.assertFalse(fixture.attempt.exists())

    def test_handshake_runs_last_and_refusal_never_starts_the_extraction(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            seen = []
            def handshake():
                evidence = fixture.request["evidence"]
                seen.append((Path(evidence["stdout"]).exists(), Path(evidence["stderr"]).exists()))
                raise target.Refused("driver refused the start")
            def runner(argv, stdout, stderr, timeout, before_start):
                return target.bounded_process(argv, stdout, stderr, timeout, before_start)
            with mock.patch.object(target.subprocess, "Popen") as popen:
                with self.assertRaisesRegex(target.Refused, "driver refused"):
                    fixture.run(process=runner, handshake=handshake)
            popen.assert_not_called()
            self.assertEqual(seen, [(True, True)])

    def test_handshake_starts_the_extraction_when_it_passes(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            order = []
            def runner(argv, stdout, stderr, timeout, before_start):
                before_start()
                order.append("popen")
                return fixture.process(argv, stdout, stderr, timeout, before_start)
            result = fixture.run(process=runner, handshake=lambda: order.append("handshake"))
            self.assertEqual(order, ["handshake", "popen"])
            self.assertEqual(result["worker_sha256"], sha(target.__file__))

    def test_stdio_handshake_over_real_pipes(self):
        tools = str(Path(__file__).resolve().parent)
        code = ("import sys; sys.path.insert(0, %r); import formal_scaleout_remote_worker_v11 as w\n"
                "w.stdio_handshake('a' * 64)\n" % tools)
        for sent, expected_code in ((target.GO_LINE, 0), (b"SKILLFORMER_NO\n", 1), (b"", 1)):
            with self.subTest(sent=sent):
                done = subprocess.run([sys.executable, "-B", "-c", code], input=sent,
                                      stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30)
                self.assertEqual(done.returncode, expected_code, done.stderr)
                self.assertEqual(done.stdout, target.READY_PREFIX + b"a" * 64 + b"\n")

    def test_stdio_handshake_gives_up_after_the_fixed_wait(self):
        tools = str(Path(__file__).resolve().parent)
        code = ("import sys; sys.path.insert(0, %r); import formal_scaleout_remote_worker_v11 as w\n"
                "w.HANDSHAKE_WAIT_SECONDS = 0.2\nw.stdio_handshake('a' * 64)\n" % tools)
        process = subprocess.Popen([sys.executable, "-B", "-c", code], stdin=subprocess.PIPE,
                                   stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        try:
            self.assertEqual(process.wait(timeout=30), 1)
            self.assertIn(b"did not arrive", process.stderr.read())
        finally:
            process.stdin.close()
            process.stdout.close()
            process.stderr.close()

    def test_extraction_tool_and_control_files_must_match_their_pins(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            fixture.extract_tool.write_text("# changed\n", encoding="utf-8")
            with self.assertRaisesRegex(target.Refused, "extraction tool binding"):
                fixture.run()
            self.assertFalse(fixture.attempt.exists())
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            Path(fixture.request["extraction_controls"]["policy"]["path"]).write_bytes(b"[]\n")
            with self.assertRaisesRegex(target.Refused, "control file SHA differs: policy"):
                fixture.run()
            self.assertFalse(fixture.attempt.exists())
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            control = dict(fixture.request["control_sha256"], freeze="0" * 64)
            fixture.rewrite(control_sha256=control)
            with self.assertRaisesRegex(target.Refused, "control SHA differs: freeze"):
                fixture.run()
            self.assertFalse(fixture.attempt.exists())

    def test_gate_limit_binds_the_success_path(self):
        clock = {"mono": 0.0, "samples": 0}
        def sleep(_seconds):
            clock["mono"] += 15.0
        def pressure():
            # The loop-top check passes at 1,790; this second sample itself ends past 1,800.
            clock["samples"] += 1
            clock["mono"] = 1775.0 if clock["samples"] == 1 else 1805.0
            return {"load1": 1.0, "mem_available_kib": 16 * 1024 * 1024,
                    "io_some_avg60": 0.5, "io_full_avg60": 0.25}
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            processes = []
            with self.assertRaisesRegex(target.Refused, "gate wait limit"):
                fixture.run(pressure=pressure, sleep=sleep, mono=lambda: clock["mono"],
                            process=lambda *args: processes.append(args))
            self.assertEqual(processes, [])
            self.assertFalse(fixture.attempt.exists())

    def test_wait_for_gate_uses_the_monotonic_clock_for_its_limit(self):
        # The wall clock is frozen, as if stepped back; the limit must still fire.
        mono = {"value": 0.0}
        def sleep(seconds):
            mono["value"] += seconds
        def pressure():
            return {"load1": 1.0, "mem_available_kib": 16 * 1024 * 1024,
                    "io_some_avg60": 5.0, "io_full_avg60": 0.25}
        with self.assertRaisesRegex(target.Refused, "gate wait limit"):
            target.wait_for_gate(lambda _stage: None, NOW + timedelta(days=1), lambda: NOW,
                                 lambda: mono["value"], sleep, pressure)
        self.assertGreaterEqual(mono["value"], 1800)

    def test_runner_checks_after_the_output_files_are_open(self):
        with tempfile.TemporaryDirectory() as root:
            stdout, stderr = Path(root) / "stdout", Path(root) / "stderr"
            seen = []
            def before_start():
                seen.append((stdout.exists(), stderr.exists()))
                raise target.Refused("stop")
            with mock.patch.object(target.subprocess, "Popen") as popen:
                with self.assertRaisesRegex(target.Refused, "stop"):
                    target.bounded_process(["/bin/true"], stdout, stderr, 1.0, before_start)
            popen.assert_not_called()
            self.assertEqual(seen, [(True, True)])

    def run_timeout(self, wait_results):
        """Each wait after the first either returns or raises; the first is the parent timeout."""
        class Leader:
            pid = 4242
            returncode = None
            def __init__(self):
                self.waits = iter(["timeout"] + wait_results)
            def wait(self, timeout):
                if next(self.waits) == "timeout":
                    raise target.subprocess.TimeoutExpired(["x"], timeout)
                self.returncode = -15
                return -15
            def poll(self):
                return self.returncode
        sent = []
        with tempfile.TemporaryDirectory() as root:
            with mock.patch.object(target.subprocess, "Popen", return_value=Leader()), \
                    mock.patch.object(target.os, "killpg", side_effect=lambda pid, sig: sent.append(sig)):
                code, timed_out, error = target.bounded_process(
                    ["/bin/true"], Path(root) / "o", Path(root) / "e", 0.01)
        return sent, code, timed_out, error

    def test_gate_failure_output_keeps_the_samples_already_read(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            readings = iter([{"load1": 1.0, "mem_available_kib": 16 * 1024 * 1024,
                              "io_some_avg60": 3.0, "io_full_avg60": 0.25},
                             {"load1": 99.0, "mem_available_kib": 16 * 1024 * 1024,
                              "io_some_avg60": 3.0, "io_full_avg60": 0.25}])
            with self.assertRaises(target.Refused) as caught:
                fixture.run(pressure=lambda: next(readings))
            self.assertIn("hard resource gate", str(caught.exception))
            self.assertIn('"load1": 99.0', str(caught.exception))
            self.assertIn('"load1": 1.0', str(caught.exception))
            self.assertFalse(fixture.attempt.exists())

    def test_timeout_error_includes_the_stop_failure(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            def timeout(_argv, stdout, stderr, _seconds, _before_start=None):
                Path(stdout).write_bytes(b"")
                Path(stderr).write_bytes(b"")
                return None, True, "SIGKILL bounded wait expired"
            with self.assertRaisesRegex(target.Refused, "timed out; stop failure: SIGKILL bounded"):
                fixture.run(process=timeout)

    def test_supervisor_that_exits_on_term_gets_no_further_signal(self):
        sent, code, timed_out, error = self.run_timeout(["exit"])
        self.assertEqual(sent, [target.signal.SIGTERM])
        self.assertTrue(timed_out)
        self.assertIsNone(error)

    def test_supervisor_that_ignores_term_gets_kill(self):
        sent, code, timed_out, error = self.run_timeout(["timeout", "exit"])
        self.assertEqual(sent, [target.signal.SIGTERM, target.signal.SIGKILL])
        self.assertTrue(timed_out)
        self.assertIn("SIGTERM bounded wait expired", error)

    def test_supervisor_that_survives_kill_is_reported_without_more_waiting(self):
        sent, code, timed_out, error = self.run_timeout(["timeout", "timeout"])
        self.assertEqual(sent, [target.signal.SIGTERM, target.signal.SIGKILL])
        self.assertTrue(timed_out)
        self.assertIn("SIGKILL bounded wait expired", error)

    def test_timeout_is_a_refused_parent_even_when_the_supervisor_exits_cleanly(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            def timeout(_argv, stdout, stderr, _seconds, _before_start=None):
                Path(stdout).write_bytes(b"")
                Path(stderr).write_bytes(b"")
                return -15, True, None
            with self.assertRaisesRegex(target.Refused, "timed out"):
                fixture.run(process=timeout)
            self.assertFalse((fixture.attempt / "parent_receipt.json").exists())

    def test_request_copy_change_is_detected_by_reading_it_back(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            def process(argv, stdout, stderr, timeout, before_start=None):
                (fixture.attempt / "remote_worker_request.json").write_bytes(b"{}\n")
                return fixture.process(argv, stdout, stderr, timeout, before_start)
            with self.assertRaisesRegex(target.Refused, "request copy bytes differ"):
                fixture.run(process=process)

    def test_evidence_path_must_not_collide_with_a_worker_file(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            evidence = dict(fixture.request["evidence"])
            evidence["stdout"] = str(fixture.attempt.resolve() / "parent_receipt.json")
            fixture.rewrite(evidence=evidence)
            with self.assertRaisesRegex(target.Refused, "collides"):
                fixture.run()
            self.assertFalse(fixture.attempt.exists())

    def test_gate_samples_are_kept_in_the_attempt(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            result = fixture.run()
            self.assertEqual(json.loads((fixture.attempt / "gate_samples.json").read_bytes()),
                             result["server_gate_samples"])

    def test_process_timeout_is_preserved_and_not_retried(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            def timeout(_argv, stdout, stderr, _seconds, _before_start=None):
                fixture.attempt.mkdir(exist_ok=True)
                Path(stdout).write_bytes(b"")
                Path(stderr).write_bytes(b"")
                return None, True, "bounded KILL wait expired"
            with self.assertRaisesRegex(target.Refused, "timed out"):
                fixture.run(process=timeout)
            self.assertFalse((fixture.attempt / "parent_receipt.json").exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)

