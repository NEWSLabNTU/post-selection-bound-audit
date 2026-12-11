"""Local-only T7 coexistence gate/runner tests.

The tests use the real new gates, real clock runner v3, real batch runner v2,
and byte-for-byte copies of the real policy.  Only ``subprocess.Popen`` at the
SSH creation boundary is replaced.  No network call is possible and the real
policy is never edited.
"""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path, PurePosixPath
from unittest import mock


PROJECT = Path(r"D:\Codex\Skillformer")
HANDOFF = PROJECT / "aris-handoff"
TOOLS = HANDOFF / "tools"
PACKAGE = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" /
           "POST_REVIEW_164_T7_COEXISTENCE_GATES_LOCAL_PREP_20261101")
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import formal_extraction_ledger_v2 as ledger_v2
import formal_scaleout_driver_v12 as driver_v12
import formal_scaleout_remote_worker_v12 as remote_worker_v12
import scaleout_batch_runner_v2 as batch_runner
import scaleout_clock_runner_v3 as clock_runner
import scaleout_light_runner_v4 as light_runner
import update_execution_policy_gate_v9 as batch_gate
import update_scaleout_clock_gate_v2 as clock_gate


REAL_POLICY = HANDOFF / "config" / "execution_policy.json"
CLOCK_INIT = PACKAGE / "CLOCK_POLICY_INIT_V3.json"
TEST_TEMP_ROOT = PACKAGE / "LOCAL_TEST_TEMP_T7_V1"


class SSHLaunchReached(BaseException):
    pass


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True,
                       separators=(",", ":")) + "\n").encode("utf-8")


def write_json(path, value):
    Path(path).write_bytes(canonical(value))
    return sha(path)


