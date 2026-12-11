"""Local-only tests for the adopted-rchar scale-out tool package.

No DB, map, array, server or GPU is touched.  The Linux integration case uses
the real supervisor and the complete fixed wrapper chain against a temporary
synthetic command/output tree.
"""
from __future__ import annotations

import json
import hashlib
import importlib.util
import os
import subprocess
import sys
import tempfile
import unittest
from datetime import timedelta
from pathlib import Path, PurePosixPath

_BOOTSTRAP_TOOLS = Path(__file__).resolve().parent
if str(_BOOTSTRAP_TOOLS) not in sys.path:
    sys.path.insert(0, str(_BOOTSTRAP_TOOLS))

import formal_parent_receipt_v4 as receipt
import formal_rchar_formula_v4 as formula
import formal_scaleout_batch_builder_v3 as builder
import formal_scaleout_driver_v12 as driver
import formal_scaleout_remote_worker_v12 as worker
import proc_io_supervisor_v10 as supervisor
import test_formal_scaleout_batch_builder_v2 as builder_fixture
import test_formal_scaleout_remote_worker_v11 as worker_fixture


TOOLS = Path(__file__).resolve().parent
RUN = TOOLS.parent / "runs" / "SF-OBS-BOUNDARY-20261026-v1" / "local_engineering_batch3"
VALIDATOR = (RUN / "POST_20261101_D0V0_RCHAR_LEDGER_ACCEPTANCE_REVIEW_PACKAGE_V1" /
             "validate_full_batch_acceptance_v3.py")
PLAN = (RUN / "POST_20261101_FULL_BATCH_LEDGER_IMPORT_LOCAL_V1" /
        "formal_full_batch_ledger_plan_v3.py")
FIRST_IMPORT = (RUN / "POST_20261101_FULL_BATCH_LEDGER_IMPORT_LOCAL_V1" /
                "prepare_first_d0_import_v1.py")
FIRST_PLAN_PREPARER = (RUN / "POST_20261101_FULL_SCALE_TOOLS_RCHAR_V4_REVIEW_PACKAGE" /
                       "prepare_first_full_batch_plan_v1.py")


