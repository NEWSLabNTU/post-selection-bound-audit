"""Local-only real-entry tests for generic coexistence gate adapters.

The tests copy the real execution policy, initialize only the copy, use the
real gates/runners, and replace only ``subprocess.Popen`` at the SSH launch
boundary.  No server connection can be created.  Corrupted decision copies
or mismatched repeated fields must be rejected before that boundary.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock


HERE = Path(__file__).resolve().parent
HANDOFF = HERE.parents[3]
TOOLS = HANDOFF / "tools"
REAL_POLICY = HANDOFF / "config" / "execution_policy.json"
TEST_ROOT = Path(os.environ.get(
    "SKILLFORMER_GENERIC_COEXISTENCE_TEST_EVIDENCE",
    str(HERE / "LOCAL_TEST_EVIDENCE"))).resolve()


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot import " + str(path))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


batch_gate = load("generic_batch_gate_v10_test",
                  TOOLS / "update_execution_policy_gate_v10.py")
batch_runner = load("generic_batch_runner_v4_test",
                    TOOLS / "scaleout_batch_runner_v4.py")
clock_gate = load("generic_clock_gate_v5_test",
                  TOOLS / "update_scaleout_clock_gate_v5.py")
clock_runner = load("generic_clock_runner_v6_test",
                    TOOLS / "scaleout_clock_runner_v6.py")
metadata_gate = load("generic_metadata_gate_v3_test",
                     TOOLS / "update_first_d0_metadata_receipt_gate_v3.py")
metadata_runner = load("generic_metadata_runner_v4_test",
                       TOOLS / "first_d0_metadata_receipt_runner_v4.py")
clock_preparer = load("generic_clock_preparer_v3_test",
                      TOOLS / "prepare_reusable_clock_instance_v3.py")


class SSHBoundaryReached(BaseException):
    pass


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":"),
                       ensure_ascii=True) + "\n").encode("ascii")


def write_json(path, value):
    Path(path).write_bytes(canonical(value))


def decision_value():
    return {
        "schema": "skillformer_cross_mainline_coexistence_decision_v1",
        "other_mainline_job_name": "synthetic-other-mainline-job",
        "user_coexistence_decision_verbatim":
            "synthetic user decision permitting this local-only overlap test",
        "other_mainline_reply_sha256": "7" * 64,
    }


def add_coexistence(approval, decision_path, running):
    if not running:
        approval.update({
            "coexistence_decision_path": None,
            "coexistence_decision_sha256": None,
            "coexistence_other_mainline_job_name": None,
            "coexistence_user_decision_verbatim": None,
            "coexistence_other_mainline_reply_sha256": None,
        })
        return approval
    value = json.loads(Path(decision_path).read_text(encoding="ascii"))
    approval.update({
        "coexistence_decision_path": str(Path(decision_path).resolve()),
        "coexistence_decision_sha256": sha(decision_path),
        "coexistence_other_mainline_job_name":
            value["other_mainline_job_name"],
        "coexistence_user_decision_verbatim":
            value["user_coexistence_decision_verbatim"],
        "coexistence_other_mainline_reply_sha256":
            value["other_mainline_reply_sha256"],
    })
    return approval


@unittest.skipUnless(os.name == "nt", "fixed OpenSSH runners are Windows-only")
class GenericCoexistenceGateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        TEST_ROOT.mkdir(parents=True, exist_ok=False)
        cls.real_policy_sha = sha(REAL_POLICY)

    @classmethod
    def tearDownClass(cls):
        write_json(TEST_ROOT / "SUMMARY.json", {
            "schema": "skillformer_generic_coexistence_gate_test_summary_v1",
            "status": "TEST_PROCESS_EXIT_STATUS_IS_AUTHORITATIVE",
            "tests": 12,
            "server_connected": False,
            "real_policy_modified": False,
            "popen_replaced_only_at_ssh_boundary": True,
        })

    def tearDown(self):
        self.assertEqual(sha(REAL_POLICY), self.real_policy_sha)

    def make_root(self, name):
        root = TEST_ROOT / name
        root.mkdir()
        policy = root / "policy_copy.json"
        shutil.copyfile(REAL_POLICY, policy)
        decision = root / "coexistence_decision.json"
        write_json(decision, decision_value())
        return root, policy, decision

    def test_batch_running_true_reaches_real_control_upload_ssh_boundary(self):
        self._batch_boundary("batch_true", True)

    def test_batch_running_false_with_null_fields_reaches_boundary(self):
        self._batch_boundary("batch_false", False)

    def _batch_boundary(self, name, running):
        root, policy, decision = self.make_root(name)
        batches = root / "batches"
        batch_id = "genericcoexist" + ("t" if running else "f")
        batch = batches / batch_id
        bundle = batch / "bundle"
        bundle.mkdir(parents=True)
        plan = bundle / "plan.json"
        write_json(plan, {"schema": "synthetic-plan", "parents": []})
        script = batch / "control_upload.sh"
        script.write_bytes(b"#!/bin/bash\nset -euo pipefail\nprintf 'never reached\\n'\n")
        manifest = batch / "control_upload_manifest.json"
        write_json(manifest, {
            "batch_id": batch_id,
            "plan": {"sha256": sha(plan)},
            "script_sha256": sha(script),
            "files": [],
        })
        request = root / "request.md"
        request.write_text("synthetic local-only request\n", encoding="ascii")
        old_gate_root = batch_gate._base.BATCHES_ROOT
        old_runner_root = batch_runner._v3._v1.BATCHES_ROOT
        old_policy = batch_runner._v3._v1.POLICY
        batch_gate._base.BATCHES_ROOT = batches
        batch_runner._v3._v1.BATCHES_ROOT = batches
        batch_runner._v3._v1.POLICY = policy
        try:
            init = root / "init.json"
            write_json(init, {
                "schema": "skillformer_scaleout_batch_init_v1",
                "batch_id": batch_id,
                "approved_gate_sha256": sha(Path(batch_gate.__file__)),
                "approved_runner_sha256": sha(Path(batch_runner.__file__)),
                "approved_plan_sha256": sha(plan),
                "approved_driver_sha256":
                    sha(TOOLS / "formal_scaleout_driver_v13.py"),
                "approved_ledger_v2_sha256":
                    sha(TOOLS / "formal_extraction_ledger_v2.py"),
                "approved_role": "D0",
                "approved_upload_manifest_sha256": sha(manifest),
                "request_document_sha256": sha(request),
            })
            entry = "scaleout_batch_" + batch_id
            self.assertEqual(batch_gate.run([
                "--mode", "init", "--entry", entry,
                "--policy", str(policy), "--audit", str(root / "init_audit.json"),
                "--expected-before-sha256", sha(policy),
                "--init-json", str(init),
            ]), 0)
            approval = {
                "schema": batch_gate.APPROVAL_SCHEMA,
                "batch_id": batch_id,
                "action": "control-upload",
                "attempt_number": 1,
                "user_approval_verbatim": "synthetic local-only approval",
                "other_mainline_hold_until_release_verbatim":
                    "synthetic hold remains active until explicit release",
                "other_mainline_server_action_running_user_confirmed": running,
                "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": 20,
                "request_document_sha256": sha(request),
                "runner_sha256": sha(Path(batch_runner.__file__)),
                "plan_sha256": sha(plan),
                "review_response_sha256": "8" * 64,
                "review_status": "PASS",
            }
            add_coexistence(approval, decision, running)
            approval_path = root / "approval.json"
            write_json(approval_path, approval)
            self.assertEqual(batch_gate.run([
                "--mode", "open", "--entry", entry,
                "--policy", str(policy), "--audit", str(root / "open_audit.json"),
                "--expected-before-sha256", sha(policy),
                "--approval-json", str(approval_path),
            ]), 0)
            with mock.patch.object(subprocess, "Popen",
                                   side_effect=SSHBoundaryReached), \
                    self.assertRaises(SSHBoundaryReached):
                batch_runner.main([batch_id, "control-upload"])
        finally:
            batch_gate._base.BATCHES_ROOT = old_gate_root
            batch_runner._v3._v1.BATCHES_ROOT = old_runner_root
            batch_runner._v3._v1.POLICY = old_policy

    def test_batch_tampered_decision_copy_is_rejected_before_open(self):
        root, _, decision = self.make_root("batch_tampered")
        approval = {
            "other_mainline_server_action_running_user_confirmed": True,
        }
        add_coexistence(approval, decision, True)
        value = decision_value()
        value["other_mainline_job_name"] = "tampered-job"
        write_json(decision, value)
        with self.assertRaisesRegex(
                batch_gate._evidence.CoexistenceEvidenceError, "SHA-256 differs"):
            batch_gate._evidence.validate_approval_fields(approval)

    def test_batch_mismatched_job_name_copy_is_rejected(self):
        root, _, decision = self.make_root("batch_bad_job")
        approval = {"other_mainline_server_action_running_user_confirmed": True}
        add_coexistence(approval, decision, True)
        approval["coexistence_other_mainline_job_name"] = "wrong-job"
        with self.assertRaisesRegex(
                batch_gate._evidence.CoexistenceEvidenceError,
                "job names differ"):
            batch_gate._evidence.validate_approval_fields(approval)

    def test_clock_running_true_reaches_real_runner_ssh_boundary(self):
        self._clock_boundary("clock_true", True)

    def test_clock_running_false_with_null_fields_reaches_boundary(self):
        self._clock_boundary("clock_false", False)

    def _clock_boundary(self, name, running):
        root, policy, decision = self.make_root(name)
        records = root / "records"
        records.mkdir()
        entry = "scaleout_clock_remeasure_" + ("gct" if running else "gcf")
        record_root = records / entry
        record_root.mkdir()
        old_gate_records = clock_gate._base.RECORDS_BASE
        old_runner_records = clock_runner._base.RECORDS_BASE
        old_policy = clock_runner._base._v2.POLICY
        clock_gate._base.RECORDS_BASE = records
        clock_runner._base.RECORDS_BASE = records
        clock_runner._base._v2.POLICY = policy
        try:
            init = root / "init.json"
            write_json(init, {
                "schema": clock_gate.INIT_SCHEMA,
                "entry_name": entry,
                "record_root": str(record_root.resolve()),
                "approved_gate_sha256": sha(Path(clock_gate.__file__)),
                "approved_runner_sha256": sha(Path(clock_runner.__file__)),
                "approved_clock_tool_sha256":
                    clock_runner._base._v2.CLOCK_TOOL_SHA256,
                "approved_driver_formula_source_sha256":
                    clock_runner._base.DRIVER_SHA256,
                "approved_request_document_sha256":
                    sha(clock_runner._base.REQUEST),
            })
            self.assertEqual(clock_gate.run([
                "--mode", "init", "--entry", entry,
                "--record-root", str(record_root),
                "--policy", str(policy), "--audit", str(root / "init_audit.json"),
                "--expected-before-sha256", sha(policy),
                "--init-json", str(init),
            ]), 0)
            approval = {
                "schema": clock_gate.APPROVAL_SCHEMA,
                "entry_name": entry,
                "record_root": str(record_root.resolve()),
                "attempt_number": 1,
                "user_approval_verbatim": "synthetic local-only approval",
                "occupancy_window_id": name + "-hold",
                "occupancy_hold_user_guaranteed": True,
                "occupancy_released_user_confirmed": False,
                "other_mainline_server_action_running_user_confirmed": running,
                "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": 20,
                "vpn_connected_user_confirmed": True,
                "local_awake_user_confirmed": True,
                "request_document_sha256": sha(clock_runner._base.REQUEST),
                "runner_sha256": sha(Path(clock_runner.__file__)),
                "clock_tool_sha256": clock_runner._base._v2.CLOCK_TOOL_SHA256,
                "driver_formula_source_sha256": clock_runner._base.DRIVER_SHA256,
                "review_response_sha256": "9" * 64,
                "review_status": "PASS",
            }
            add_coexistence(approval, decision, running)
            approval_path = root / "approval.json"
            write_json(approval_path, approval)
            self.assertEqual(clock_gate.run([
                "--mode", "open", "--entry", entry,
                "--record-root", str(record_root),
                "--policy", str(policy), "--audit", str(root / "open_audit.json"),
                "--expected-before-sha256", sha(policy),
                "--approval-json", str(approval_path),
            ]), 0)
            with mock.patch.object(clock_runner._base._v2.subprocess, "Popen",
                                   side_effect=SSHBoundaryReached), \
                    mock.patch.object(clock_runner._base.sys, "argv", [
                        str(Path(clock_runner.__file__)), entry,
                        str(record_root), "clock-measure"]), \
                    self.assertRaises(SSHBoundaryReached):
                clock_runner.main()
        finally:
            clock_gate._base.RECORDS_BASE = old_gate_records
            clock_runner._base.RECORDS_BASE = old_runner_records
            clock_runner._base._v2.POLICY = old_policy

    def test_clock_mismatched_user_verbatim_copy_is_rejected(self):
        root, _, decision = self.make_root("clock_bad_verbatim")
        approval = {"other_mainline_server_action_running_user_confirmed": True}
        add_coexistence(approval, decision, True)
        approval["coexistence_user_decision_verbatim"] += " tampered"
        with self.assertRaisesRegex(
                clock_gate._evidence.CoexistenceEvidenceError,
                "user verbatim differ"):
            clock_gate._evidence.validate_approval_fields(approval)

    def test_clock_mismatched_reply_sha_copy_is_rejected(self):
        root, _, decision = self.make_root("clock_bad_reply")
        approval = {"other_mainline_server_action_running_user_confirmed": True}
        add_coexistence(approval, decision, True)
        approval["coexistence_other_mainline_reply_sha256"] = "6" * 64
        with self.assertRaisesRegex(
                clock_gate._evidence.CoexistenceEvidenceError,
                "reply SHA-256 values differ"):
            clock_gate._evidence.validate_approval_fields(approval)

    def test_clock_preparer_v3_binds_generic_gate_runner_and_request(self):
        root, _, _ = self.make_root("clock_preparer")
        records = root / "records"
        records.mkdir()
        old_values = (
            clock_preparer._v2.RECORDS_BASE,
            clock_preparer._v2._v1.RECORDS_BASE,
        )
        clock_preparer._v2.RECORDS_BASE = records
        clock_preparer._v2._v1.RECORDS_BASE = records
        try:
            result = clock_preparer.prepare(
                "scaleout_clock_remeasure_tprep")
            init = json.loads(Path(result["init_json"]).read_text(
                encoding="ascii"))
            self.assertEqual(init["approved_gate_sha256"],
                             sha(TOOLS / "update_scaleout_clock_gate_v5.py"))
            self.assertEqual(init["approved_runner_sha256"],
                             sha(TOOLS / "scaleout_clock_runner_v6.py"))
            self.assertEqual(init["approved_request_document_sha256"],
                             sha(clock_runner._base.REQUEST))
        finally:
            (clock_preparer._v2.RECORDS_BASE,
             clock_preparer._v2._v1.RECORDS_BASE) = old_values

    def test_metadata_running_true_reaches_real_runner_ssh_boundary(self):
        self._metadata_boundary("metadata_true", True)

    def test_metadata_running_false_with_null_fields_reaches_boundary(self):
        self._metadata_boundary("metadata_false", False)

    def _metadata_boundary(self, name, running):
        root, policy, decision = self.make_root(name)
        record = root / "METADATA_ATTEMPT1"
        gate_base = metadata_gate._base
        runner_base = metadata_runner._base
        old_values = (
            gate_base.RECORD_ROOT, gate_base.RECORD,
            runner_base.RECORD_ROOT, runner_base.RECORD, runner_base.POLICY)
        gate_base.RECORD_ROOT, gate_base.RECORD = root, record
        runner_base.RECORD_ROOT, runner_base.RECORD = root, record
        runner_base.POLICY = policy
        try:
            init = root / "init.json"
            write_json(init, {
                "schema": metadata_gate.INIT_SCHEMA,
                "approved_gate_sha256": sha(Path(metadata_gate.__file__)),
                "approved_runner_sha256": sha(Path(metadata_runner.__file__)),
                "approved_receipt_tool_sha256": runner_base.RECEIPT_TOOL_SHA256,
                "approved_receipt_spec_sha256": runner_base.RECEIPT_SPEC_SHA256,
                "approved_acceptance_decision_sha256":
                    runner_base.ACCEPTANCE_DECISION_SHA256,
                "approved_request_document_sha256": sha(runner_base.REQUEST),
            })
            self.assertEqual(metadata_gate.run([
                "--mode", "init", "--policy", str(policy),
                "--audit", str(root / "init_audit.json"),
                "--expected-before-sha256", sha(policy),
                "--init-json", str(init),
            ]), 0)
            approval = {
                "schema": metadata_gate.APPROVAL_SCHEMA,
                "attempt_number": 1,
                "user_approval_verbatim": "synthetic local-only approval",
                "occupancy_window_id": name + "-hold",
                "occupancy_hold_user_guaranteed": True,
                "occupancy_released_user_confirmed": False,
                "other_mainline_server_action_running_user_confirmed": running,
                "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": 20,
                "vpn_connected_user_confirmed": True,
                "local_awake_user_confirmed": True,
                "request_document_sha256": sha(runner_base.REQUEST),
                "runner_sha256": sha(Path(metadata_runner.__file__)),
                "receipt_tool_sha256": runner_base.RECEIPT_TOOL_SHA256,
                "receipt_spec_sha256": runner_base.RECEIPT_SPEC_SHA256,
                "acceptance_decision_sha256": runner_base.ACCEPTANCE_DECISION_SHA256,
                "review_response_sha256": "a" * 64,
                "review_status": "PASS",
            }
            add_coexistence(approval, decision, running)
            approval_path = root / "approval.json"
            write_json(approval_path, approval)
            self.assertEqual(metadata_gate.run([
                "--mode", "open", "--policy", str(policy),
                "--audit", str(root / "open_audit.json"),
                "--expected-before-sha256", sha(policy),
                "--approval-json", str(approval_path),
            ]), 0)
            with mock.patch.object(runner_base.subprocess, "Popen",
                                   side_effect=SSHBoundaryReached), \
                    mock.patch.object(runner_base.sys, "argv", [
                        str(Path(metadata_runner.__file__)), "metadata-receipt"]), \
                    self.assertRaises(SSHBoundaryReached):
                metadata_runner.main()
        finally:
            (gate_base.RECORD_ROOT, gate_base.RECORD,
             runner_base.RECORD_ROOT, runner_base.RECORD,
             runner_base.POLICY) = old_values

    def test_metadata_running_false_rejects_any_nonnull_coexistence_field(self):
        root, _, decision = self.make_root("metadata_false_bad")
        approval = {"other_mainline_server_action_running_user_confirmed": False}
        add_coexistence(approval, decision, False)
        approval["coexistence_other_mainline_job_name"] = "must-be-null"
        with self.assertRaisesRegex(
                metadata_gate._evidence.CoexistenceEvidenceError,
                "must all be null"):
            metadata_gate._evidence.validate_approval_fields(approval)


if __name__ == "__main__":
    unittest.main(verbosity=2)