@unittest.skipUnless(os.name == "nt", "fixed OpenSSH runners are Windows-only")
class ClockCoexistenceBoundaryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.real_policy_sha = sha(REAL_POLICY)
        TEST_TEMP_ROOT.mkdir(exist_ok=False)

    @classmethod
    def tearDownClass(cls):
        if TEST_TEMP_ROOT.is_dir() and not any(TEST_TEMP_ROOT.iterdir()):
            TEST_TEMP_ROOT.rmdir()

    def tearDown(self):
        self.assertEqual(sha(REAL_POLICY), self.real_policy_sha)

    def approval(self, running=False, **changes):
        value = {
            "schema": clock_gate.APPROVAL_SCHEMA,
            "attempt_number": 1,
            "user_approval_verbatim": "synthetic local-only approval",
            "occupancy_window_id": "synthetic-t7-clock-hold",
            "occupancy_hold_user_guaranteed": True,
            "occupancy_released_user_confirmed": False,
            "other_mainline_server_action_running_user_confirmed": running,
            "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": 20,
            "t7_coexistence_user_verbatim": (
                clock_gate.T7_COEXISTENCE_USER_VERBATIM if running else None),
            "t7_coexistence_reply_sha256": (
                clock_gate.T7_COEXISTENCE_REPLY_SHA256 if running else None),
            "vpn_connected_user_confirmed": True,
            "local_awake_user_confirmed": True,
            "request_document_sha256": sha(clock_runner.REQUEST),
            "runner_sha256": sha(clock_runner.__file__),
            "clock_tool_sha256": clock_runner.CLOCK_TOOL_SHA256,
            "driver_formula_source_sha256":
                clock_runner.DRIVER_FORMULA_SOURCE_SHA256,
            "review_response_sha256": "a" * 64,
            "review_status": "PASS",
        }
        value.update(changes)
        return value

    def initialized(self, temp):
        root = Path(temp)
        policy = root / "policy.json"
        shutil.copyfile(REAL_POLICY, policy)
        records = root / "clock_records"
        records.mkdir()
        clock_gate.RECORD_ROOT = records
        clock_gate.RECORD = records / "CLOCK_MEASURE_ATTEMPT1"
        clock_gate._v1.RECORD_ROOT = records
        clock_gate._v1.RECORD = clock_gate.RECORD
        clock_runner._v2.POLICY = policy
        clock_runner._v2.RECORD_ROOT = records
        clock_runner._v2.RECORD = clock_gate.RECORD
        audit = root / "init_audit.json"
        self.assertEqual(clock_gate.run([
            "--mode", "init", "--policy", str(policy), "--audit", str(audit),
            "--expected-before-sha256", sha(policy),
            "--init-json", str(CLOCK_INIT),
        ]), 0)
        return root, policy

    def open_gate(self, root, policy, approval):
        path = root / "approval.json"
        write_json(path, approval)
        audit = root / "open_audit.json"
        self.assertEqual(clock_gate.run([
            "--mode", "open", "--policy", str(policy), "--audit", str(audit),
            "--expected-before-sha256", sha(policy),
            "--approval-json", str(path),
        ]), 0)
        return audit

    def close_gate(self, root, policy, open_audit):
        self.assertEqual(clock_gate.run([
            "--mode", "close", "--policy", str(policy),
            "--audit", str(root / "close_audit.json"),
            "--open-audit", str(open_audit), "--execution-started", "yes",
        ]), 0)
        entry = json.loads(policy.read_text(encoding="utf-8"))[clock_gate.ENTRY]
        self.assertTrue(entry["execution_forbidden"])
        self.assertFalse(any(value for key, value in entry.items()
                             if key.endswith("_authorized")))

    def reach_boundary(self, running):
        with tempfile.TemporaryDirectory(dir=str(TEST_TEMP_ROOT)) as temp:
            root, policy = self.initialized(temp)
            opened = self.open_gate(root, policy, self.approval(running=running))
            captured = {}

            def boundary(*args, **kwargs):
                captured["args"] = args
                captured["kwargs"] = kwargs
                raise SSHLaunchReached()

            with mock.patch.object(clock_runner._v2.subprocess, "Popen",
                                   side_effect=boundary), \
                    self.assertRaises(SSHLaunchReached):
                clock_runner.run()
            self.assertEqual(captured["kwargs"].get("shell"), False)
            self.assertTrue(str(captured["args"][0][0]).lower().endswith("ssh.exe"))
            self.assertEqual(captured["args"][0][-1], "/usr/bin/date -u +%s.%N")
            self.close_gate(root, policy, opened)

    def test_false_path_real_gate_and_runner_reach_ssh_boundary(self):
        self.reach_boundary(False)

    def test_true_t7_path_real_gate_and_runner_reach_ssh_boundary(self):
        self.reach_boundary(True)

    def assert_open_refused(self, approval, message):
        with tempfile.TemporaryDirectory(dir=str(TEST_TEMP_ROOT)) as temp:
            root, policy = self.initialized(temp)
            path = root / "bad_approval.json"
            write_json(path, approval)
            with self.assertRaisesRegex(clock_gate.Refused, message):
                clock_gate.run([
                    "--mode", "open", "--policy", str(policy),
                    "--audit", str(root / "bad_open.json"),
                    "--expected-before-sha256", sha(policy),
                    "--approval-json", str(path),
                ])
            self.assertFalse(clock_gate.RECORD.exists())

    def test_true_path_missing_reply_sha_is_refused(self):
        self.assert_open_refused(
            self.approval(True, t7_coexistence_reply_sha256=None),
            "reply SHA-256 differs")

    def test_true_path_changed_user_text_is_refused(self):
        self.assert_open_refused(
            self.approval(True, t7_coexistence_user_verbatim="changed"),
            "exact user T7 coexistence decision differs")

    def test_false_path_cannot_smuggle_t7_evidence(self):
        self.assert_open_refused(
            self.approval(False, t7_coexistence_reply_sha256="a" * 64),
            "must be null")

    def test_false_path_keeps_old_twenty_minute_gate(self):
        self.assert_open_refused(
            self.approval(False,
                other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed=19),
            "active-hold facts differ")


