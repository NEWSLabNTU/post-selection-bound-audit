"""Local-only B1/B2 regression tests; subprocess SSH launch is intercepted."""
from __future__ import annotations

import copy
import hashlib
import importlib.util
import json
import os
import platform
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
SOURCES_PATH = BATCHES / "batch_sources_v3.json"
LEDGER48 = BATCHES / "ledgers" / "D0" / "ledger_revision_000048.json"
REAL_POLICY = HANDOFF / "config" / "execution_policy.json"
PARENTS = [
    "2021.05.14.16.44.42_veh-35", "2021.05.14.17.13.58_veh-30",
    "2021.05.14.18.15.19_veh-35", "2021.05.14.22.06.56_veh-30",
    "2021.05.17.17.32.24_veh-30", "2021.05.17.22.28.24_veh-30",
    "2021.05.18.17.16.52_veh-30", "2021.05.18.21.31.22_veh-30",
    "2021.05.20.16.52.07_veh-35", "2021.05.20.17.51.23_veh-24",
    "2021.05.20.19.08.30_veh-35", "2021.05.20.19.10.19_veh-24",
    "2021.05.21.11.47.54_veh-27", "2021.05.21.13.48.27_veh-27",
]


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


preparer = load("fix_v2_preparer", TOOLS / "prepare_scaleout_batch_v5.py")
validator = load("fix_v2_bundle_validator", TOOLS / "validate_scaleout_bundle_v2.py")
runner = load("fix_v2_batch_runner", TOOLS / "scaleout_batch_runner_v4.py")
gate = load("fix_v2_batch_gate", TOOLS / "update_execution_policy_gate_v9.py")
driver = load("fix_v2_driver", TOOLS / "formal_scaleout_driver_v13.py")
ledger_tool = load("fix_v2_ledger", TOOLS / "formal_extraction_ledger_v2.py")


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True,
                       separators=(",", ":")) + "\n").encode("ascii")


def fresh_clock(now):
    midpoint = now.replace(microsecond=0) - timedelta(minutes=2)
    local_before = midpoint - timedelta(seconds=1)
    return {
        "schema": "skillformer_server_clock_offset_measurement_v1",
        "contract_id": driver.CONTRACT,
        "server_clock_offset_seconds": -240,
        "round_trip_seconds": 2.0,
        "measured_at_utc": midpoint.isoformat(),
        "server_output": "%d.000000000" % (int(midpoint.timestamp()) - 240),
        "local_before_utc": local_before.isoformat(),
    }


class SSHBoundaryReached(BaseException):
    pass


