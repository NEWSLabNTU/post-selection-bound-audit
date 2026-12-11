"""Local policy-copy tests to both control and worker SSH launch boundaries.

The real T7-aware gate v9, runner v3 and driver v13 ``run_batch`` are used.
Only ``subprocess.Popen`` at the exact SSH launch boundary is replaced.  The
real policy is hashed before and after and is never edited.
"""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest import mock


PACKAGE = Path(__file__).resolve().parent
HANDOFF = PACKAGE.parents[3]
TOOLS = HANDOFF / "tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import formal_extraction_ledger_v2 as ledger_v2
import formal_scaleout_driver_v13 as driver
import scaleout_batch_runner_v3 as runner
import scaleout_light_runner_v4 as light_runner
import test_formal_scaleout_driver_v11 as driver_fixture
import update_execution_policy_gate_v9 as gate


REAL_POLICY = HANDOFF / "config" / "execution_policy.json"
SCALEOUT = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
            "local_engineering_batch3" / "SCALEOUT_BATCHES_20261031")
TOOLS_BATCH_SOURCE = SCALEOUT / "rcharv4tools03"
SHORT_TEMP_ROOT = HANDOFF / "tmp_gate_wait_boundary"


class SSHLaunchReached(BaseException):
    pass


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":")) + "\n").encode()


def write_json(path, value):
    Path(path).write_bytes(canonical(value))


def fresh_clock_measurement(now):
    midpoint = now.replace(microsecond=0) - timedelta(minutes=5)
    local_before = midpoint - timedelta(seconds=1)
    server_seconds = int(midpoint.timestamp()) - 240
    return {
        "schema": "skillformer_server_clock_offset_measurement_v1",
        "contract_id": driver.CONTRACT,
        "server_clock_offset_seconds": -240,
        "round_trip_seconds": 2.0,
        "measured_at_utc": midpoint.isoformat(),
        "server_output": "%d.000000000" % server_seconds,
        "local_before_utc": local_before.isoformat(),
    }