@unittest.skipUnless(os.name == "nt", "fixed OpenSSH runner is Windows-only")
class BatchCoexistenceBoundaryTests(unittest.TestCase):
    def approval(self, batch_id, request_sha, plan_sha, running=False, **changes):
        value = {
            "schema": batch_gate.APPROVAL_SCHEMA,
            "batch_id": batch_id,
            "action": "control-upload",
            "attempt_number": 1,
            "user_approval_verbatim": "synthetic local-only approval",
            "other_mainline_hold_until_release_verbatim":
                "synthetic hold: no new approvals; existing T7 may continue",
            "other_mainline_server_action_running_user_confirmed": running,
            "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": 20,
            "t7_coexistence_user_verbatim": (
                batch_gate.T7_COEXISTENCE_USER_VERBATIM if running else None),
            "t7_coexistence_reply_sha256": (
                batch_gate.T7_COEXISTENCE_REPLY_SHA256 if running else None),
            "request_document_sha256": request_sha,
            "runner_sha256": sha(batch_runner.__file__),
            "plan_sha256": plan_sha,
            "review_response_sha256": "b" * 64,
            "review_status": "PASS",
        }
        value.update(changes)
        return value

    def initialized(self, temp, batch_id):
        root = Path(temp)
        policy = root / "policy.json"
        shutil.copyfile(REAL_POLICY, policy)
        batches = root / "batches"
        batch = batches / batch_id
        batch.mkdir(parents=True)
        script = batch / "control_upload.sh"
        script.write_bytes(b"#!/bin/bash\nset -euo pipefail\nprintf 'never reached\\n'\n")
        plan = batch / "plan.json"
        plan.write_bytes(canonical({"schema": "synthetic_boundary_plan"}))
        manifest = batch / "control_upload_manifest.json"
        write_json(manifest, {
            "batch_id": batch_id,
            "plan": {"sha256": sha(plan)},
            "script_sha256": sha(script),
            "files": [],
        })
        request = root / "request.md"
        request.write_text("synthetic local boundary request\n", encoding="utf-8")

        batch_gate._v8.BATCHES_ROOT = batches
        batch_runner._v1.BATCHES_ROOT = batches
        batch_runner._v1.POLICY = policy
        init = root / "init.json"
        write_json(init, {
            "schema": "skillformer_scaleout_batch_init_v1",
            "batch_id": batch_id,
            "approved_gate_sha256": sha(batch_gate.__file__),
            "approved_runner_sha256": sha(batch_runner.__file__),
            "approved_plan_sha256": sha(plan),
            "approved_driver_sha256": sha(driver_v12.__file__),
            "approved_ledger_v2_sha256": sha(ledger_v2.__file__),
            "approved_role": "D0",
            "approved_upload_manifest_sha256": sha(manifest),
            "request_document_sha256": sha(request),
        })
        entry = "scaleout_batch_" + batch_id
        self.assertEqual(batch_gate.run([
            "--mode", "init", "--entry", entry, "--policy", str(policy),
            "--audit", str(root / "init_audit.json"),
            "--expected-before-sha256", sha(policy), "--init-json", str(init),
        ]), 0)
        return root, policy, batches, batch, request, entry

    def reach_boundary(self, running):
        batch_id = "t7batchtrue" if running else "t7batchfalse"
        with tempfile.TemporaryDirectory(dir=str(TEST_TEMP_ROOT)) as temp:
            root, policy, _batches, batch, request, entry = self.initialized(
                temp, batch_id)
            approval = root / "approval.json"
            write_json(approval, self.approval(
                batch_id, sha(request), sha(batch / "plan.json"), running))
            opened = root / "open_audit.json"
            self.assertEqual(batch_gate.run([
                "--mode", "open", "--entry", entry, "--policy", str(policy),
                "--audit", str(opened), "--expected-before-sha256", sha(policy),
                "--approval-json", str(approval),
            ]), 0)
            captured = {}

            def boundary(*args, **kwargs):
                captured["args"] = args
                captured["kwargs"] = kwargs
                raise SSHLaunchReached()

            with mock.patch.object(light_runner.subprocess, "Popen",
                                   side_effect=boundary), \
                    self.assertRaises(SSHLaunchReached):
                batch_runner.main([batch_id, "control-upload"])
            self.assertEqual(captured["kwargs"].get("shell"), False)
            self.assertTrue(str(captured["args"][0][0]).lower().endswith("ssh.exe"))
            self.assertEqual(batch_gate.run([
                "--mode", "close", "--entry", entry, "--policy", str(policy),
                "--audit", str(root / "close_audit.json"),
                "--open-audit", str(opened), "--execution-started", "yes",
            ]), 0)

    def test_false_path_real_gate_and_runner_reach_ssh_boundary(self):
        self.reach_boundary(False)

    def test_true_t7_path_real_gate_and_runner_reach_ssh_boundary(self):
        self.reach_boundary(True)

    def assert_open_refused(self, running, changes, message):
        with tempfile.TemporaryDirectory(dir=str(TEST_TEMP_ROOT)) as temp:
            root, policy, _batches, batch, request, entry = self.initialized(
                temp, "t7batchbad")
            approval = root / "bad_approval.json"
            write_json(approval, self.approval(
                "t7batchbad", sha(request), sha(batch / "plan.json"),
                running, **changes))
            with self.assertRaisesRegex(batch_gate.Refused, message):
                batch_gate.run([
                    "--mode", "open", "--entry", entry,
                    "--policy", str(policy), "--audit", str(root / "bad_open.json"),
                    "--expected-before-sha256", sha(policy),
                    "--approval-json", str(approval),
                ])

    def test_true_path_wrong_reply_sha_is_refused(self):
        self.assert_open_refused(
            True, {"t7_coexistence_reply_sha256": "0" * 64},
            "reply SHA-256 differs")

    def test_true_path_without_exact_user_text_is_refused(self):
        self.assert_open_refused(
            True, {"t7_coexistence_user_verbatim": "not exact"},
            "exact user T7 coexistence decision differs")

    def test_false_path_cannot_carry_t7_evidence(self):
        self.assert_open_refused(
            False, {"t7_coexistence_user_verbatim": "not null"},
            "must be null")

    def test_false_path_keeps_old_quiet_window(self):
        self.assert_open_refused(
            False,
            {"other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": 19},
            "quiet-window")


