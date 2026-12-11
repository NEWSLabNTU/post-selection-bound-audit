"""Local-only tests for the V0 rchar x1.1 versioned chain.

No server connection is made.  The sole subprocess.Popen boundary is replaced
before the real runner can start SSH, and the policy used there is a copy.
"""
from __future__ import annotations

import copy
import hashlib
import importlib.util
import json
import shutil
import subprocess
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
HANDOFF = HERE.parents[3]
TOOLS = HANDOFF / "tools"
BATCHES = HERE.parent / "SCALEOUT_BATCHES_20261031"
REAL_POLICY = HANDOFF / "config" / "execution_policy.json"
FAILURE = (HERE.parent / "POST_20261103_V0B04_FAILURE_EVIDENCE_READBACK_V1" /
           "READBACK_ATTEMPT1" / "readback" / "supervisor_receipt.json")


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


formula = load("v0_formula_v5_test", TOOLS / "formal_rchar_formula_v5.py")
driver = load("v0_driver_v14_test", TOOLS / "formal_scaleout_driver_v14.py")
worker = load("v0_worker_v14_test", TOOLS / "formal_scaleout_remote_worker_v14.py")
supervisor = load("v0_supervisor_v11_test", TOOLS / "proc_io_supervisor_v11.py")
runner = load("v0_runner_v5_test", TOOLS / "scaleout_batch_runner_v5.py")
preparer = load("v0_preparer_v6_test", TOOLS / "prepare_scaleout_batch_v6.py")
verifier = load("v0_bundle_v3_test", TOOLS / "validate_scaleout_bundle_v3.py")
static = load("v0_static_v2_test", TOOLS / "validate_scaleout_batch_static_v2.py")
SOURCES = BATCHES / "batch_sources_v4.json"
LEDGER = BATCHES / "ledgers" / "V0" / "ledger_revision_000134.json"
PARENT = "2021.07.23.00.10.00_veh-47"
REAL_CLOCK = (HERE.parent / "CLOCK_GENERIC_V1" / "scaleout_clock_remeasure_wk1103b" /
              "CLOCK_MEASURE_ATTEMPT1" / "clock_measurement.json")


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":"),
                       ensure_ascii=True) + "\n").encode("ascii")


class SSHBoundaryReached(BaseException):
    pass


