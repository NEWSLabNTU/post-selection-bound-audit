"""Local synthetic tests for the bounded gate-wait toolchain.

The Linux cases exercise the real v13 worker request validation and run path.
No server, DB, map contents, mini data, arrays or GPU are used.
"""
from __future__ import annotations

import tempfile
import unittest
from datetime import timedelta
from pathlib import Path
from unittest import mock

import sys

TOOLS = Path(__file__).resolve().parent
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import formal_scaleout_driver_v13 as driver
import formal_scaleout_remote_worker_v13 as worker
import prepare_scaleout_batch_v3 as preparer
import test_formal_scaleout_batch_builder_v2 as builder_fixture
import test_formal_scaleout_remote_worker_v11 as worker_fixture


GOOD = {"load1": 1.0, "mem_available_kib": 16 * 1024 * 1024,
        "io_some_avg60": 0.5, "io_full_avg60": 0.25}
HARD_LOAD_FAIL = dict(GOOD, load1=24.01)


class FakeClock:
    def __init__(self):
        self.elapsed = 0.0
        self.sleeps = []

    def mono(self):
        return self.elapsed

    def now(self):
        return worker_fixture.NOW + timedelta(seconds=self.elapsed)

    def sleep(self, seconds):
        self.sleeps.append(seconds)
        self.elapsed += seconds


def release_sample(sample, at):
    hard, conservative = worker.gate_flags(sample)
    return {"at_utc": at, **sample, "hard_pass": hard,
            "conservative_pass": conservative}


class GateWaitUnitTests(unittest.TestCase):
    def test_all_thresholds_and_start_conditions_are_unchanged(self):
        self.assertEqual(worker.GATES["hard_load1_max"], 24.0)
        self.assertEqual(worker.GATES["mem_available_kib_min"], 8 * 1024 * 1024)
        self.assertEqual(worker.GATES["hard_io_some_avg60_max"], 10.0)
        self.assertEqual(worker.GATES["hard_io_full_avg60_max"], 5.0)
        self.assertEqual(worker.GATES["start_io_some_avg60_max"], 2.0)
        self.assertEqual(worker.GATES["start_io_full_avg60_max"], 1.0)
        self.assertEqual(worker.GATES["consecutive_start_samples"], 2)
        self.assertEqual(worker.GATES["sample_interval_seconds"], 30)
        self.assertEqual(worker.GATES["max_gate_wait_seconds"], 1800)
        boundary = {"load1": 24.0, "mem_available_kib": 8 * 1024 * 1024,
                    "io_some_avg60": 2.0, "io_full_avg60": 1.0}
        self.assertEqual(worker.gate_flags(boundary), (True, True))
        for changed in (
                dict(boundary, load1=24.0001),
                dict(boundary, mem_available_kib=8 * 1024 * 1024 - 1),
                dict(boundary, io_some_avg60=10.0001),
                dict(boundary, io_full_avg60=5.0001)):
            self.assertFalse(worker.gate_flags(changed)[0])

    def test_hard_failure_then_recovery_releases_after_two_good_samples(self):
        clock = FakeClock()
        pressures = iter((HARD_LOAD_FAIL, GOOD, GOOD))
        samples = []
        result = worker.wait_for_gate(
            lambda _stage: None, worker_fixture.NOW + timedelta(hours=2),
            clock.now, clock.mono, clock.sleep, lambda: next(pressures), samples)
        self.assertIs(result, samples)
        self.assertEqual(clock.sleeps, [30, 30])
        self.assertEqual([row["hard_pass"] for row in samples], [False, True, True])
        self.assertTrue(all(row["conservative_pass"] for row in samples))

    def test_driver_accepts_truthful_waiting_failures_and_only_final_release_pair(self):
        rows = [release_sample(HARD_LOAD_FAIL, "2026-11-01T00:00:00+00:00"),
                release_sample(GOOD, "2026-11-01T00:00:30+00:00"),
                release_sample(GOOD, "2026-11-01T00:01:00+00:00")]
        self.assertIs(driver.validate_remote_gate_samples(rows), rows)
        dishonest = [dict(row) for row in rows]
        dishonest[0]["hard_pass"] = True
        with self.assertRaisesRegex(driver.Refused, "flags"):
            driver.validate_remote_gate_samples(dishonest)
        no_release = [rows[1], rows[0]]
        with self.assertRaisesRegex(driver.Refused, "final release"):
            driver.validate_remote_gate_samples(no_release)