class CudaVisibilityBindingTests(unittest.TestCase):
    def test_real_remote_worker_fixed_argv_has_exactly_one_empty_cuda_token(self):
        work = PurePosixPath("/mnt/disk1/thsxw/skillformer_obs_boundary_v1")
        attempt = work / "runs" / "synthetic" / "parent"
        role_dir = attempt / "formal_output" / "D0"
        controls = {
            name: {"path": str(work / "controls" / (name + ".json")),
                   "sha256": "a" * 64}
            for name in remote_worker_v12.CONTROL_NAMES
        }
        value = {
            "supervisor_tool": {"path": str(work / "tools" / "supervisor.py")},
            "extraction_tool": {"path": str(work / "tools" / "extract.py")},
            "extraction_controls": controls,
        }
        limits = {
            "max_records": 100, "shard_bytes": 1000, "map_bytes": 2000,
            "output_cap_bytes": 3000, "fsize_bytes": 4000,
        }
        evidence = {
            "supervisor_receipt": str(attempt / "supervisor_receipt.json"),
            "gnu_time": str(attempt / "gnu_time.txt"),
        }
        argv = remote_worker_v12.expected_extraction_argv(
            value, limits, work, attempt, role_dir, evidence)
        self.assertEqual(argv.count("CUDA_VISIBLE_DEVICES="), 1)
        env_index = argv.index("/usr/bin/env")
        cuda_index = argv.index("CUDA_VISIBLE_DEVICES=")
        python_index = argv.index(str(work / "env" / "sf_server_cu128" / "bin" / "python"),
                                  env_index + 1)
        self.assertLess(env_index, cuda_index)
        self.assertLess(cuda_index, python_index)


if __name__ == "__main__":
    unittest.main(verbosity=2)
