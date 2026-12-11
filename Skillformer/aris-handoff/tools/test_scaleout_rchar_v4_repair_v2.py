"""Synthetic-only regression tests for the post-review rchar-v4 repair.

No server, DB, map, mini dataset, numeric production array, GPU, or real policy
is touched.  On Linux the existing synthetic extractor fixture is driven by the
real worker v12, supervisor v10/v9 chain, and receipt v4/v3 chain.
"""
from __future__ import annotations

import hashlib
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock


TOOLS = Path(__file__).resolve().parent
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import formal_parent_receipt_v3 as receipt_v3
import formal_parent_receipt_v4 as receipt_v4
import formal_rchar_formula_v4 as formula
import formal_scaleout_driver_v12 as driver_v12
import formal_scaleout_remote_worker_v12 as worker_v12
import proc_io_supervisor_v10 as supervisor_v10
import scaleout_batch_runner_v2 as runner_v2
import test_formal_scaleout_remote_worker_v11 as base_fixture
import test_formal_scaleout_worker_v11_real_chain as chain_fixture
import test_formal_scaleout_worker_v11_real_receipt as receipt_fixture


class DependencyPinTests(unittest.TestCase):
    def test_each_runtime_wrapper_rejects_changed_dependency_bytes(self):
        cases = (
            (driver_v12, driver_v12.DRIVER_V11_SHA256),
            (worker_v12, worker_v12.WORKER_V11_SHA256),
            (supervisor_v10, supervisor_v10.SUPERVISOR_V9_SHA256),
            (receipt_v4, receipt_v4.RECEIPT_V3_SHA256),
        )
        with tempfile.TemporaryDirectory() as temp:
            changed = Path(temp) / "changed.py"
            changed.write_bytes(b"# deliberately changed\n")
            for module, expected in cases:
                with self.subTest(module=module.__name__), self.assertRaisesRegex(
                        RuntimeError, "SHA-256 mismatch"):
                    module._verified_bytes(changed, expected)

    def test_each_runtime_wrapper_pins_the_same_formula_bytes(self):
        actual = hashlib.sha256((TOOLS / "formal_rchar_formula_v4.py").read_bytes()).hexdigest()
        self.assertEqual(actual, formula.__file__ and driver_v12.RCHAR_FORMULA_V4_SHA256)
        self.assertEqual(actual, worker_v12.RCHAR_FORMULA_V4_SHA256)
        self.assertEqual(actual, supervisor_v10.RCHAR_FORMULA_V4_SHA256)
        self.assertEqual(actual, receipt_v4.RCHAR_FORMULA_V4_SHA256)


class RunnerV2Tests(unittest.TestCase):
    def policy(self, root, approved_driver):
        value = {
            "scaleout_batch_synthetic": {
                "schema": runner_v2._v1.ENTRY_SCHEMA,
                "batch_id": "synthetic",
                "active_action": "batch-extract",
                "execution_forbidden": False,
                "approved_runner_sha256": runner_v2._v1.sha256_file(runner_v2.__file__),
                "approved_driver_sha256": approved_driver,
                "approved_plan_sha256": "a" * 64,
                "runner_action_execution_authorized": True,
                "server_connection_authorized": True,
                "server_write_authorized": True,
                "batch_driver_execution_authorized": True,
                "formal_extraction_authorized": True,
                "real_data_read_authorized": True,
                "actions": {"batch-extract": {"active_approval": {}, "attempts_started": 1}},
            }
        }
        path = root / "policy.json"
        path.write_text(json.dumps(value), encoding="utf-8")
        return path

    def test_wrong_approved_driver_reaches_sha_gate_before_run_batch(self):
        called = []

        class FakeDriver:
            __file__ = str(TOOLS / "formal_scaleout_driver_v12.py")

            @staticmethod
            def run_batch(*_args):
                called.append(True)
                raise AssertionError("run_batch must remain unreachable")

        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            policy = self.policy(root, "0" * 64)
            old_policy, old_root = runner_v2._v1.POLICY, runner_v2._v1.BATCHES_ROOT
            runner_v2._v1.POLICY, runner_v2._v1.BATCHES_ROOT = policy, root
            try:
                with mock.patch.object(runner_v2, "load_driver", return_value=FakeDriver), \
                        self.assertRaisesRegex(runner_v2._v1.Refused, "pinned v12"):
                    runner_v2.batch_extract("synthetic")
            finally:
                runner_v2._v1.POLICY, runner_v2._v1.BATCHES_ROOT = old_policy, old_root
            self.assertEqual(called, [])

    def test_runner_loader_returns_the_exact_v12_driver(self):
        loaded = runner_v2.load_driver()
        self.assertEqual(runner_v2._v1.sha256_file(loaded.__file__),
                         runner_v2.DRIVER_V12_SHA256)
        limits = loaded.derive_limits("D0", 100, 1234, 5678)
        self.assertEqual(limits["rchar_limit"], formula.rchar_limit_bytes(
            1234, 5678, limits["max_records"]))

    def test_matching_driver_sha_reaches_run_batch(self):
        called = []

        class FakeDriver:
            __file__ = str(TOOLS / "formal_scaleout_driver_v12.py")

            @staticmethod
            def run_batch(*args):
                called.append(args)
                return {"status": "COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED",
                        "accepted_parents": ["synthetic"],
                        "unclosed_running_parent": None, "reason": None}

        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            policy = self.policy(root, runner_v2.DRIVER_V12_SHA256)
            old_policy, old_root = runner_v2._v1.POLICY, runner_v2._v1.BATCHES_ROOT
            runner_v2._v1.POLICY, runner_v2._v1.BATCHES_ROOT = policy, root
            try:
                with mock.patch.object(runner_v2, "load_driver", return_value=FakeDriver):
                    self.assertEqual(runner_v2.batch_extract("synthetic"), 0)
            finally:
                runner_v2._v1.POLICY, runner_v2._v1.BATCHES_ROOT = old_policy, old_root
            self.assertEqual(len(called), 1)

    def test_runner_starts_under_isolation(self):
        import subprocess
        result = subprocess.run([sys.executable, "-I", "-B", str(TOOLS / "scaleout_batch_runner_v2.py")],
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                timeout=20, check=False)
        self.assertEqual(result.returncode, 2)
        self.assertNotIn(b"ModuleNotFoundError", result.stdout + result.stderr)
        self.assertNotIn(b"ImportError", result.stdout + result.stderr)