class SyntheticBatchPreparationTests(unittest.TestCase):
    def test_v3_preparer_builds_v13_plan_and_waiting_control_script(self):
        with tempfile.TemporaryDirectory() as root:
            bundle = builder_fixture.Bundle(root)
            sources = bundle.sources
            remote = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v4_v2"
            sources["remote_tools"].update({
                "worker": {"path": remote + "/formal_scaleout_remote_worker_v13.py",
                           "sha256": worker.sha256_file(worker.__file__)},
                "supervisor": {"path": remote + "/proc_io_supervisor_v10.py",
                               "sha256": worker.sha256_file(TOOLS / "proc_io_supervisor_v10.py")},
                "receipt": {"path": remote + "/formal_parent_receipt_v4.py",
                            "sha256": worker.sha256_file(TOOLS / "formal_parent_receipt_v4.py")},
            })
            parent = builder_fixture.CALIBRATION[0][1]
            batches = bundle.work / "synthetic_batches"
            batches.mkdir()
            spec = {
                "schema": "skillformer_scaleout_batch_request_spec_v1",
                "batch_id": "gatewaitsynthetic", "role": "D0", "parents": [parent],
                "clock_offset_measurement": bundle.clock,
                "true_start_deadline_utc":
                    (builder_fixture.NOW + timedelta(hours=8)).isoformat(),
                "true_next_mainline_action_utc":
                    (builder_fixture.NOW + timedelta(hours=12)).isoformat(),
                "mainline_time_clock_basis": "local",
                "policy_expires_at": "2026-12-31T23:00:00+08:00",
            }
            result = preparer.prepare(spec, sources, root=batches,
                                      created_at=builder_fixture.NOW.isoformat())
            batch = batches / "gatewaitsynthetic"
            plan = __import__("json").loads((batch / "bundle" / "plan.json").read_bytes())
            script = (batch / "control_upload.sh").read_text(encoding="ascii")
            self.assertEqual(result["driver_sha256"], worker.sha256_file(driver.__file__))
            self.assertEqual(plan["remote_worker"]["path"],
                             sources["remote_tools"]["worker"]["path"])
            self.assertEqual(plan["remote_worker"]["sha256"],
                             sources["remote_tools"]["worker"]["sha256"])
            self.assertEqual(plan["remote_worker"]["python"],
                             sources["remote_tools"]["python"])
            self.assertLess(script.index("\nread_pressure\n"),
                            script.index("\numask 077\nmkdir -m 700"))
            self.assertIn("PREFLIGHT_TIMEOUT samples=%s elapsed_seconds=%s", script)
            self.assertIn("gate_elapsed_seconds\" -ge 1800", script)


@unittest.skipUnless(__import__("sys").platform.startswith("linux"),
                     "real worker path rules require Linux")
class RealWorkerGateWaitTests(unittest.TestCase):
    def setUp(self):
        self.old_target = worker_fixture.target
        worker_fixture.target = worker

    def tearDown(self):
        worker_fixture.target = self.old_target

    @staticmethod
    def make_fixture(root):
        fixture = worker_fixture.Fixture(root)
        fixture.limits["rchar_limit"] = worker.rchar_formula.rchar_limit_bytes(
            fixture.limits["shard_bytes"], fixture.limits["map_bytes"],
            fixture.limits["max_records"])
        fixture.request["expected_limits"] = dict(fixture.limits)
        fixture.request["extraction_argv"] = worker.expected_extraction_argv(
            fixture.request, fixture.limits, fixture.work.resolve(),
            fixture.attempt.resolve(), fixture.role_dir.resolve(),
            fixture.request["evidence"])
        fixture.rewrite()
        return fixture

    def run_with_effective_root(self, fixture, **kwargs):
        effective = worker._v12._v11
        with mock.patch.object(effective, "WORK_ROOT", str(fixture.work.resolve())):
            return fixture.run(**kwargs)

    def test_real_worker_waits_then_starts_extraction_and_preserves_samples(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = self.make_fixture(root)
            clock = FakeClock()
            pressures = iter((HARD_LOAD_FAIL, GOOD, GOOD))
            process_calls = []

            def process(argv, stdout, stderr, timeout, before_start=None):
                process_calls.append(clock.elapsed)
                if before_start is not None:
                    before_start()
                return fixture.process(argv, stdout, stderr, timeout)

            result = self.run_with_effective_root(
                fixture, pressure=lambda: next(pressures), process=process,
                now=clock.now, mono=clock.mono, sleep=clock.sleep)
            self.assertEqual(result["status"], "ENGINEERING_ACCEPTED")
            self.assertEqual(process_calls, [60.0])
            self.assertEqual([row["hard_pass"] for row in result["server_gate_samples"]],
                             [False, True, True])

    def test_real_worker_times_out_without_attempt_or_extraction(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = self.make_fixture(root)
            clock = FakeClock()
            process_calls = []
            with self.assertRaisesRegex(worker.Refused, "wait limit reached") as caught:
                self.run_with_effective_root(
                    fixture, pressure=lambda: HARD_LOAD_FAIL,
                    process=lambda *args: process_calls.append(args),
                    now=clock.now, mono=clock.mono, sleep=clock.sleep)
            self.assertEqual(process_calls, [])
            self.assertFalse(fixture.attempt.exists())
            self.assertEqual(clock.elapsed, 1800.0)
            self.assertEqual(str(caught.exception).count('"hard_pass": false'), 60)


if __name__ == "__main__":
    unittest.main(verbosity=2)