class Fixture:
    def __init__(self, parent, batch_id):
        # The real builder requires its output below batch_sources.local_work_root.
        # Evidence is a separate runtime root, kept below the production
        # 240-character ceiling just as the Windows runner does.
        self.root = Path(tempfile.mkdtemp(
            prefix="test_bv2_", dir=BATCHES)).resolve()
        self.record_temp = Path(tempfile.mkdtemp(
            prefix="sf_bv2_records_", dir=HANDOFF.parent)).resolve()
        self.batch_id = batch_id
        ledgers = self.root / "ledgers" / "D0"
        ledgers.mkdir(parents=True)
        shutil.copyfile(LEDGER48, ledgers / LEDGER48.name)
        now = datetime.now(timezone.utc)
        self.clock = self.root / "clock.json"
        self.clock.write_bytes(canonical(fresh_clock(now)))
        self.request_spec = self.root / "request_spec.json"
        request = {
            "schema": "skillformer_scaleout_batch_request_spec_v1",
            "batch_id": batch_id, "role": "D0", "parents": list(PARENTS),
            "clock_offset_measurement": {"path": str(self.clock),
                                         "sha256": sha(self.clock)},
            "true_start_deadline_utc": (now + timedelta(hours=4)).isoformat(),
            "true_next_mainline_action_utc": (now + timedelta(hours=6)).isoformat(),
            "mainline_time_clock_basis": "local",
            "policy_expires_at": (now + timedelta(hours=8)).isoformat(),
        }
        self.request_spec.write_bytes(canonical(request))
        self.sources = json.loads(SOURCES_PATH.read_bytes())
        self.prepared = preparer.prepare(
            request, self.sources, root=self.root, created_at=now.isoformat())
        self.batch = self.root / batch_id
        self.bundle = self.batch / "bundle"
        self.plan_path = self.bundle / "plan.json"
        self.plan = json.loads(self.plan_path.read_bytes())
        self.internal_spec = self.root / "internal_batch_spec.json"
        internal = {
            "schema": "skillformer_scaleout_batch_spec_v1",
            "batch_id": batch_id, "role": "D0", "parents": sorted(PARENTS),
            "role_ledger": self.plan["role_ledger"],
            "clock_offset_measurement": self.plan["clock_offset_measurement"],
            "true_start_deadline_utc": self.plan["true_start_deadline_utc"],
            "true_next_mainline_action_utc": self.plan["true_next_mainline_action_utc"],
            "mainline_time_clock_basis": self.plan["mainline_time_clock_basis"],
            "server_clock_offset_seconds": self.plan["server_clock_offset_seconds"],
            "policy_expires_at": request["policy_expires_at"],
            "created_at_utc": self.plan["created_at_utc"],
        }
        self.internal_spec.write_bytes(canonical(internal))
        self.records = self.record_temp
        self.validation_spec = self.root / "validation_spec.json"
        self.refresh_validation_spec()

    def refresh_validation_spec(self):
        value = {
            "schema": "skillformer_scaleout_bundle_validation_spec_v2",
            "contract_id": driver.CONTRACT,
            "plan": {"path": str(self.plan_path), "sha256": sha(self.plan_path)},
            "batch_spec": {"path": str(self.internal_spec),
                           "sha256": sha(self.internal_spec)},
            "bundle_root": str(self.bundle),
            "batch_sources": {"path": str(SOURCES_PATH.resolve()),
                              "sha256": sha(SOURCES_PATH)},
            "upload_list": {"path": str(self.bundle / "upload_list.json"),
                            "sha256": sha(self.bundle / "upload_list.json")},
            "control_upload_manifest": {
                "path": str(self.batch / "control_upload_manifest.json"),
                "sha256": sha(self.batch / "control_upload_manifest.json")},
            "control_upload_script": {
                "path": str(self.batch / "control_upload.sh"),
                "sha256": sha(self.batch / "control_upload.sh")},
            "record_root": str(self.records),
            "max_local_evidence_path_length": 240,
            "created_at_utc": datetime.now(timezone.utc).isoformat(),
        }
        self.validation_spec.write_bytes(canonical(value))

    def refresh_plan_pin(self):
        self.refresh_validation_spec()

    def cleanup(self):
        shutil.rmtree(self.root)
        shutil.rmtree(self.record_temp)