@unittest.skipUnless(os.name == "nt", "fixed OpenSSH runner is Windows-only")
class PolicyToSSHBoundaryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.real_policy_sha = sha(REAL_POLICY)
        SHORT_TEMP_ROOT.mkdir(exist_ok=True)

    @classmethod
    def tearDownClass(cls):
        if SHORT_TEMP_ROOT.is_dir() and not any(SHORT_TEMP_ROOT.iterdir()):
            SHORT_TEMP_ROOT.rmdir()

    def tearDown(self):
        self.assertEqual(sha(REAL_POLICY), self.real_policy_sha)

    @staticmethod
    def approval(batch_id, action, request_sha, plan_sha):
        return {
            "schema": gate.APPROVAL_SCHEMA, "batch_id": batch_id,
            "action": action, "attempt_number": 1,
            "user_approval_verbatim": "synthetic local-only policy-copy test",
            "other_mainline_hold_until_release_verbatim":
                "synthetic hold used only in a local policy copy",
            "other_mainline_server_action_running_user_confirmed": False,
            "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed":
                60 if action == "batch-extract" else 20,
            "t7_coexistence_user_verbatim": None,
            "t7_coexistence_reply_sha256": None,
            "request_document_sha256": request_sha,
            "runner_sha256": sha(runner.__file__), "plan_sha256": plan_sha,
            "review_response_sha256": "b" * 64, "review_status": "PASS",
        }

    @staticmethod
    def init_entry(root, policy, batches, batch_id, request, plan, manifest):
        entry = "scaleout_batch_" + batch_id
        init = root / "init.json"
        write_json(init, {
            "schema": "skillformer_scaleout_batch_init_v1", "batch_id": batch_id,
            "approved_gate_sha256": sha(gate.__file__),
            "approved_runner_sha256": sha(runner.__file__),
            "approved_plan_sha256": sha(plan),
            "approved_driver_sha256": sha(driver.__file__),
            "approved_ledger_v2_sha256": sha(ledger_v2.__file__),
            "approved_role": "D0",
            "approved_upload_manifest_sha256": sha(manifest),
            "request_document_sha256": sha(request),
        })
        gate._v8.BATCHES_ROOT = batches
        runner._v1.BATCHES_ROOT = batches
        runner._v1.POLICY = policy
        rc = gate.run(["--mode", "init", "--entry", entry,
                       "--policy", str(policy), "--audit", str(root / "init_audit.json"),
                       "--expected-before-sha256", sha(policy),
                       "--init-json", str(init)])
        if rc != 0:
            raise AssertionError("gate init failed")
        return entry

    def open_action(self, root, policy, entry, approval, name):
        approval_path = root / (name + "_approval.json")
        write_json(approval_path, approval)
        audit = root / (name + "_open.json")
        self.assertEqual(gate.run([
            "--mode", "open", "--entry", entry, "--policy", str(policy),
            "--audit", str(audit), "--expected-before-sha256", sha(policy),
            "--approval-json", str(approval_path)]), 0)
        return audit

    def close_action(self, root, policy, entry, open_audit, name):
        self.assertEqual(gate.run([
            "--mode", "close", "--entry", entry, "--policy", str(policy),
            "--audit", str(root / (name + "_close.json")),
            "--open-audit", str(open_audit), "--execution-started", "yes"]), 0)

    def record_control_pass(self, root, policy, batch, entry):
        record = batch / "CONTROL_UPLOAD_ATTEMPT1"
        record.mkdir(exist_ok=True)
        summary = record / "SUMMARY.json"
        write_json(summary, {
            "schema": "skillformer_scaleout_batch_control_summary_v1",
            "status": "CONTROL_UPLOAD_PASS_PENDING_ACCEPTANCE"})
        acceptance = root / "control_acceptance.md"
        acceptance.write_text("synthetic policy-copy acceptance\n", encoding="utf-8")
        review = root / "control_review.md"
        review.write_text("synthetic policy-copy review\n", encoding="utf-8")
        self.assertEqual(gate.run([
            "--mode", "record-result", "--entry", entry,
            "--policy", str(policy), "--audit", str(root / "control_result.json"),
            "--expected-before-sha256", sha(policy), "--action", "control-upload",
            "--attempt-number", "1", "--result", "PASS",
            "--summary-status", "CONTROL_UPLOAD_PASS_PENDING_ACCEPTANCE",
            "--summary-sha256", sha(summary), "--acceptance-report", str(acceptance),
            "--review-response", str(review), "--review-response-sha256", sha(review)]), 0)

    def test_real_gate_and_runner_reach_control_upload_ssh_with_fixed_timeouts(self):
        with tempfile.TemporaryDirectory(dir=SHORT_TEMP_ROOT) as temp:
            root = Path(temp).resolve()
            policy = root / "policy.json"
            shutil.copy2(REAL_POLICY, policy)
            batches = root / "batches"
            batch_id = "gatewaittoolsboundary"
            batch = batches / batch_id
            batch.mkdir(parents=True)
            for name in ("control_upload.sh", "control_upload_manifest.json", "plan.json"):
                shutil.copy2(TOOLS_BATCH_SOURCE / name, batch / name)
            manifest_value = json.loads((batch / "control_upload_manifest.json").read_bytes())
            manifest_value["batch_id"] = batch_id
            write_json(batch / "control_upload_manifest.json", manifest_value)
            plan_value = json.loads((batch / "plan.json").read_bytes())
            plan_value["batch_id"] = batch_id
            (batch / "plan.json").write_text(json.dumps(plan_value, indent=1) + "\n", encoding="utf-8")
            manifest_value["plan"] = {"path": str((batch / "plan.json").resolve()),
                                      "sha256": sha(batch / "plan.json")}
            write_json(batch / "control_upload_manifest.json", manifest_value)
            request = root / "request.md"
            request.write_text("synthetic control boundary request\n", encoding="utf-8")
            old_gate_root, old_runner_root = gate._v8.BATCHES_ROOT, runner._v1.BATCHES_ROOT
            old_policy = runner._v1.POLICY
            try:
                entry = self.init_entry(root, policy, batches, batch_id, request,
                                        batch / "plan.json", batch / "control_upload_manifest.json")
                opened = self.open_action(
                    root, policy, entry,
                    self.approval(batch_id, "control-upload", sha(request),
                                  sha(batch / "plan.json")), "control")
                captured = {}

                def boundary(*args, **kwargs):
                    captured["args"], captured["kwargs"] = args, kwargs
                    raise SSHLaunchReached()

                with mock.patch.object(light_runner.subprocess, "Popen", side_effect=boundary), \
                        self.assertRaises(SSHLaunchReached):
                    runner.main([batch_id, "control-upload"])
                argv = captured["args"][0]
                self.assertTrue(str(argv[0]).lower().endswith("ssh.exe"), repr(argv))
                self.assertEqual(captured["kwargs"].get("shell"), False)
                self.assertIn("1920", argv[-1])
                self.assertEqual(runner.CONTROL_SSH_LIMIT_SECONDS, 1980)
                self.close_action(root, policy, entry, opened, "control")
            finally:
                gate._v8.BATCHES_ROOT = old_gate_root
                runner._v1.BATCHES_ROOT = old_runner_root
                runner._v1.POLICY = old_policy

    def test_real_gate_runner_and_run_batch_reach_worker_ssh(self):
        old_target = driver_fixture.target
        old_worker_path = driver_fixture.WORKER_PATH
        old_worker_sha = driver_fixture.WORKER_SHA
        old_gate_root, old_runner_root = gate._v8.BATCHES_ROOT, runner._v1.BATCHES_ROOT
        old_policy = runner._v1.POLICY
        driver_fixture.target = driver
        driver_fixture.WORKER_PATH = (driver.transport.WORK
                                      + "/tools/scaleout_rchar_v4_v2/"
                                        "formal_scaleout_remote_worker_v13.py")
        driver_fixture.WORKER_SHA = sha(TOOLS / "formal_scaleout_remote_worker_v13.py")
        try:
            with tempfile.TemporaryDirectory(dir=SHORT_TEMP_ROOT) as temp:
                root = Path(temp).resolve()
                context_root = root / "context"
                context_root.mkdir()
                context = driver_fixture.Context(
                    context_root, parents=(driver_fixture.P1,), role="D0")
                now = datetime.now(timezone.utc)
                context.plan.update({
                    "true_start_deadline_utc": (now + timedelta(hours=2)).isoformat(),
                    "true_next_mainline_action_utc": (now + timedelta(hours=3)).isoformat(),
                    "created_at_utc": now.isoformat(),
                    "remote_worker": {
                        "python": driver.transport.WORK + "/env/sf_server_cu128/bin/python",
                        "path": driver_fixture.WORKER_PATH,
                        "sha256": driver_fixture.WORKER_SHA,
                    },
                })
                clock_path = Path(context.plan["clock_offset_measurement"]["path"])
                write_json(clock_path, fresh_clock_measurement(now))
                context.plan["clock_offset_measurement"]["sha256"] = sha(clock_path)
                batches = context.work / "batches"
                batch_id = "gatewaitruntimeboundary"
                batch = batches / batch_id
                bundle = batch / "bundle"
                bundle.mkdir(parents=True)
                plan = bundle / "plan.json"
                plan.write_bytes(canonical(context.plan))
                script = batch / "control_upload.sh"
                script.write_bytes(b"#!/bin/bash\nset -eu\nprintf never-reached\\n\n")
                manifest = batch / "control_upload_manifest.json"
                write_json(manifest, {"batch_id": batch_id,
                                      "plan": {"sha256": sha(plan)},
                                      "script_sha256": sha(script), "files": []})
                request = root / "request.md"
                request.write_text("synthetic runtime boundary request\n", encoding="utf-8")
                policy = root / "policy.json"
                shutil.copy2(REAL_POLICY, policy)
                entry = self.init_entry(root, policy, batches, batch_id, request, plan, manifest)

                control_open = self.open_action(
                    root, policy, entry,
                    self.approval(batch_id, "control-upload", sha(request), sha(plan)),
                    "control")
                (batch / "CONTROL_UPLOAD_ATTEMPT1").mkdir()
                self.close_action(root, policy, entry, control_open, "control")
                self.record_control_pass(root, policy, batch, entry)

                extract_open = self.open_action(
                    root, policy, entry,
                    self.approval(batch_id, "batch-extract", sha(request), sha(plan)),
                    "extract")
                captured = {}

                def boundary(*args, **kwargs):
                    captured["args"], captured["kwargs"] = args, kwargs
                    raise SSHLaunchReached()

                # Prime the standard library's Windows platform cache before
                # replacing Popen, so the only intercepted process is SSH.
                __import__("platform").system()
                with mock.patch.object(subprocess, "Popen", side_effect=boundary), \
                        self.assertRaises(SSHLaunchReached):
                    runner.main([batch_id, "batch-extract"])
                argv = captured["args"][0]
                self.assertTrue(str(argv[0]).lower().endswith("ssh.exe"), repr(argv))
                self.assertEqual(captured["kwargs"].get("shell"), False)
                worker_argv_files = list((batch / "BATCH_EXTRACT_ATTEMPT1").glob("*/worker_argv.json"))
                self.assertEqual(len(worker_argv_files), 1)
                recorded = json.loads(worker_argv_files[0].read_bytes())["argv"]
                self.assertEqual(recorded, argv)
                self.close_action(root, policy, entry, extract_open, "extract")
        finally:
            driver_fixture.target = old_target
            driver_fixture.WORKER_PATH = old_worker_path
            driver_fixture.WORKER_SHA = old_worker_sha
            gate._v8.BATCHES_ROOT = old_gate_root
            runner._v1.BATCHES_ROOT = old_runner_root
            runner._v1.POLICY = old_policy


if __name__ == "__main__":
    unittest.main(verbosity=2)