class RcharFormulaTests(unittest.TestCase):
    def test_formula_is_identical_in_driver_and_supervisor(self):
        limits = driver.derive_limits("D0", 100, 1234567, 7654321)
        expected = formula.rchar_limit_bytes(1234567, 7654321, limits["max_records"])
        self.assertEqual(limits["rchar_limit"], expected)
        observed = supervisor.derived_limits(1234567, 7654321,
                                             limits["max_records"], 999999)
        self.assertEqual(observed["rchar"], expected)
        self.assertEqual(observed["read_bytes"],
                         formula.physical_read_limit_bytes(1234567, 7654321))
        self.assertEqual(driver.GATE_VALUES["start_io_some_avg60_max"], 2.0)
        self.assertEqual(driver.GATE_VALUES["start_io_full_avg60_max"], 1.0)

    def test_worker_command_binds_max_records_to_supervisor(self):
        work = PurePosixPath("/mnt/disk1/thsxw/skillformer_obs_boundary_v1")
        attempt = work / "runs" / "synthetic" / "parent"
        role_dir = attempt / "formal_output" / "D0"
        limits = driver.derive_limits("D0", 100, 1234567, 7654321)
        value = {"supervisor_tool": {"path": str(work / "tools" / "proc_io_supervisor_v10.py")},
                 "extraction_tool": {"path": str(work / "tools" / "formal_data_extract_v5.py")},
                 "extraction_controls": {
                     name: {"path": str(work / (name + ".in")), "sha256": "a" * 64}
                     for name in worker.CONTROL_NAMES}}
        evidence = {"supervisor_receipt": str(attempt / "receipt.json"),
                    "gnu_time": str(attempt / "time.txt")}
        argv = worker.expected_extraction_argv(value, limits, work, attempt, role_dir, evidence)
        index = argv.index("--max-records")
        self.assertEqual(argv[index + 1], str(limits["max_records"]))
        self.assertLess(index, argv.index("--output-bytes-limit"))

    def test_worker_rejects_old_formula_before_opening_request_files(self):
        limits = driver.derive_limits("D0", 100, 1234567, 7654321)
        limits["rchar_limit"] -= formula.RECORD_TERM_BYTES_PER_MAX_RECORD * limits["max_records"]
        with self.assertRaisesRegex(worker.Refused, "adopted rchar"):
            worker.validate_request({}, limits, "x", "x", "x", "x")

    def test_builder_is_wired_only_to_new_versioned_modules(self):
        self.assertIs(builder.driver, driver)
        self.assertIs(builder.worker, worker)
        self.assertEqual(builder.driver.derive_limits("V0", 50, 1, 1)["rchar_limit"],
                         formula.rchar_limit_bytes(1, 1, 58))

    @unittest.skipUnless(sys.platform.startswith("linux"), "worker path checks require Linux")
    def test_generated_request_passes_real_v12_worker_validation(self):
        with tempfile.TemporaryDirectory() as temp:
            bundle = builder_fixture.Bundle(temp)
            fixture_helpers = builder_fixture.BuilderTests()
            server, sources = fixture_helpers.server_copy(temp, bundle)
            parent = builder_fixture.CALIBRATION[0][1]
            batch = bundle.batch("D0", [parent], bundle.ledger("D0"))
            result = builder.build(sources, batch, bundle.work / "bundle", work=str(server))
            for row in json.loads(Path(result["upload_list"]["path"]).read_bytes())["files"]:
                remote = Path(row["remote"])
                remote.parent.mkdir(parents=True, exist_ok=True)
                remote.write_bytes(Path(row["local"]).read_bytes())
            plan = json.loads(Path(result["plan"]["path"]).read_bytes())
            job = plan["jobs"][0]
            value = json.loads(Path(job["worker_request"]["path"]).read_bytes())
            limits = value["expected_limits"]
            cutoff = worker.compute_start_cutoff(
                builder_fixture.NOW + timedelta(hours=8),
                builder_fixture.NOW + timedelta(hours=12), "local", -240)
            binding = worker.clock_binding_sha256(
                builder_fixture.NOW + timedelta(hours=8),
                builder_fixture.NOW + timedelta(hours=12), "local", -240, 300)
            old_root = worker._v11.WORK_ROOT
            worker._v11.WORK_ROOT = str(server)
            try:
                _, _, role_dir, observed_cutoff = worker.validate_request(
                    value, limits, cutoff.isoformat(), plan["stat_report"]["sha256"],
                    plan["map_reports"]["boston"]["sha256"], binding)
            finally:
                worker._v11.WORK_ROOT = old_root
            self.assertEqual(role_dir.name, "D0")
            self.assertEqual(observed_cutoff, cutoff)
            self.assertEqual(limits["rchar_limit"], formula.rchar_limit_bytes(
                limits["shard_bytes"], limits["map_bytes"], limits["max_records"]))

    def test_v12_worker_emits_v4_receipt_spec_and_v12_identity(self):
        old_target = worker_fixture.target
        worker_fixture.target = worker
        try:
            with tempfile.TemporaryDirectory() as temp:
                fixture = worker_fixture.Fixture(temp)
                fixture.limits["rchar_limit"] = formula.rchar_limit_bytes(
                    fixture.limits["shard_bytes"], fixture.limits["map_bytes"],
                    fixture.limits["max_records"])
                fixture.request["expected_limits"] = dict(fixture.limits)
                fixture.request["extraction_argv"] = worker.expected_extraction_argv(
                    fixture.request, fixture.limits, fixture.work.resolve(),
                    fixture.attempt.resolve(), fixture.role_dir.resolve(),
                    fixture.request["evidence"])
                fixture.rewrite()
                old_root = worker._v11.WORK_ROOT
                worker._v11.WORK_ROOT = str(fixture.work.resolve())
                try:
                    result = fixture.run()
                finally:
                    worker._v11.WORK_ROOT = old_root
                spec = json.loads((fixture.attempt / "parent_receipt_spec.json").read_bytes())
                self.assertEqual(spec["schema"], "skillformer_parent_receipt_spec_v4")
                self.assertEqual(spec["expected_limits"]["max_records"],
                                 fixture.limits["max_records"])
                self.assertEqual(result["worker_sha256"], worker.sha256_file(worker.__file__))
                self.assertTrue((fixture.attempt / "parent_receipt.json").is_file())
        finally:
            worker_fixture.target = old_target


