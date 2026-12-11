"""Policy-copy and mocked-Popen tests; no network or real policy mutation."""
from __future__ import annotations

import base64
import hashlib
import importlib.util
import json
import tempfile
import time
import unittest
from contextlib import ExitStack
from datetime import datetime, timezone
from pathlib import Path
from unittest import mock


HERE = Path(__file__).resolve().parent
HANDOFF = HERE.parents[3]
TOOLS = HANDOFF / "tools"


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True,
                       separators=(",", ":")) + "\n").encode("ascii")


clock_gate = load("reusable_clock_gate_under_test", TOOLS / "update_scaleout_clock_gate_v3.py")
clock_runner = load("reusable_clock_runner_under_test", TOOLS / "scaleout_clock_runner_v4.py")
clock_preparer = load("reusable_clock_preparer_under_test",
                      TOOLS / "prepare_reusable_clock_instance_v1.py")
metadata_gate = load("first_d0_metadata_gate_under_test",
                     TOOLS / "update_first_d0_metadata_receipt_gate_v1.py")
metadata_runner = load("first_d0_metadata_runner_under_test",
                       TOOLS / "first_d0_metadata_receipt_runner_v1.py")
driver = load("clock_validation_driver_v13", TOOLS / "formal_scaleout_driver_v13.py")


class FakeClockPopen:
    def __init__(self, argv, stdin=None, stdout=None, stderr=None, shell=None):
        self.argv = argv
        self.returncode = 0

    def communicate(self, input=None, timeout=None):
        self.returncode = 0
        return ("%.9f\n" % (time.time() - 240.0)).encode("ascii"), b""

    def kill(self):
        self.returncode = -9


class FakeMetadataPopen:
    last_input = None

    def __init__(self, argv, stdin=None, stdout=None, stderr=None, shell=None):
        self.argv = argv
        self.returncode = 0

    def communicate(self, input=None, timeout=None):
        type(self).last_input = input
        receipt = canonical({
            "schema": "skillformer_parent_engineering_receipt_v2",
            "status": "ENGINEERING_ACCEPTED", "role": "D0",
            "parent_log": "2021.05.14.00.01.18_veh-30",
            "numeric_arrays_read_by_receipt": False,
            "scientific_conclusion": False,
        })
        encoded = base64.b64encode(receipt)
        controls = b"".join(
            b"CONTROL " + name + b" " + wanted.encode("ascii") + b" 400 1\n"
            for name, wanted in (
                (b"formal_parent_receipt_v2.py", metadata_runner.RECEIPT_TOOL_SHA256),
                (b"receipt_spec.json", metadata_runner.RECEIPT_SPEC_SHA256),
                (b"acceptance_decision.json", metadata_runner.ACCEPTANCE_DECISION_SHA256)))
        stdout = (b"PREFLIGHT load1=1 mem_kib=99999999 io_some_avg60=0 io_full_avg60=0\n"
                  + controls
                  + b"TOOL_RETURN_CODE=0\nRECEIPT_SHA256="
                  + hashlib.sha256(receipt).hexdigest().encode("ascii") + b"\n"
                  + b"RECEIPT_BYTES=" + str(len(receipt)).encode("ascii") + b"\n"
                  + metadata_runner.RECEIPT_BEGIN + encoded + b"\n"
                  + metadata_runner.RECEIPT_END + b"STREAM_COMPLETE\n")
        return stdout, b""

    def kill(self):
        self.returncode = -9