class PreparerAndBoundaryTests(unittest.TestCase):
    def test_upload_script_over_one_mib_is_rejected(self):
        root = Path(tempfile.mkdtemp(prefix="sf_upload_cap_", dir=HANDOFF.parent))
        try:
            payload = root / "large.json"
            payload.write_bytes(b"x" * (800 * 1024))
            work = driver.transport.WORK
            row = {
                "local": str(payload),
                "remote": work + "/requests/captest/parent/large.json",
                "sha256": sha(payload),
            }
            with self.assertRaises(preparer.Refused):
                preparer.upload_script("captest", [row], work)
        finally:
            shutil.rmtree(root)

    def test_real_next_fourteen_parents_reach_gate_v9_runner_v4_ssh_popen(self):
        fx = Fixture(self, "b1real14")
        try:
            size = (fx.batch / "control_upload.sh").stat().st_size
            self.assertGreater(size, 256 * 1024)
            self.assertLessEqual(size, 1 << 20)
            print(json.dumps({
                "b1_ledger_revision": 48,
                "b1_parent_count": len(PARENTS),
                "b1_script_bytes": size,
            }, sort_keys=True))
            policy = fx.root / "policy.json"
            shutil.copyfile(REAL_POLICY, policy)
            request_doc = fx.root / "execution_request.md"
            request_doc.write_text("synthetic local-only boundary test\n", encoding="utf-8")
            init = fx.root / "init.json"
            init.write_bytes(canonical({
                "schema": "skillformer_scaleout_batch_init_v1",
                "batch_id": fx.batch_id,
                "approved_gate_sha256": sha(gate.__file__),
                "approved_runner_sha256": sha(runner.__file__),
                "approved_plan_sha256": sha(fx.plan_path),
                "approved_driver_sha256": sha(driver.__file__),
                "approved_ledger_v2_sha256": sha(ledger_tool.__file__),
                "approved_role": "D0",
                "approved_upload_manifest_sha256":
                    sha(fx.batch / "control_upload_manifest.json"),
                "request_document_sha256": sha(request_doc),
            }))
            approval = fx.root / "approval.json"
            approval.write_bytes(canonical({
                "schema": gate.APPROVAL_SCHEMA, "batch_id": fx.batch_id,
                "action": "control-upload", "attempt_number": 1,
                "user_approval_verbatim": "synthetic local-only test",
                "other_mainline_hold_until_release_verbatim": "synthetic hold",
                "other_mainline_server_action_running_user_confirmed": False,
                "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": 20,
                "t7_coexistence_user_verbatim": None,
                "t7_coexistence_reply_sha256": None,
                "request_document_sha256": sha(request_doc),
                "runner_sha256": sha(runner.__file__),
                "plan_sha256": sha(fx.plan_path),
                "review_response_sha256": "a" * 64, "review_status": "PASS",
            }))
            entry = "scaleout_batch_" + fx.batch_id
            old_gate_root = gate._v8.BATCHES_ROOT
            old_runner_root = runner._v3._v1.BATCHES_ROOT
            old_policy = runner._v3._v1.POLICY
            try:
                gate._v8.BATCHES_ROOT = fx.root
                runner._v3._v1.BATCHES_ROOT = fx.root
                runner._v3._v1.POLICY = policy
                self.assertEqual(gate.run([
                    "--mode", "init", "--entry", entry, "--policy", str(policy),
                    "--audit", str(fx.root / "init_audit.json"),
                    "--expected-before-sha256", sha(policy), "--init-json", str(init)]), 0)
                self.assertEqual(gate.run([
                    "--mode", "open", "--entry", entry, "--policy", str(policy),
                    "--audit", str(fx.root / "open_audit.json"),
                    "--expected-before-sha256", sha(policy),
                    "--approval-json", str(approval)]), 0)
                captured = {}

                def boundary(*args, **kwargs):
                    captured["args"], captured["kwargs"] = args, kwargs
                    raise SSHBoundaryReached()

                platform.system()
                with mock.patch.object(subprocess, "Popen", side_effect=boundary), \
                        self.assertRaises(SSHBoundaryReached):
                    runner.main([fx.batch_id, "control-upload"])
                self.assertTrue(str(captured["args"][0][0]).lower().endswith("ssh.exe"))
                self.assertIs(captured["kwargs"].get("shell"), False)
                self.assertEqual(gate.run([
                    "--mode", "close", "--entry", entry, "--policy", str(policy),
                    "--audit", str(fx.root / "close_audit.json"),
                    "--open-audit", str(fx.root / "open_audit.json"),
                    "--execution-started", "yes"]), 0)
            finally:
                gate._v8.BATCHES_ROOT = old_gate_root
                runner._v3._v1.BATCHES_ROOT = old_runner_root
                runner._v3._v1.POLICY = old_policy
        finally:
            fx.cleanup()