@unittest.skipUnless(sys.platform.startswith("linux"), "real wrapper chain requires Linux")
class CompleteWrapperChainTests(unittest.TestCase):
    def test_supervisor_nice_timeout_env_choom_prlimit_time_and_spawn(self):
        with tempfile.TemporaryDirectory() as temp:
            work = Path(temp).resolve()
            output = work / "output"
            record = work / "supervisor_receipt.json"
            gnu = work / "gnu_time.txt"
            spawn_code = ("import pathlib;pathlib.Path(%r).write_bytes(b'ok')"
                          % str(output / "spawn.txt"))
            child_code = (
                "import pathlib,subprocess,sys;"
                "p=pathlib.Path(%r);p.mkdir();"
                "subprocess.run([sys.executable,'-I','-B','-c',%r],check=True)"
                % (str(output), spawn_code))
            max_records = 17
            command = [
                "/usr/bin/nice", "-n", "19", sys.executable, "-I", "-B",
                str(TOOLS / "proc_io_supervisor_v10.py"),
                "--record", str(record), "--output-root", str(output),
                "--work-root", str(work), "--shard-bytes", str(1 << 20),
                "--map-bytes", str(1 << 20), "--max-records", str(max_records),
                "--output-bytes-limit", str(16 << 20), "--poll-seconds", "0.02",
                "--term-grace-seconds", "0.2", "--residual-grace-seconds", "0.5",
                "--kill-grace-seconds", "0.5", "--",
                "/usr/bin/nice", "-n", "19", "/usr/bin/timeout", "-k", "5", "30",
                "/usr/bin/env", "-i", "PATH=/usr/bin:/bin", "LANG=C.UTF-8",
                "LC_ALL=C.UTF-8", "HOME=" + str(work), "TMPDIR=" + str(work),
                "CUDA_VISIBLE_DEVICES=", "OMP_NUM_THREADS=1", "MKL_NUM_THREADS=1",
                "OPENBLAS_NUM_THREADS=1", "/usr/bin/choom", "-n", "1000", "--",
                "/usr/bin/prlimit", "--as=%d" % (8 << 30), "--fsize=%d" % (64 << 20), "--",
                "/usr/bin/time", "-v", "-o", str(gnu),
                sys.executable, "-I", "-B", "-c", child_code,
            ]
            result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                    timeout=45, check=False)
            self.assertEqual(result.returncode, 0, result.stderr.decode("utf-8", "replace"))
            value = json.loads(record.read_bytes())
            self.assertEqual(value["schema"], "skillformer_proc_io_supervisor_receipt_v6")
            self.assertEqual(value["max_records"], max_records)
            self.assertEqual(value["rchar_formula_version"], formula.FORMULA_VERSION)
            self.assertTrue(value["final_measurement_complete"])
            self.assertTrue(value["group_clear"])
            self.assertEqual(value["status"], "completed")
            cumulative, records = receipt.validate_supervisor(value, {
                "shard_bytes": 1 << 20,
                "map_bytes": 1 << 20,
                "max_records": max_records,
                "read_bytes": formula.physical_read_limit_bytes(1 << 20, 1 << 20),
                "rchar": formula.rchar_limit_bytes(1 << 20, 1 << 20, max_records),
                "output_bytes": 16 << 20,
            })
            self.assertGreaterEqual(cumulative["rchar"], 0)
            self.assertTrue(records)
            self.assertEqual((output / "spawn.txt").read_bytes(), b"ok")
            self.assertTrue(gnu.is_file())