class ReusableClockTests(unittest.TestCase):
    def test_instance_preparer_creates_distinct_roots_and_refuses_reuse(self):
        with tempfile.TemporaryDirectory(dir=HERE) as tmp:
            base = Path(tmp) / "records"
            base.mkdir()
            with mock.patch.object(clock_preparer, "RECORDS_BASE", base):
                one = clock_preparer.prepare("scaleout_clock_remeasure_prepare_one")
                two = clock_preparer.prepare("scaleout_clock_remeasure_prepare_two")
                self.assertNotEqual(one["record_root"], two["record_root"])
                self.assertTrue(Path(one["init_json"]).is_file())
                with self.assertRaises(clock_preparer.Refused):
                    clock_preparer.prepare("scaleout_clock_remeasure_prepare_one")

    def clock_init(self, root, entry):
        record_root = root / "records" / entry
        init = root / (entry + "_init.json")
        init.write_bytes(canonical({
            "schema": clock_gate.INIT_SCHEMA, "entry_name": entry,
            "record_root": str(record_root.resolve()),
            "approved_gate_sha256": sha(clock_gate.__file__),
            "approved_runner_sha256": sha(clock_runner.__file__),
            "approved_clock_tool_sha256": clock_runner._v2.CLOCK_TOOL_SHA256,
            "approved_driver_formula_source_sha256": clock_runner.DRIVER_SHA256,
            "approved_request_document_sha256": sha(clock_runner.REQUEST),
        }))
        return record_root, init

    def approval(self, root, entry, record_root, **changes):
        value = {
            "schema": clock_gate.APPROVAL_SCHEMA, "entry_name": entry,
            "record_root": str(record_root.resolve()), "attempt_number": 1,
            "user_approval_verbatim": "synthetic local test approval",
            "occupancy_window_id": "synthetic-clock-hold",
            "occupancy_hold_user_guaranteed": True,
            "occupancy_released_user_confirmed": False,
            "other_mainline_server_action_running_user_confirmed": False,
            "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": 20,
            "vpn_connected_user_confirmed": True, "local_awake_user_confirmed": True,
            "t7_coexistence_user_verbatim": None,
            "t7_coexistence_reply_sha256": None,
            "request_document_sha256": sha(clock_runner.REQUEST),
            "runner_sha256": sha(clock_runner.__file__),
            "clock_tool_sha256": clock_runner._v2.CLOCK_TOOL_SHA256,
            "driver_formula_source_sha256": clock_runner.DRIVER_SHA256,
            "review_response_sha256": "a" * 64, "review_status": "PASS",
        }
        value.update(changes)
        path = root / (entry + "_approval.json")
        path.write_bytes(canonical(value))
        return path

    def gate(self, root, policy, entry, record_root, mode, **kwargs):
        audit = root / (entry + "_" + mode + "_" + str(len(list(root.glob('*.audit')))) + ".audit")
        args = ["--mode", mode, "--entry", entry, "--record-root", str(record_root.resolve()),
                "--policy", str(policy), "--audit", str(audit)]
        for key, value in kwargs.items():
            args.extend(["--" + key.replace("_", "-"), str(value)])
        clock_gate.run(args)
        return audit

    def test_two_distinct_entries_need_no_code_change_and_first_reaches_popen(self):
        with tempfile.TemporaryDirectory(dir=HERE) as tmp:
            root = Path(tmp)
            records = root / "records"
            records.mkdir()
            policy = root / "policy.json"
            policy.write_bytes((HANDOFF / "config" / "execution_policy.json").read_bytes())
            with mock.patch.object(clock_gate, "RECORDS_BASE", records), \
                 mock.patch.object(clock_runner, "RECORDS_BASE", records):
                entry = "scaleout_clock_remeasure_test_one"
                record_root, init = self.clock_init(root, entry)
                self.gate(root, policy, entry, record_root, "init",
                          expected_before_sha256=sha(policy), init_json=init)
                approval = self.approval(root, entry, record_root)
                opened = self.gate(root, policy, entry, record_root, "open",
                                   expected_before_sha256=sha(policy), approval_json=approval)
                record_root.mkdir()
                clock_runner._v2.POLICY = policy
                clock_runner.configure(entry, str(record_root.resolve()))
                with mock.patch.object(clock_runner._v2.subprocess, "Popen", FakeClockPopen):
                    summary = clock_runner.run()
                self.assertEqual(summary["status"], "CLOCK_MEASURE_PASS_PENDING_ACCEPTANCE")
                self.gate(root, policy, entry, record_root, "close",
                          open_audit=opened, execution_started="yes")
                measurement = record_root / "CLOCK_MEASURE_ATTEMPT1" / "clock_measurement.json"
                value = json.loads(measurement.read_bytes())
                driver.validate_clock_measurement(
                    {"path": str(measurement), "sha256": sha(measurement)},
                    value["server_clock_offset_seconds"], datetime.now(timezone.utc))

                second = "scaleout_clock_remeasure_test_two"
                second_root, second_init = self.clock_init(root, second)
                self.gate(root, policy, second, second_root, "init",
                          expected_before_sha256=sha(policy), init_json=second_init)
                data = json.loads(policy.read_bytes())
                self.assertIn(entry, data)
                self.assertIn(second, data)
                self.assertNotEqual(data[entry]["bound_record_root"],
                                    data[second]["bound_record_root"])

    def test_mismatched_root_and_released_hold_are_rejected(self):
        with tempfile.TemporaryDirectory(dir=HERE) as tmp:
            root = Path(tmp)
            records = root / "records"
            records.mkdir()
            policy = root / "policy.json"
            policy.write_bytes((HANDOFF / "config" / "execution_policy.json").read_bytes())
            entry = "scaleout_clock_remeasure_test_negative"
            with mock.patch.object(clock_gate, "RECORDS_BASE", records):
                record_root, init = self.clock_init(root, entry)
                self.gate(root, policy, entry, record_root, "init",
                          expected_before_sha256=sha(policy), init_json=init)
                for index, changes in enumerate((
                        {"occupancy_released_user_confirmed": True},
                        {"occupancy_hold_user_guaranteed": False},
                        {"occupancy_window_id": ""})):
                    bad = self.approval(root, entry, record_root, **changes)
                    renamed = root / ("bad_approval_%d.json" % index)
                    bad.replace(renamed)
                    with self.assertRaises(clock_gate.Refused):
                        self.gate(root, policy, entry, record_root, "open",
                                  expected_before_sha256=sha(policy), approval_json=renamed)
                with self.assertRaises(clock_gate.Refused):
                    clock_gate.configure(entry, root / "wrong")


