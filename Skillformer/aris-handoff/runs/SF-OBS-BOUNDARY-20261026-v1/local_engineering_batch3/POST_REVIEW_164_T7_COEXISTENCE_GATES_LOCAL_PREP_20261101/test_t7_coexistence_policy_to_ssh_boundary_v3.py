"""Add the real batch-extract SSH boundary to the v2 coexistence tests.

The v1/v2 files and both earlier evidence attempts stay unchanged.  This file
reuses all v2 tests and adds two extraction-path cases.  The cases use the real
T7-aware gate, the real batch runner v2, the real driver v12 and a byte copy of
the real policy.  Only ``subprocess.Popen`` is replaced at the worker SSH
creation boundary; no SSH process can be created.
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest import mock

import test_t7_coexistence_policy_to_ssh_boundary_v2 as _v2


_v1 = _v2._v1
batch_gate = _v1.batch_gate
batch_runner = _v1.batch_runner
driver_v12 = _v1.driver_v12
ledger_v2 = _v1.ledger_v2
TEST_TEMP_ROOT = _v1.TEST_TEMP_ROOT
TOOLS = _v1.TOOLS

if str(TOOLS) not in __import__("sys").path:
    __import__("sys").path.insert(0, str(TOOLS))
import test_formal_scaleout_driver_v11 as driver_fixture


def fresh_clock_measurement(now):
    midpoint = now.replace(microsecond=0) - timedelta(minutes=10)
    local_before = midpoint - timedelta(seconds=1)
    server_seconds = int(midpoint.timestamp()) - 240
    return {
        "schema": "skillformer_server_clock_offset_measurement_v1",
        "contract_id": driver_v12.CONTRACT,
        "server_clock_offset_seconds": -240,
        "round_trip_seconds": 2.0,
        "measured_at_utc": midpoint.isoformat(),
        "server_output": "%d.000000000" % server_seconds,
        "local_before_utc": local_before.isoformat(),
    }


@unittest.skipUnless(os.name == "nt", "fixed OpenSSH runner is Windows-only")
class BatchExtractCoexistenceBoundaryTests(unittest.TestCase):
    """Exercise both coexistence paths through real run_batch to worker SSH."""

    @classmethod
    def setUpClass(cls):
        TEST_TEMP_ROOT.mkdir(exist_ok=True)
        cls.real_policy_sha = _v1.sha(_v1.REAL_POLICY)

    @classmethod
    def tearDownClass(cls):
        if TEST_TEMP_ROOT.is_dir() and not any(TEST_TEMP_ROOT.iterdir()):
            TEST_TEMP_ROOT.rmdir()

    def tearDown(self):
        self.assertEqual(_v1.sha(_v1.REAL_POLICY), self.real_policy_sha)

    def approval(self, batch_id, action, request_sha, plan_sha, running):
        return {
            "schema": batch_gate.APPROVAL_SCHEMA,
            "batch_id": batch_id,
            "action": action,
            "attempt_number": 1,
            "user_approval_verbatim": "synthetic local-only approval",
            "other_mainline_hold_until_release_verbatim": (
                "synthetic hold: no new approvals; existing T7 may continue"),
            "other_mainline_server_action_running_user_confirmed": running,
            "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": (
                60 if action == "batch-extract" else 20),
            "t7_coexistence_user_verbatim": (
                batch_gate.T7_COEXISTENCE_USER_VERBATIM if running else None),
            "t7_coexistence_reply_sha256": (
                batch_gate.T7_COEXISTENCE_REPLY_SHA256 if running else None),
            "request_document_sha256": request_sha,
            "runner_sha256": _v1.sha(batch_runner.__file__),
            "plan_sha256": plan_sha,
            "review_response_sha256": "b" * 64,
            "review_status": "PASS",
        }

    def make_fixture(self, temp, batch_id):
        root = Path(temp)
        context_root = root / "context"
        context_root.mkdir()
        context = driver_fixture.Context(
            context_root, parents=(driver_fixture.P1,), role="D0")
        now = datetime.now(timezone.utc)
        context.plan.update({
            "true_start_deadline_utc": (now + timedelta(hours=2)).isoformat(),
            "true_next_mainline_action_utc": (now + timedelta(hours=3)).isoformat(),
            "created_at_utc": now.isoformat(),
            "server_clock_offset_seconds": -240,
            "clock_safety_margin_seconds": 300,
            "mainline_time_clock_basis": "local",
            "remote_worker": {
                "python": (driver_v12.transport.WORK
                           + "/env/sf_server_cu128/bin/python"),
                "path": (driver_v12.transport.WORK
                         + "/tools/scaleout_rchar_v4_v1/"
                           "formal_scaleout_remote_worker_v12.py"),
                "sha256": "e385043cf21801c6e35f3db2cc7b64e9fe52d3ce82f937ba4dbc80a43e154132",
            },
        })
        clock_path = Path(context.plan["clock_offset_measurement"]["path"])
        _v1.write_json(clock_path, fresh_clock_measurement(now))
        context.plan["clock_offset_measurement"]["sha256"] = _v1.sha(clock_path)

        batches = context.work / "batches"
        batch = batches / batch_id
        bundle = batch / "bundle"
        bundle.mkdir(parents=True)
        plan = bundle / "plan.json"
        plan.write_bytes(_v1.canonical(context.plan))
        script = batch / "control_upload.sh"
        script.write_bytes(b"#!/bin/bash\nset -euo pipefail\nprintf 'never reached\\n'\n")
        manifest = batch / "control_upload_manifest.json"
        _v1.write_json(manifest, {
            "batch_id": batch_id,
            "plan": {"sha256": _v1.sha(plan)},
            "script_sha256": _v1.sha(script),
            "files": [],
        })
        request = root / "request.md"
        request.write_text("synthetic extraction boundary request\n", encoding="utf-8")
        policy = root / "policy.json"
        shutil.copyfile(_v1.REAL_POLICY, policy)

        batch_gate._v8.BATCHES_ROOT = batches
        batch_runner._v1.BATCHES_ROOT = batches
        batch_runner._v1.POLICY = policy
        init = root / "init.json"
        _v1.write_json(init, {
            "schema": "skillformer_scaleout_batch_init_v1",
            "batch_id": batch_id,
            "approved_gate_sha256": _v1.sha(batch_gate.__file__),
            "approved_runner_sha256": _v1.sha(batch_runner.__file__),
            "approved_plan_sha256": _v1.sha(plan),
            "approved_driver_sha256": _v1.sha(driver_v12.__file__),
            "approved_ledger_v2_sha256": _v1.sha(ledger_v2.__file__),
            "approved_role": "D0",
            "approved_upload_manifest_sha256": _v1.sha(manifest),
            "request_document_sha256": _v1.sha(request),
        })
        entry = "scaleout_batch_" + batch_id
        self.assertEqual(batch_gate.run([
            "--mode", "init", "--entry", entry, "--policy", str(policy),
            "--audit", str(root / "init_audit.json"),
            "--expected-before-sha256", _v1.sha(policy),
            "--init-json", str(init),
        ]), 0)
        return root, policy, batch, request, entry

    def open_action(self, root, policy, entry, approval, suffix):
        approval_path = root / (suffix + "_approval.json")
        _v1.write_json(approval_path, approval)
        audit = root / (suffix + "_open_audit.json")
        self.assertEqual(batch_gate.run([
            "--mode", "open", "--entry", entry, "--policy", str(policy),
            "--audit", str(audit), "--expected-before-sha256", _v1.sha(policy),
            "--approval-json", str(approval_path),
        ]), 0)
        return audit

    def close_action(self, root, policy, entry, audit, suffix):
        self.assertEqual(batch_gate.run([
            "--mode", "close", "--entry", entry, "--policy", str(policy),
            "--audit", str(root / (suffix + "_close_audit.json")),
            "--open-audit", str(audit), "--execution-started", "yes",
        ]), 0)

    def record_synthetic_control_pass(self, root, policy, batch, request,
                                      entry, batch_id, running):
        plan_sha = _v1.sha(batch / "bundle" / "plan.json")
        approval = self.approval(
            batch_id, "control-upload", _v1.sha(request), plan_sha, running)
        opened = self.open_action(root, policy, entry, approval, "control")
        record = batch / "CONTROL_UPLOAD_ATTEMPT1"
        record.mkdir()
        summary = record / "SUMMARY.json"
        _v1.write_json(summary, {
            "schema": "skillformer_scaleout_batch_control_summary_v1",
            "status": "CONTROL_UPLOAD_PASS_PENDING_ACCEPTANCE",
        })
        self.close_action(root, policy, entry, opened, "control")
        acceptance = root / "control_acceptance.md"
        acceptance.write_text("synthetic control evidence\n", encoding="utf-8")
        review = root / "control_review.md"
        review.write_text("synthetic review\n", encoding="utf-8")
        self.assertEqual(batch_gate.run([
            "--mode", "record-result", "--entry", entry,
            "--policy", str(policy),
            "--audit", str(root / "control_result_audit.json"),
            "--expected-before-sha256", _v1.sha(policy),
            "--action", "control-upload", "--attempt-number", "1",
            "--result", "PASS",
            "--summary-status", "CONTROL_UPLOAD_PASS_PENDING_ACCEPTANCE",
            "--summary-sha256", _v1.sha(summary),
            "--acceptance-report", str(acceptance),
            "--review-response", str(review),
            "--review-response-sha256", _v1.sha(review),
        ]), 0)

    def reach_extract_boundary(self, running):
        batch_id = "t7extracttrue" if running else "t7extractfalse"
        with tempfile.TemporaryDirectory(dir=str(TEST_TEMP_ROOT)) as temp:
            root, policy, batch, request, entry = self.make_fixture(temp, batch_id)
            self.record_synthetic_control_pass(
                root, policy, batch, request, entry, batch_id, running)
            plan_sha = _v1.sha(batch / "bundle" / "plan.json")
            approval = self.approval(
                batch_id, "batch-extract", _v1.sha(request), plan_sha, running)
            opened = self.open_action(root, policy, entry, approval, "extract")
            captured = {}

            def boundary(*args, **kwargs):
                captured["args"] = args
                captured["kwargs"] = kwargs
                raise _v1.SSHLaunchReached()

            with mock.patch.object(subprocess, "Popen", side_effect=boundary), \
                    self.assertRaises(_v1.SSHLaunchReached):
                batch_runner.main([batch_id, "batch-extract"])
            self.assertEqual(captured["kwargs"].get("shell"), False)
            argv = captured["args"][0]
            self.assertTrue(str(argv[0]).lower().endswith("ssh.exe"))
            attempts = list((batch / "BATCH_EXTRACT_ATTEMPT1").glob("*/worker_argv.json"))
            self.assertEqual(len(attempts), 1)
            recorded = json.loads(attempts[0].read_text(encoding="utf-8"))["argv"]
            self.assertEqual(recorded, argv)
            self.close_action(root, policy, entry, opened, "extract")

    def test_false_path_real_gate_runner_and_run_batch_reach_worker_ssh(self):
        self.reach_extract_boundary(False)

    def test_true_t7_path_real_gate_runner_and_run_batch_reach_worker_ssh(self):
        self.reach_extract_boundary(True)

    def test_batch_extract_false_path_keeps_sixty_minute_gate(self):
        with tempfile.TemporaryDirectory(dir=str(TEST_TEMP_ROOT)) as temp:
            root, policy, batch, request, entry = self.make_fixture(
                temp, "t7extractquietbad")
            self.record_synthetic_control_pass(
                root, policy, batch, request, entry, "t7extractquietbad", False)
            approval = self.approval(
                "t7extractquietbad", "batch-extract", _v1.sha(request),
                _v1.sha(batch / "bundle" / "plan.json"), False)
            approval[
                "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed"] = 59
            path = root / "bad_extract_approval.json"
            _v1.write_json(path, approval)
            with self.assertRaisesRegex(batch_gate.Refused, "quiet-window"):
                batch_gate.run([
                    "--mode", "open", "--entry", entry, "--policy", str(policy),
                    "--audit", str(root / "bad_extract_open.json"),
                    "--expected-before-sha256", _v1.sha(policy),
                    "--approval-json", str(path),
                ])


if __name__ == "__main__":
    unittest.main(verbosity=2)