class FormulaAndRealEvidenceTests(unittest.TestCase):
    def test_failed_parent_real_rchar_is_contained(self):
        receipt = json.loads(FAILURE.read_bytes())
        self.assertEqual(receipt["final_cumulative"]["rchar"], 27468113416)
        old = receipt["limits"]["rchar"]
        self.assertEqual(old, 27438284800)
        new = formula.rchar_limit_bytes(
            "V0", receipt["shard_bytes"],
            receipt["map_bytes"], receipt["max_records"])
        self.assertEqual(new, 30182113280)
        self.assertGreaterEqual(new, receipt["final_cumulative"]["rchar"])

    def test_d0_and_a_are_unchanged_and_v0_is_exact_ceiling(self):
        args = (2970923008, 523767808, 1079)
        base = formula.base_rchar_limit_bytes(*args)
        self.assertEqual(formula.rchar_limit_bytes("D0", *args), base)
        self.assertEqual(formula.rchar_limit_bytes("A", *args), base)
        self.assertEqual(formula.rchar_limit_bytes("V0", *args), (base * 11 + 9) // 10)

    def test_bad_role_and_old_v0_limit_are_rejected(self):
        with self.assertRaises(ValueError):
            formula.rchar_limit_bytes("B", 1, 1, 1)
        limits = driver.derive_limits("V0", 1027, 2970923008, 523767808)
        self.assertNotEqual(limits["rchar_limit"], 27438284800)

    def test_worker_inserts_role_before_supervisor_formula_inputs(self):
        original = worker._old_expected
        worker._old_expected = lambda *args: ["supervisor", "--max-records", "10", "--"]
        try:
            argv = worker.expected_extraction_argv(
                {"role": "V0"}, {}, None, None, None, None)
        finally:
            worker._old_expected = original
        self.assertEqual(argv, ["supervisor", "--role", "V0", "--max-records", "10", "--"])

    def test_supervisor_wrapper_recomputes_and_records_v0_limit(self):
        with tempfile.TemporaryDirectory(dir=HERE) as temp:
            record = Path(temp) / "receipt.json"
            original = supervisor._v10.supervise

            def fake_supervise(_command, record_path, _out, _work, shard, map_bytes,
                               output_limit, *_args):
                limits = supervisor._v10.derived_limits(shard, map_bytes, 1027, output_limit)
                value = {
                    "schema": "skillformer_proc_io_supervisor_receipt_v5",
                    "limits": limits,
                    "limit_derivation": {"rchar": "old"},
                    "status": "completed",
                }
                Path(record_path).write_text(json.dumps(value), encoding="utf-8")
                supervisor._v10._upgrade_receipt(record_path, 1027)
                return 0

            supervisor._v10.supervise = fake_supervise
            try:
                self.assertEqual(supervisor.supervise(
                    "V0", [], str(record), temp, temp, 2970923008, 523767808,
                    1027, 1048576), 0)
            finally:
                supervisor._v10.supervise = original
            value = json.loads(record.read_bytes())
            self.assertEqual(value["limits"]["rchar"], 30182113280)
            self.assertEqual(value["rchar_limit_role"], "V0")
            self.assertEqual(value["rchar_formula_version"], formula.FORMULA_VERSION)


class RealRunnerPolicyCopyBoundaryTests(unittest.TestCase):
    def test_real_runner_policy_copy_reaches_only_ssh_popen(self):
        with tempfile.TemporaryDirectory(prefix="sf_v0_1p1_") as temp:
            root = Path(temp)
            batch = root / "v0b04"
            batch.mkdir()
            for name in ("control_upload_manifest.json", "control_upload.sh"):
                shutil.copyfile(BATCHES / "v0b04" / name, batch / name)
            policy = root / "policy.json"
            value = json.loads(REAL_POLICY.read_bytes())
            entry = copy.deepcopy(value["scaleout_batch_v0b04"])
            entry["approved_runner_sha256"] = sha(runner.__file__)
            entry["active_action"] = "control-upload"
            entry["execution_forbidden"] = False
            for key in list(entry):
                if key.endswith("_authorized"):
                    entry[key] = key in runner._v4._v3._v1.ACTION_TRUE_SWITCHES["control-upload"]
            entry["actions"]["control-upload"]["attempts_started"] = 1
            entry["actions"]["control-upload"]["active_approval"] = {"local_test": True}
            value["scaleout_batch_v0b04"] = entry
            policy.write_text(json.dumps(value), encoding="utf-8")
            base = runner._v4._v3._v1
            old_policy, old_root = base.POLICY, base.BATCHES_ROOT
            base.POLICY, base.BATCHES_ROOT = policy, root
            captured = {}

            def boundary(*args, **kwargs):
                captured["args"], captured["kwargs"] = args, kwargs
                raise SSHBoundaryReached()

            try:
                with mock.patch.object(subprocess, "Popen", side_effect=boundary), \
                        self.assertRaises(SSHBoundaryReached):
                    runner.main(["v0b04", "control-upload"])
            finally:
                base.POLICY, base.BATCHES_ROOT = old_policy, old_root
            self.assertTrue(str(captured["args"][0][0]).lower().endswith("ssh.exe"))
            self.assertIs(captured["kwargs"].get("shell"), False)


class RealPreparerVerifierStaticTests(unittest.TestCase):
    def test_real_v0_preparer_verifier_and_static_checker(self):
        root = Path(tempfile.mkdtemp(prefix="v0_1p1_bundle_", dir=BATCHES))
        records = Path(tempfile.mkdtemp(prefix="v0_1p1_records_", dir=HANDOFF))
        try:
            ledger_dir = root / "ledgers" / "V0"
            ledger_dir.mkdir(parents=True)
            shutil.copyfile(LEDGER, ledger_dir / LEDGER.name)
            now = datetime.now(timezone.utc)
            clock = root / "clock.json"
            clock_value = json.loads(REAL_CLOCK.read_bytes())
            old_midpoint = datetime.fromisoformat(clock_value["measured_at_utc"])
            shift = int((now - timedelta(minutes=1) - old_midpoint).total_seconds())
            for field in ("measured_at_utc", "local_before_utc"):
                clock_value[field] = (datetime.fromisoformat(clock_value[field])
                                      + timedelta(seconds=shift)).isoformat()
            seconds, nanos = clock_value["server_output"].split(".")
            clock_value["server_output"] = "%d.%s" % (int(seconds) + shift, nanos)
            clock.write_bytes(canonical(clock_value))
            request = {
                "schema": "skillformer_scaleout_batch_request_spec_v1",
                "batch_id": "v0x1p1test", "role": "V0", "parents": [PARENT],
                "clock_offset_measurement": {"path": str(clock), "sha256": sha(clock)},
                "true_start_deadline_utc": (now + timedelta(hours=2)).isoformat(),
                "true_next_mainline_action_utc": (now + timedelta(hours=4)).isoformat(),
                "mainline_time_clock_basis": "local",
                "policy_expires_at": (now + timedelta(hours=5)).isoformat(),
            }
            sources = json.loads(SOURCES.read_bytes())
            preparer.prepare(request, sources, root=root, created_at=now.isoformat())
            batch = root / "v0x1p1test"
            bundle = batch / "bundle"
            plan_path = bundle / "plan.json"
            plan = json.loads(plan_path.read_bytes())
            worker_request_path = bundle / PARENT / "worker_request.json"
            worker_request = json.loads(worker_request_path.read_bytes())
            limits = worker_request["expected_limits"]
            self.assertEqual(limits["rchar_limit"],
                             formula.rchar_limit_bytes(
                                 "V0", limits["shard_bytes"], limits["map_bytes"],
                                 limits["max_records"]))
            internal = root / "batch_spec.json"
            internal_value = {
                "schema": "skillformer_scaleout_batch_spec_v1", "batch_id": "v0x1p1test",
                "role": "V0", "parents": [PARENT], "role_ledger": plan["role_ledger"],
                "clock_offset_measurement": plan["clock_offset_measurement"],
                "true_start_deadline_utc": plan["true_start_deadline_utc"],
                "true_next_mainline_action_utc": plan["true_next_mainline_action_utc"],
                "mainline_time_clock_basis": plan["mainline_time_clock_basis"],
                "server_clock_offset_seconds": plan["server_clock_offset_seconds"],
                "policy_expires_at": request["policy_expires_at"],
                "created_at_utc": plan["created_at_utc"],
            }
            internal.write_bytes(canonical(internal_value))
            spec = root / "validation_spec.json"
            spec_value = {
                "schema": "skillformer_scaleout_bundle_validation_spec_v2",
                "contract_id": driver.CONTRACT,
                "plan": {"path": str(plan_path), "sha256": sha(plan_path)},
                "batch_spec": {"path": str(internal), "sha256": sha(internal)},
                "bundle_root": str(bundle),
                "batch_sources": {"path": str(SOURCES.resolve()), "sha256": sha(SOURCES)},
                "upload_list": {"path": str(bundle / "upload_list.json"), "sha256": sha(bundle / "upload_list.json")},
                "control_upload_manifest": {"path": str(batch / "control_upload_manifest.json"), "sha256": sha(batch / "control_upload_manifest.json")},
                "control_upload_script": {"path": str(batch / "control_upload.sh"), "sha256": sha(batch / "control_upload.sh")},
                "record_root": str(records), "max_local_evidence_path_length": 240,
                "created_at_utc": now.isoformat(),
            }
            spec.write_bytes(canonical(spec_value))
            verified = verifier.validate(str(spec), sha(spec), str(root / "bundle_result.json"))
            checked = static.validate(str(spec), sha(spec), str(root / "static_result.json"))
            self.assertEqual(verified["parent_count"], 1)
            self.assertEqual(len(checked["role_aware_rchar_checks"]), 1)
            # Negative: the old V0 value is no longer accepted.
            broken = json.loads(worker_request_path.read_bytes())
            limits = broken["expected_limits"]
            limits["rchar_limit"] = formula.base_rchar_limit_bytes(
                limits["shard_bytes"], limits["map_bytes"], limits["max_records"])
            worker_request_path.write_bytes(canonical(broken))
            plan = json.loads(plan_path.read_bytes())
            plan["jobs"][0]["worker_request"]["sha256"] = sha(worker_request_path)
            plan_path.write_bytes(canonical(plan))
            spec_value["plan"]["sha256"] = sha(plan_path)
            spec.write_bytes(canonical(spec_value))
            with self.assertRaises(Exception):
                static.validate(str(spec), sha(spec), str(root / "must_not_exist.json"))
        finally:
            shutil.rmtree(root)
            shutil.rmtree(records)


if __name__ == "__main__":
    unittest.main(verbosity=2)