class FirstD0MetadataTests(unittest.TestCase):
    def test_fixed_init_record_binds_current_bytes(self):
        fixed = json.loads((HERE / "FIRST_D0_METADATA_RECEIPT_POLICY_INIT_V1.json").read_bytes())
        self.assertEqual(fixed["schema"], metadata_gate.INIT_SCHEMA)
        self.assertEqual(fixed["approved_gate_sha256"], sha(metadata_gate.__file__))
        self.assertEqual(fixed["approved_runner_sha256"], sha(metadata_runner.__file__))
        self.assertEqual(fixed["approved_receipt_tool_sha256"],
                         metadata_runner.RECEIPT_TOOL_SHA256)
        self.assertEqual(fixed["approved_receipt_spec_sha256"],
                         metadata_runner.RECEIPT_SPEC_SHA256)
        self.assertEqual(fixed["approved_acceptance_decision_sha256"],
                         metadata_runner.ACCEPTANCE_DECISION_SHA256)
        self.assertEqual(fixed["approved_request_document_sha256"],
                         sha(metadata_runner.REQUEST))

    def test_fixed_gate_and_real_runner_reach_mocked_ssh_boundary(self):
        with tempfile.TemporaryDirectory(dir=HERE) as tmp:
            root = Path(tmp)
            policy = root / "policy.json"
            policy.write_bytes((HANDOFF / "config" / "execution_policy.json").read_bytes())
            record = root / "FIRST_D0_METADATA_RECEIPT_ATTEMPT1"
            init = root / "init.json"
            init.write_bytes(canonical({
                "schema": metadata_gate.INIT_SCHEMA,
                "approved_gate_sha256": sha(metadata_gate.__file__),
                "approved_runner_sha256": sha(metadata_runner.__file__),
                "approved_receipt_tool_sha256": metadata_runner.RECEIPT_TOOL_SHA256,
                "approved_receipt_spec_sha256": metadata_runner.RECEIPT_SPEC_SHA256,
                "approved_acceptance_decision_sha256":
                    metadata_runner.ACCEPTANCE_DECISION_SHA256,
                "approved_request_document_sha256": sha(metadata_runner.REQUEST),
            }))
            approval = root / "approval.json"
            approval.write_bytes(canonical({
                "schema": metadata_gate.APPROVAL_SCHEMA, "attempt_number": 1,
                "user_approval_verbatim": "synthetic local test approval",
                "occupancy_window_id": "first-d0-metadata-test-hold",
                "occupancy_hold_user_guaranteed": True,
                "occupancy_released_user_confirmed": False,
                "other_mainline_server_action_running_user_confirmed": False,
                "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": 20,
                "vpn_connected_user_confirmed": True, "local_awake_user_confirmed": True,
                "request_document_sha256": sha(metadata_runner.REQUEST),
                "runner_sha256": sha(metadata_runner.__file__),
                "receipt_tool_sha256": metadata_runner.RECEIPT_TOOL_SHA256,
                "receipt_spec_sha256": metadata_runner.RECEIPT_SPEC_SHA256,
                "acceptance_decision_sha256": metadata_runner.ACCEPTANCE_DECISION_SHA256,
                "review_response_sha256": "b" * 64, "review_status": "PASS",
            }))
            init_audit = root / "init.audit"
            open_audit = root / "open.audit"
            close_audit = root / "close.audit"
            with ExitStack() as stack:
                stack.enter_context(mock.patch.object(metadata_gate, "RECORD_ROOT", root))
                stack.enter_context(mock.patch.object(metadata_gate, "RECORD", record))
                stack.enter_context(mock.patch.object(metadata_runner, "RECORD_ROOT", root))
                stack.enter_context(mock.patch.object(metadata_runner, "RECORD", record))
                metadata_gate.run([
                    "--mode", "init", "--policy", str(policy), "--audit", str(init_audit),
                    "--expected-before-sha256", sha(policy), "--init-json", str(init)])
                metadata_gate.run([
                    "--mode", "open", "--policy", str(policy), "--audit", str(open_audit),
                    "--expected-before-sha256", sha(policy), "--approval-json", str(approval)])
                metadata_runner.POLICY = policy
                with mock.patch.object(metadata_runner.subprocess, "Popen", FakeMetadataPopen):
                    summary = metadata_runner.run()
                self.assertEqual(summary["status"],
                                 "METADATA_RECEIPT_PASS_PENDING_ACCEPTANCE")
                self.assertIn(b"load1_limit", FakeMetadataPopen.last_input)
                self.assertIn(metadata_runner.RECEIPT_SPEC_SHA256.encode("ascii"),
                              FakeMetadataPopen.last_input)
                metadata_gate.run([
                    "--mode", "close", "--policy", str(policy), "--audit", str(close_audit),
                    "--open-audit", str(open_audit), "--execution-started", "yes"])
            entry = json.loads(policy.read_bytes())[metadata_gate.ENTRY]
            self.assertTrue(entry["execution_forbidden"])
            self.assertFalse(any(value is True for key, value in entry.items()
                                 if key.endswith("_authorized")))

    def test_released_hold_is_refused_before_open(self):
        value = {
            "schema": metadata_gate.APPROVAL_SCHEMA, "attempt_number": 1,
            "user_approval_verbatim": "x", "occupancy_window_id": "x",
            "occupancy_hold_user_guaranteed": True,
            "occupancy_released_user_confirmed": True,
            "other_mainline_server_action_running_user_confirmed": False,
            "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": 20,
            "vpn_connected_user_confirmed": True, "local_awake_user_confirmed": True,
            "request_document_sha256": "a" * 64, "runner_sha256": "b" * 64,
            "receipt_tool_sha256": "c" * 64, "receipt_spec_sha256": "d" * 64,
            "acceptance_decision_sha256": "e" * 64,
            "review_response_sha256": "f" * 64, "review_status": "PASS",
        }
        with tempfile.TemporaryDirectory(dir=HERE) as tmp:
            path = Path(tmp) / "approval.json"
            path.write_bytes(canonical(value))
            with self.assertRaises(metadata_gate.Refused):
                metadata_gate.read_approval(path)


if __name__ == "__main__":
    unittest.main(verbosity=2)
