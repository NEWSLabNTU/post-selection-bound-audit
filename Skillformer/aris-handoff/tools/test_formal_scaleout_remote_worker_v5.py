from __future__ import annotations

import hashlib
import json
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest import mock

import formal_scaleout_remote_worker_v5 as target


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
        self.stat = self.work / "evidence" / "stat.json"
        self.stat.parent.mkdir()
        self.stat.write_bytes(b"{}\n")
        self.map = self.work / "evidence" / "map.json"
        self.map.write_bytes(b"{}\n")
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
        argv = [
            "/usr/bin/nice", "-n", "19", sys_executable(), "-E", "-s", "-B",
            str(self.supervisor.resolve()), "--record", evidence["supervisor_receipt"],
            "--output-root", str((self.attempt / "formal_output").resolve()),
            "--work-root", str(self.attempt.resolve()), "--shard-bytes", "1000",
            "--map-bytes", "3000", "--output-bytes-limit", str(limits["output_cap_bytes"]), "--",
            "/usr/bin/nice", "-n", "19", "/usr/bin/timeout", "-k", "5", "900",
            "/usr/bin/env", "-i", "PATH=/usr/bin:/bin", "/usr/bin/choom", "-n", "1000", "--",
            "/usr/bin/prlimit", "--as=8589934592", "--fsize=50331648", "--",
            "/usr/bin/time", "-v", "-o", evidence["gnu_time"],
            sys_executable(), "-E", "-s", "-B", "/synthetic/formal_data_extract_v5.py",
        ]
        self.request = {
            "schema": "skillformer_scaleout_remote_worker_request_v4",
            "contract_id": target.CONTRACT, "role": "D0", "parent_log": PARENT,
            "attempt_id": "attempt-1", "work_root": str(self.work.resolve()),
            "attempt_root": str(self.attempt.resolve()), "role_output_dir": str(self.role_dir.resolve()),
            "expected_limits": limits, "extraction_argv": argv, "evidence": evidence,
            "stat_report": pin(self.stat), "map_report": pin(self.map),
            "control_sha256": {"policy": "1" * 64, "freeze": "2" * 64,
                               "parents": "3" * 64, "request": "4" * 64,
                               "contract": "5" * 64},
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

    def run(self, pressure=None, process=None, now=None, sleep=None, disk_free=None,
            cutoff=None, stat_sha=None, map_sha=None, binding=None, driver_now=None):
        pressure = pressure or (lambda: {"load1": 1.0,
                                         "mem_available_kib": 16 * 1024 * 1024,
                                         "io_some_avg60": 0.5, "io_full_avg60": 0.25})
        return target.run(
            str(self.request_path.resolve()), self.request_sha, self.limits,
            expected_start_cutoff=cutoff or self.cutoff(),
            expected_stat_sha=stat_sha or sha(self.stat),
            expected_map_sha=map_sha or sha(self.map),
            expected_clock_binding=binding or self.binding(),
            driver_now=driver_now or (NOW + timedelta(seconds=239)).isoformat(),
            expected_parent=PARENT, expected_attempt="attempt-1",
            now_fn=now or (lambda: NOW), sleep_fn=sleep or (lambda _seconds: None),
            pressure_fn=pressure, disk_free_fn=disk_free or (lambda _path: 1 << 50),
            process_fn=process or self.process)


def sys_executable():
    import sys
    return str(Path(sys.executable).resolve())


class RemoteWorkerV5Tests(unittest.TestCase):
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
            with self.assertRaisesRegex(target.Refused, "limit/evidence"):
                fixture.run()
            self.assertFalse(fixture.attempt.exists())

    def test_address_space_limit_must_be_exact(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            index = fixture.request["extraction_argv"].index("--as=8589934592")
            fixture.request["extraction_argv"][index] = "--as=8589934591"
            fixture.request_path.write_bytes(target.canonical(fixture.request))
            fixture.request_sha = sha(fixture.request_path)
            with self.assertRaisesRegex(target.Refused, "address-space"):
                fixture.run()
            self.assertFalse(fixture.attempt.exists())

    def test_inner_timeout_values_must_be_exact(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            index = fixture.request["extraction_argv"].index("/usr/bin/timeout")
            fixture.request["extraction_argv"][index + 3] = "899"
            fixture.request_path.write_bytes(target.canonical(fixture.request))
            fixture.request_sha = sha(fixture.request_path)
            with self.assertRaisesRegex(target.Refused, "inner timeout"):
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
                fixture.run(now=lambda: at_cutoff,
                            driver_now=(at_cutoff + timedelta(seconds=239)).isoformat())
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

    def test_live_clock_slower_than_the_margin_stops_before_the_gate(self):
        pressure_calls = []
        def pressure():
            pressure_calls.append(1)
            return {"load1": 1.0, "mem_available_kib": 16 * 1024 * 1024,
                    "io_some_avg60": 0.5, "io_full_avg60": 0.25}
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            with self.assertRaisesRegex(target.Refused, "may be slower than the margin"):
                fixture.run(pressure=pressure,
                            driver_now=(NOW + timedelta(seconds=271)).isoformat())
            self.assertEqual(pressure_calls, [])
            self.assertFalse(fixture.attempt.exists())

    def test_live_clock_far_from_the_recorded_offset_is_refused(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            with self.assertRaisesRegex(target.Refused, "differs from the recorded offset"):
                fixture.run(driver_now=(NOW + timedelta(seconds=179)).isoformat())
            self.assertFalse(fixture.attempt.exists())

    def test_live_clock_bounds(self):
        self.assertEqual(target.check_live_clock(NOW + timedelta(seconds=270), NOW, -240), -270)
        with self.assertRaises(target.Refused):
            target.check_live_clock(NOW + timedelta(seconds=270, milliseconds=1), NOW, -240)
        self.assertEqual(target.check_live_clock(NOW + timedelta(seconds=180), NOW, -240), -180)
        with self.assertRaises(target.Refused):
            target.check_live_clock(NOW + timedelta(seconds=179), NOW, -240)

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

    def test_live_clock_is_sampled_before_the_request_is_validated(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = Fixture(root)
            moment = [NOW]
            real = target.validate_request
            def slow_validation(*args):
                moment[0] = NOW + timedelta(seconds=61)
                return real(*args)
            # 61 s of validation must not count: the live offset stays about -239.
            with mock.patch.object(target, "validate_request", side_effect=slow_validation):
                result = fixture.run(now=lambda: moment[0])
            self.assertEqual(result["status"], "ENGINEERING_ACCEPTED")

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