@unittest.skipUnless(sys.platform.startswith("linux"), "real wrapper chain requires Linux")
class RealV4ChainTests(unittest.TestCase):
    def run_role(self, role):
        old_targets = (base_fixture.target, chain_fixture.target, receipt_fixture.target)
        base_fixture.target = worker_v12
        chain_fixture.target = worker_v12
        receipt_fixture.target = worker_v12
        try:
            with tempfile.TemporaryDirectory() as temp:
                fixture = receipt_fixture.RealReceiptFixture(temp, role=role)
                remote_tools = fixture.work / "tools"
                for name in ("proc_io_supervisor_v10.py", "proc_io_supervisor_v9.py",
                             "formal_rchar_formula_v4.py", "formal_parent_receipt_v4.py",
                             "formal_parent_receipt_v3.py"):
                    shutil.copy2(str(TOOLS / name), str(remote_tools / name))
                fixture.supervisor = remote_tools / "proc_io_supervisor_v10.py"
                fixture.receipt_tool = remote_tools / "formal_parent_receipt_v4.py"
                fixture.limits["rchar_limit"] = formula.rchar_limit_bytes(
                    fixture.limits["shard_bytes"], fixture.limits["map_bytes"],
                    fixture.limits["max_records"])
                fixture.request["expected_limits"] = dict(fixture.limits)
                fixture.request["supervisor_tool"] = base_fixture.pin(fixture.supervisor)
                fixture.request["parent_receipt_tool"] = base_fixture.pin(fixture.receipt_tool)
                fixture.request["extraction_argv"] = worker_v12.expected_extraction_argv(
                    fixture.request, fixture.limits, fixture.work.resolve(),
                    fixture.attempt.resolve(), fixture.role_dir.resolve(),
                    fixture.request["evidence"])
                fixture.rewrite()
                old_root = worker_v12._v11.WORK_ROOT
                worker_v12._v11.WORK_ROOT = str(fixture.work.resolve())
                try:
                    result = fixture.run_real()
                finally:
                    worker_v12._v11.WORK_ROOT = old_root
                parent_receipt = json.loads((fixture.attempt / "parent_receipt.json").read_bytes())
                supervisor_receipt = json.loads(
                    (fixture.attempt / "supervisor_receipt.json").read_bytes())
                raw = (fixture.attempt / "parent_receipt.json").read_bytes()
                self.assertEqual(result["status"], "ENGINEERING_ACCEPTED")
                self.assertEqual(parent_receipt["status"], "ENGINEERING_ACCEPTED")
                self.assertEqual(set(parent_receipt["limits"]),
                                 {"shard_bytes", "map_bytes", "read_bytes", "rchar", "output_bytes"})
                self.assertEqual(parent_receipt["limits"]["rchar"],
                                 fixture.limits["rchar_limit"])
                self.assertEqual(parent_receipt["rchar_formula"]["max_records"],
                                 fixture.limits["max_records"])
                self.assertEqual(receipt_v3.canonical(parent_receipt), raw)
                self.assertTrue(receipt_v3.load_receipt(
                    str(fixture.attempt / "parent_receipt.json"), receipt_v3.digest(raw)))
                self.assertEqual(supervisor_receipt["schema"],
                                 "skillformer_proc_io_supervisor_receipt_v6")
                self.assertEqual(supervisor_receipt["max_records"],
                                 fixture.limits["max_records"])
                self.assertEqual(result["worker_sha256"],
                                 worker_v12.sha256_file(worker_v12.__file__))
        finally:
            base_fixture.target, chain_fixture.target, receipt_fixture.target = old_targets

    def test_real_worker_supervisor_receipt_chain_d0(self):
        self.run_role("D0")

    def test_real_worker_supervisor_receipt_chain_a(self):
        self.run_role("A")


if __name__ == "__main__":
    unittest.main(verbosity=2)