class IsolatedStartupTests(unittest.TestCase):
    def run_start(self, path, expected_codes):
        result = subprocess.run([sys.executable, "-I", "-B", str(path)],
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                timeout=20, check=False)
        combined = result.stdout + result.stderr
        self.assertIn(result.returncode, expected_codes, combined.decode("utf-8", "replace"))
        self.assertNotIn(b"ModuleNotFoundError", combined)
        self.assertNotIn(b"ImportError", combined)

    def test_all_new_entry_points_start_under_isolation(self):
        cases = [
            (TOOLS / "formal_rchar_formula_v4.py", {0}),
            (TOOLS / "formal_scaleout_driver_v12.py", {2}),
            (TOOLS / "formal_scaleout_remote_worker_v12.py", {2}),
            (TOOLS / "proc_io_supervisor_v10.py", {2}),
            (TOOLS / "formal_parent_receipt_v4.py", {2}),
            (TOOLS / "formal_scaleout_batch_builder_v3.py", {2}),
            (TOOLS / "prepare_scaleout_batch_v2.py", {2}),
            (VALIDATOR, {2}),
            (PLAN, {2}),
            (FIRST_IMPORT, {2}),
            (FIRST_PLAN_PREPARER, {2}),
        ]
        for path, codes in cases:
            with self.subTest(path=path.name):
                self.run_start(path, codes)


class AcceptanceValidatorFormulaTests(unittest.TestCase):
    def load_validator(self):
        spec = importlib.util.spec_from_file_location("acceptance_v3_under_test", VALIDATOR)
        self.assertIsNotNone(spec)
        self.assertIsNotNone(spec.loader)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module

    def test_validator_accepts_new_formula_and_rejects_old_formula(self):
        target = self.load_validator()
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp).resolve()
            parent = "2021.01.01.00.00.00_veh-01"
            max_records = 108
            shard, map_size = 1000, 3000
            rchar_limit = formula.rchar_limit_bytes(shard, map_size, max_records)
            read_limit = formula.physical_read_limit_bytes(shard, map_size)
            limits = {
                "schema": "skillformer_parent_hard_limits_v1",
                "contract_id": target.CONTRACT,
                "role": "D0", "parent_log": parent, "attempt_id": "attempt-1",
                "fsize_bytes": 50331648, "grid_points": 100,
                "map_bytes": map_size, "max_records": max_records,
                "output_cap_bytes": 100663296, "per_record_bytes": 171208,
                "rchar_limit": rchar_limit, "read_bytes_limit": read_limit,
                "shard_bytes": shard,
            }
            path = root / "limits.json"
            raw = target.v1.canonical(limits)
            path.write_bytes(raw)
            row = {"limits": {"path": str(path),
                              "sha256": hashlib.sha256(raw).hexdigest()},
                   "attempt_id": "attempt-1"}
            receipt_value = {
                "limits": {"shard_bytes": shard, "map_bytes": map_size,
                           "read_bytes": read_limit, "rchar": rchar_limit,
                           "output_bytes": 100663296},
                "rchar_formula": {"version": formula.FORMULA_VERSION,
                                  "max_records": max_records,
                                  "record_term_bytes_per_max_record":
                                      formula.RECORD_TERM_BYTES_PER_MAX_RECORD},
                "resource": {"rchar": 100, "rchar_limit_ratio": 100 / rchar_limit,
                             "read_bytes": 50, "read_limit_ratio": 50 / read_limit,
                             "output_bytes": 25,
                             "output_limit_ratio": 25 / 100663296,
                             "max_rss_kib": 1000,
                             "gnu_time": {"exit_status": 0,
                                          "wall_clock_text": "0:01.00"}},
            }
            observed, _, _ = target.validate_limits_and_receipt(
                row, receipt_value, "D0", parent)
            self.assertEqual(observed["rchar_limit"], rchar_limit)
            old = dict(limits)
            old["rchar_limit"] = formula.old_baseline_bytes(shard, map_size)
            old_raw = target.v1.canonical(old)
            path.write_bytes(old_raw)
            row["limits"]["sha256"] = hashlib.sha256(old_raw).hexdigest()
            old_receipt = json.loads(json.dumps(receipt_value))
            old_receipt["limits"]["rchar"] = old["rchar_limit"]
            old_receipt["resource"]["rchar_limit_ratio"] = 100 / old["rchar_limit"]
            with self.assertRaisesRegex(target.Refused, "adopted v4"):
                target.validate_limits_and_receipt(row, old_receipt, "D0", parent)


if __name__ == "__main__":
    unittest.main(verbosity=2)