class StrictBundleValidatorTests(unittest.TestCase):
    counter = 0

    def fixture(self):
        type(self).counter += 1
        return Fixture(self, "b2case%02d" % type(self).counter)

    def validate_ok(self, fx):
        out = fx.root / "result.json"
        return validator.validate(str(fx.validation_spec), sha(fx.validation_spec),
                                  str(out))

    def assert_refused(self, mutate):
        fx = self.fixture()
        try:
            mutate(fx)
            fx.refresh_validation_spec()
            with self.assertRaises((validator.Refused, ValueError, KeyError)):
                self.validate_ok(fx)
        finally:
            fx.cleanup()

    def mutate_request(self, fx, change):
        plan = json.loads(fx.plan_path.read_bytes())
        parent = plan["jobs"][0]["parent_log"]
        path = fx.bundle / parent / "worker_request.json"
        value = json.loads(path.read_bytes())
        change(value, plan, parent)
        path.write_bytes(canonical(value))
        plan["jobs"][0]["worker_request"]["sha256"] = sha(path)
        fx.plan_path.write_bytes(canonical(plan))

    def test_baseline_real_fourteen_parent_bundle_passes(self):
        fx = self.fixture()
        try:
            value = self.validate_ok(fx)
            self.assertEqual(value["parent_count"], 14)
            self.assertEqual(value["latest_ledger_revision"], 48)
            print(json.dumps({
                "b2_control_upload_script_bytes":
                    value["control_upload_script_bytes"],
                "b2_latest_ledger_revision": value["latest_ledger_revision"],
                "b2_longest_local_evidence_path":
                    value["longest_local_evidence_path"],
                "b2_parent_count": value["parent_count"],
            }, sort_keys=True))
        finally:
            fx.cleanup()

    def test_request_hard_load_change_rejected(self):
        self.assert_refused(lambda fx: self.mutate_request(
            fx, lambda value, _plan, _parent:
            value["gates"].__setitem__("hard_load1_max", 999)))

    def test_request_disk_reserve_change_rejected(self):
        self.assert_refused(lambda fx: self.mutate_request(
            fx, lambda value, _plan, _parent:
            value.__setitem__("disk_reserve_bytes", 1)))

    def test_request_extra_key_rejected(self):
        self.assert_refused(lambda fx: self.mutate_request(
            fx, lambda value, _plan, _parent: value.__setitem__("extra", True)))

    def test_request_stat_sha_change_rejected(self):
        self.assert_refused(lambda fx: self.mutate_request(
            fx, lambda value, _plan, _parent:
            value["stat_report"].__setitem__("sha256", "0" * 64)))

    def test_request_map_sha_change_rejected(self):
        self.assert_refused(lambda fx: self.mutate_request(
            fx, lambda value, _plan, _parent:
            value["map_report"].__setitem__("sha256", "0" * 64)))

    def test_request_deadline_change_rejected(self):
        self.assert_refused(lambda fx: self.mutate_request(
            fx, lambda value, _plan, _parent:
            value.__setitem__("true_start_deadline_utc", "2030-01-01T00:00:00+00:00")))

    def mutate_plan(self, fx, change):
        value = json.loads(fx.plan_path.read_bytes())
        change(value)
        fx.plan_path.write_bytes(canonical(value))

    def test_plan_hard_load_change_rejected(self):
        self.assert_refused(lambda fx: self.mutate_plan(
            fx, lambda value: value["gates"].__setitem__("hard_load1_max", 999)))

    def test_plan_disk_reserve_change_rejected(self):
        self.assert_refused(lambda fx: self.mutate_plan(
            fx, lambda value: value.__setitem__("disk_reserve_bytes", 1)))

    def test_job_remote_worker_request_path_change_rejected(self):
        def change(value):
            value["jobs"][0]["worker_request"]["path"] = (
                value["jobs"][1]["worker_request"]["path"])
        self.assert_refused(lambda fx: self.mutate_plan(fx, change))

    def test_control_policy_extra_authorization_rejected(self):
        def mutate(fx):
            plan = json.loads(fx.plan_path.read_bytes())
            parent = plan["jobs"][0]["parent_log"]
            policy_path = fx.bundle / parent / "control_policy.json"
            policy = json.loads(policy_path.read_bytes())
            policy["B_access_authorized"] = True
            policy_path.write_bytes(canonical(policy))
            self.mutate_request(
                fx, lambda request, _plan, _parent: (
                    request["extraction_controls"]["policy"].__setitem__(
                        "sha256", sha(policy_path)),
                    request["control_sha256"].__setitem__("policy", sha(policy_path))))
            plan = json.loads(fx.plan_path.read_bytes())
            plan["jobs"][0]["policy_sha256"] = sha(policy_path)
            fx.plan_path.write_bytes(canonical(plan))
        self.assert_refused(mutate)

    def test_extraction_request_extra_key_rejected(self):
        def mutate(fx):
            plan = json.loads(fx.plan_path.read_bytes())
            parent = plan["jobs"][0]["parent_log"]
            path = fx.bundle / parent / "extraction_request.json"
            value = json.loads(path.read_bytes())
            value["extra"] = True
            path.write_bytes(canonical(value))
            self.mutate_request(
                fx, lambda request, _plan, _parent: (
                    request["extraction_controls"]["request"].__setitem__(
                        "sha256", sha(path)),
                    request["control_sha256"].__setitem__("request", sha(path))))
            plan = json.loads(fx.plan_path.read_bytes())
            plan["jobs"][0]["request_sha256"] = sha(path)
            fx.plan_path.write_bytes(canonical(plan))
        self.assert_refused(mutate)

    def test_empty_upload_list_rejected(self):
        def mutate(fx):
            path = fx.bundle / "upload_list.json"
            value = json.loads(path.read_bytes())
            value["files"] = []
            path.write_bytes(canonical(value))
        self.assert_refused(mutate)

    def test_stale_ledger_revision_rejected(self):
        def mutate(fx):
            ledger = Path(json.loads(fx.plan_path.read_bytes())["role_ledger"]["path"])
            shutil.copyfile(ledger, ledger.parent / "ledger_revision_000049.json")
        self.assert_refused(mutate)

    def test_local_evidence_path_at_ceiling_rejected(self):
        def mutate(fx):
            fx.records = fx.root / ("x" * 200)
        self.assert_refused(mutate)


if __name__ == "__main__":
    unittest.main(verbosity=2)
